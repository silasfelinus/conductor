// pm2 process definitions for the home art backends.
// Paths and args below are taken from the real launcher bats (startcomfyfast.bat,
// webui-user.bat, 2026-07-05) — verify they still match, then: pm2 start ecosystem.config.js
//
// Each app points pm2 at the real long-running process so pm2 supervises crash
// detection + clean restarts instead of a cmd.exe wrapper. ComfyUI is a special
// case on Windows: its venv python.exe is a redirector that can create a visible
// child console even when pm2 uses windowsHide. Launch the base interpreter
// directly and set __PYVENV_LAUNCHER__ so Python still adopts the Comfy venv.
// Tailscale Serve is NOT managed here — `tailscale serve --bg` config persists
// across reboots; see README "Tailscale Serve" for the one-time setup. The
// pip-repair bootstrap from webui-user.bat is also intentionally not here
// (one-time repair job — keep the old bat around for that).

// ---- VERIFY THESE PATHS ----------------------------------------------------
const COMFY_DIR = 'D:/comfy/comfy-fast'
const COMFY_BASE_PYTHON =
  process.env.COMFY_BASE_PYTHON ||
  'C:/Users/silasfelinus/AppData/Local/Programs/Python/Python310/python.exe'
const LOG_DIR = `${__dirname}/logs`

// The SMB share on alexandria, reached from this box. Every model path below is
// derived from these two, so moving the share is one edit (or one env var), not
// eight.
//
// PREFER A UNC PATH OVER A DRIVE LETTER. A mapped drive letter belongs to one
// Windows logon session: a service, an elevated shell, and a desktop shell can
// each see a different Z: -- or none. That is not theoretical here. On
// 2026-08-25 renders failed for ~15 hours with
//   [WinError 1117] ... I/O device error: 'Z:\ai\models\unet'
// from ComfyUI (a dead connection object the process still held), degraded into
// ComfyUI reporting registered models as "no matching file" (folder_paths
// re-enumerated a half-readable share into a short list), while an interactive
// `dir Z:\ai\models\unet` in the same hour answered "The system cannot find
// the path specified" -- three different views of one share. A UNC path has no
// per-session mapping to lose:
//   setx KR_SHARE_ROOT "//alexandria/<share>"
// then restart pm2 from a NEW shell so it inherits the variable.
const KR_SHARE_ROOT = process.env.KR_SHARE_ROOT || 'Z:'
const KR_MODEL_ROOT = process.env.KR_MODEL_ROOT || `${KR_SHARE_ROOT}/ai/models`
// Where the ENGINE actually reads models from, which since the 2026-09 migration
// is no longer the share. LoRAs moved local 2026-09-20 and checkpoints +
// diffusion_models on 2026-09-21; extra_model_paths.yaml's `comfyui_local`
// section (is_default: true) searches these ahead of their share twins.
//
// This is deliberately a SEPARATE constant from KR_MODEL_ROOT rather than a
// redefinition of it, because two different questions are being asked:
//   KR_MODEL_ROOT        - "is the share alive?"  (probe target, must stay UNC)
//   KR_ENGINE_MODEL_ROOT - "where do models live?" (writes, scans, imports)
// Collapsing them moves the share probe onto local disk, where it can never
// fail, which silently disarms the gate that exists to stop the relay claiming
// jobs against a dead share (2026-08-28: ~2700 jobs burned that way).
//
// The local tree mirrors the share's layout on purpose: Resource.localPath in
// kind_robots is RELATIVE to the model root, so the catalog keeps resolving
// only while the directory structure under the new root matches the old one.
const KR_ENGINE_MODEL_ROOT =
  process.env.KR_ENGINE_MODEL_ROOT || 'D:/comfy/comfy-fast/models'
const KR_MEDIA_IMAGES_DIR =
  process.env.KR_MEDIA_IMAGES_DIR || `${KR_SHARE_ROOT}/kindrobots/images`
// ----------------------------------------------------------------------------

module.exports = {
  apps: [
    {
      // ComfyUI — venv install at D:\comfy\comfy-fast.
      // The original launcher activates the venv and runs:
      //   python main.py --listen 127.0.0.1 --port 8188 --enable-cors-header
      // On Windows, venv\Scripts\python.exe is itself a redirector process. It
      // can spawn the base interpreter with a visible conhost even though pm2
      // started the redirector hidden. Point pm2 at the base interpreter instead,
      // then set __PYVENV_LAUNCHER__ to the venv executable: Python uses the same
      // venv sys.prefix/site-packages while pm2's windowsHide applies to the real
      // interpreter. COMFY_BASE_PYTHON is overrideable if the base Python moves.
      // Binds 127.0.0.1 on purpose: Tailscale Serve (443) fronts it for remote
      // access, and the relay agent talks to localhost directly.
      //
      // 2026-09-06 CONFIRMED, and it is worse than "a visible console": the
      // venv python.exe is a REDIRECTOR. Point pm2 at it and you get two
      // processes - the stub, which pm2 supervises, and the base interpreter it
      // re-execs, which is the actual ComfyUI. `pm2 stop` then kills the stub
      // and the engine keeps running, holding port 8188, the comfyui.db lock
      // and the GPU, supervised by nothing. Every "immortal" ComfyUI in the
      // README's port-8188 section was that child.
      //
      // Changing THIS FILE does not fix a running app: `pm2 restart` reuses the
      // stored script path even when handed the file and --update-env. After
      // editing here you must `pm2 delete comfyui` and `pm2 start
      // ecosystem.config.js`. Verify with the process tree, not with ComfyUI's
      // "** Python executable:" banner - that prints the venv path either way,
      // because __PYVENV_LAUNCHER__ makes the base interpreter report it.
      name: 'comfyui',
      cwd: COMFY_DIR,
      script: COMFY_BASE_PYTHON,
      args: 'main.py --listen 127.0.0.1 --port 8188 --enable-cors-header',
      interpreter: 'none',
      windowsHide: true,
      env: {
        __PYVENV_LAUNCHER__: `${COMFY_DIR}/venv/Scripts/python.exe`,
        // NOT optional, and not cosmetic -- this one keeps ComfyUI alive.
        //
        // Windows picks stdout's encoding from the locale codepage (cp1252)
        // whenever stdout is a pipe, which under pm2 it always is. kr-relay
        // and kr-download below have carried this line since 2026-08-13 for
        // their own log output; ComfyUI was left without it, and ComfyUI is
        // the process that loads ~60 third-party custom nodes whose banners
        // we do not control.
        //
        // 2026-09-02: comfyui-mnemic-nodes printed a "\u26a1" from its
        // __init__ and the UnicodeEncodeError took the whole interpreter
        // down -- not just that node. load_custom_node() does catch a failing
        // import, but it reports it with logging.warning(format_exc()), and
        // the traceback it formats still contains the same un-encodable
        // character, so the handler raised too. That escaped
        // init_extra_nodes() and killed main.py at line 571, BEFORE the
        // Prompt Server ever bound 8188. pm2 restarted it, it died ~26s
        // later, forever: the console that kept reappearing on the desktop.
        // Because it never bound the port, kr-relay's claims had nowhere to
        // go and the art queue drained into FAILED.
        //
        // Note the 26s: min_uptime was 30000 at the time, so pm2 counted
        // every restart as unstable and would have given up at max_restarts
        // (50 then) and parked the app in `errored` -- silently, with no
        // console left to notice. Both numbers changed on 2026-09-20 (see
        // below): a 26s crash still scores unstable against the 300s bar, so
        // the reasoning holds, but do not read the old values as current.
        //
        // If a custom node ever raises on a FILE read rather than a print,
        // add PYTHONUTF8: '1' as well (that also switches open()'s default
        // encoding, so it is the bigger hammer -- this line alone fixes
        // stdout/stderr).
        PYTHONIOENCODING: 'utf-8'
      },
      autorestart: true,
      restart_delay: 5000,
      // These three are sized against a MEASURED boot, not a guess. On
      // 2026-09-20 a full start took 234 seconds -- 12:36:03 to the bind
      // attempt at 12:39:57 -- of which 201.7s was one custom node
      // (was-node-suite-comfyui). Re-measure them if that number changes:
      // "Import times for custom nodes" at the tail of every boot is the
      // number to read.
      //
      // max_restarts/min_uptime: min_uptime was 30000, i.e. 8x SHORTER than a
      // boot. Every doomed start therefore lived long enough to be scored
      // STABLE, unstable_restarts stayed pinned at 2 while restart_time
      // reached 89, and pm2 never approached max_restarts. The app could not
      // reach 'errored', which is the terminal state healthcheck.ps1 treats as
      // its cue to reclaim the port -- so the one automatic recovery path was
      // unreachable and the loop was infinite by construction. It ran 49
      // minutes and 9 doomed 4-minute boots before a human stopped it.
      //
      // Above the boot time, a start that dies on the port scores unstable as
      // it should, and 6 of them park the app in ~25 minutes instead of never.
      // Parking is not a dead end here: healthcheck.ps1's 'errored' branch
      // calls Invoke-PortReclaim, which kills the squatter and restarts. Loud
      // and recovered beats quiet and looping.
      max_restarts: 6,
      min_uptime: 300000,
      // kill_timeout was 15000. A process 200 seconds deep in a custom-node
      // import does not die in 15, so pm2's Windows kill gave up SILENTLY and
      // started the replacement anyway -- and that survivor, holding port 8188
      // and the comfyui.db lock, is what every replacement then died against.
      // One failed kill is all it takes to start the loop, so the cheapest
      // place to stop it is to let the kill finish.
      kill_timeout: 60000,
      out_file: `${LOG_DIR}/comfyui.out.log`,
      error_file: `${LOG_DIR}/comfyui.err.log`,
      merge_logs: true,
      // ComfyUI does not timestamp its own output, and theirs is
      // where the real generation errors surface -- without this a red line
      // cannot be told apart from a week-old one. Our own agents DO timestamp
      // themselves, so they set time:false rather than carry two stamps per
      // line (see kr-relay below).
      time: true,
      log_date_format: 'YYYY-MM-DDTHH:mm:ssZ'
    },
    {
      name: 'kr-relay',
      cwd: __dirname,
      script: 'C:/Python312/python.exe',
      args: 'relay_media_agent.py',
      interpreter: 'none',
      windowsHide: true,
      autorestart: true,
      restart_delay: 10000,
      // Give the SIGTERM handler room to hand its in-flight job back to the
      // queue before pm2 escalates to SIGKILL. pm2's default is 1600ms, which
      // is tight for one HTTPS round trip; without the release the job stays
      // RUNNING until the queue's 15-minute stale window comes around.
      kill_timeout: 10000,
      env: {
        KR_RELAY_TOKEN: process.env.KR_RELAY_TOKEN || '',
        KR_RELAY_USER_ID: process.env.KR_RELAY_USER_ID || '',
        // Shared GPU text scheduler (text-generation t-017/t-021). Off unless
        // the owner sets KR_TEXT_JOBS_ENABLED=1; empty keeps the relay art-only.
        KR_TEXT_JOBS_ENABLED: process.env.KR_TEXT_JOBS_ENABLED || '',
        KR_TEXT_POLL_SECONDS: process.env.KR_TEXT_POLL_SECONDS || '1',
        KR_TEXT_CONVERSATION_WARM_SECONDS: process.env.KR_TEXT_CONVERSATION_WARM_SECONDS || '90',
        KR_TEXT_INTERACTIVE_PRIORITY: process.env.KR_TEXT_INTERACTIVE_PRIORITY || '80',
        // Answer chat on the CPU while a picture is drawn. Off until measured.
        KR_TEXT_CPU_WHILE_DRAWING: process.env.KR_TEXT_CPU_WHILE_DRAWING || '',
        KR_TEXT_CPU_MIN_FREE_RAM_MIB: process.env.KR_TEXT_CPU_MIN_FREE_RAM_MIB || '',
        KR_DREAM_LOCAL_PITCH_ENABLED: process.env.KR_DREAM_LOCAL_PITCH_ENABLED || '',
        // Reuse the running ComfyUI's input directory: no second worker,
        // API token, or daemon is required for VACE motion pilots.
        KR_VACE_INPUT_DIR: process.env.KR_VACE_INPUT_DIR || `${COMFY_DIR}/input`,
        KR_BASE_URL: 'https://kindrobots.org',
        // Fast enough to feel immediate without changing the relay's pull-only model.
        // Windows picks stdout's encoding from the console codepage (cp1252)
        // whenever stdout is a pipe -- which it always is under pm2. Any
        // non-cp1252 character in a log line then raises UnicodeEncodeError
        // from print(), and a raise inside align_workflow_asset_names fails
        // the render (ArtJobs 8276/8278, 2026-08-13). The agents force UTF-8
        // themselves; this also covers the tools they subprocess out to.
        PYTHONIOENCODING: 'utf-8',
        POLL_SECONDS: process.env.POLL_SECONDS || '2',
        KR_MEDIA_IMAGES_DIR:
          process.env.KR_MEDIA_IMAGES_DIR || KR_MEDIA_IMAGES_DIR,
        KR_LOCAL_IMAGES_DIR: process.env.KR_LOCAL_IMAGES_DIR || '',
        // Refuse to claim jobs while the model mount is down. Without this the
        // relay claims, ComfyUI fails at model load, the queue counts an
        // attempt, and PENDING drains into FAILED at ~5/min -- 71 jobs on
        // 2026-08-26 while every health signal stayed green. Unset to disable.
        // PINNED TO THE SHARE on purpose - must never follow the engine root
        // local. The whole point is to ask whether the SHARE is readable; a
        // probe against local disk passes while the share is dead.
        KR_SHARE_PROBE_PATH: process.env.KR_SHARE_PROBE_PATH || KR_MODEL_ROOT,
        KR_SHARE_PROBE_SECONDS: process.env.KR_SHARE_PROBE_SECONDS || '30',
        // 2026-08-28: a directory listing alone passed on a share that was
        // only partially readable -- "ComfyUI listed 1 file(s) for that
        // input" on every failure, and the one file every krea2 job needs
        // (qwen_image_vae.safetensors) was not the one listed. The relay
        // claimed and burned ~2700 jobs while the scandir-only gate stayed
        // green. Each entry (relative to KR_SHARE_PROBE_PATH) is opened and
        // read, not just stat()ed. Unset to fall back to the directory-only
        // check.
        KR_SHARE_REQUIRED_FILES:
          process.env.KR_SHARE_REQUIRED_FILES ||
          'vae/qwen_image_vae.safetensors',
        COMFY_PROMPT_TIMEOUT: process.env.COMFY_PROMPT_TIMEOUT || '180',
        COMFY_RECOVERY_SECONDS: process.env.COMFY_RECOVERY_SECONDS || '45',
        // LTX 2.3 22B video renders at 1280x720 can legitimately outlive the
        // previous 30-minute wall-clock deadline. Comfy workflow errors still
        // surface immediately through /history; this only widens the ceiling
        // for accepted jobs that are still producing no final output yet.
        GEN_TIMEOUT: process.env.GEN_TIMEOUT || '7200',
        // Model auto-import watcher (embedded thread): manual drops in either
        // inbox are sorted + cataloged without sharing kr-download's queue.
        // LOCAL, not the share (changed 2026-09-21). An import inbox has to sit
        // where the engine READS, or a sorted-and-catalogued model lands
        // somewhere ComfyUI no longer looks: a LoRA dropped in the share's
        // inbox has been invisible to renders since the loras: declaration was
        // removed on 2026-09-20, catalogued and unusable, with no error.
        MODEL_ROOT: process.env.MODEL_ROOT || KR_ENGINE_MODEL_ROOT,
        LORA_ROOT: process.env.LORA_ROOT || `${KR_ENGINE_MODEL_ROOT}/Lora`,
        LORA_IMPORT_DIR:
          process.env.LORA_IMPORT_DIR || `${KR_ENGINE_MODEL_ROOT}/Lora/import`,
        CHECKPOINT_IMPORT_DIR:
          process.env.CHECKPOINT_IMPORT_DIR ||
          `${KR_ENGINE_MODEL_ROOT}/checkpoints/import`,
        CIVITAI_TOKEN: process.env.CIVITAI_TOKEN || '',
        LORA_POLL_SECONDS: process.env.LORA_POLL_SECONDS || '20',
        // SCAN_SCRIPT/IMPORT_SCRIPT are intentionally NOT set here: the agent
        // defaults to the vendored copies in ops/home-server/lora-catalog/,
        // which run from LOCAL disk in this checkout — never over the Z: mount.
        // Keep the scanner's sqlite cache on LOCAL disk, not the SMB share.
        CACHE_DB: process.env.CACHE_DB || `${LOG_DIR}/.lora-cache.sqlite`,
        MODEL_CACHE_DB:
          process.env.MODEL_CACHE_DB || `${LOG_DIR}/.model-cache.sqlite`
      },
      out_file: `${LOG_DIR}/kr-relay.out.log`,
      error_file: `${LOG_DIR}/kr-relay.err.log`,
      merge_logs: true,
      // relay_agent.log / lora_import_agent.log already emit ISO 8601 with the
      // UTC offset as the first field of every line. pm2's prefix would make it
      // twice per line, and pm2's own stamp carries no offset -- strictly worse
      // than ours. One stamp, ours, leading the line so `cut -d' ' -f1` gets it.
      time: false
    },

    // kr-download — pull-based model download agent. The companion to kr-relay:
    // it claims queued file-backed model downloads (from the Discover browser) via
    // /api/lora/download/claim, fetches the file onto the engine's model dir
    // (canonical Comfy directory chosen by ResourceType), catalogs it
    // as a Resource, and reports the outcome. Reuses relay_agent's token + HTTP.
    //
    // Reuses KR_RELAY_TOKEN (already set for kr-relay). Optionally, for gated
    // Civitai downloads, set a Civitai API token:
    //   setx KR_CIVITAI_TOKEN "your-civitai-token"
    // Override the model dirs only if the engine loads from non-default paths.
    // Open a NEW shell after setx, then:
    //   pm2 start ecosystem.config.js --only kr-download
    //   pm2 save
    // NEVER paste the real token into this file — it is committed to git.
    {
      name: 'kr-download',
      cwd: __dirname,
      script: 'C:/Python312/python.exe',
      args: 'relay_download_agent.py',
      interpreter: 'none',
      windowsHide: true,
      autorestart: true,
      restart_delay: 10000,
      // Give the SIGTERM handler room to hand its in-flight job back to the
      // queue before pm2 escalates to SIGKILL. pm2's default is 1600ms, which
      // is tight for one HTTPS round trip; without the release the job stays
      // RUNNING until the queue's 15-minute stale window comes around.
      kill_timeout: 10000,
      env: {
        KR_RELAY_TOKEN: process.env.KR_RELAY_TOKEN || '',
        KR_BASE_URL: 'https://kindrobots.org',
        // LOCAL, not the share (changed 2026-09-21) - same reason as the relay's
        // import dirs above. kr-download fetches a model and catalogs it; if it
        // writes to the share, the Resource row is correct and the file is
        // somewhere the engine does not read. The env KEY stays KR_MODEL_ROOT
        // because that is the name relay_download_agent.py reads; the VALUE is
        // the engine root, not the probe root.
        KR_MODEL_ROOT: process.env.KR_MODEL_ROOT || KR_ENGINE_MODEL_ROOT,
        KR_LORA_DIR: process.env.KR_LORA_DIR || `${KR_ENGINE_MODEL_ROOT}/Lora`,
        KR_CHECKPOINT_DIR:
          process.env.KR_CHECKPOINT_DIR ||
          `${KR_ENGINE_MODEL_ROOT}/checkpoints`,
        // Windows picks stdout's encoding from the console codepage (cp1252)
        // whenever stdout is a pipe -- which it always is under pm2. Any
        // non-cp1252 character in a log line then raises UnicodeEncodeError
        // from print(), and a raise inside align_workflow_asset_names fails
        // the render (ArtJobs 8276/8278, 2026-08-13). The agents force UTF-8
        // themselves; this also covers the tools they subprocess out to.
        PYTHONIOENCODING: 'utf-8',
        KR_DOWNLOAD_POLL_SECONDS: process.env.KR_DOWNLOAD_POLL_SECONDS || '30',
        // Disabled unless the operator explicitly opts into verified local
        // model downloads. Never infer capability from existing art roots.
        KR_LANGUAGE_DOWNLOAD_CAPABILITIES:
          process.env.KR_LANGUAGE_DOWNLOAD_CAPABILITIES || '',
        // Follow the same credential precedence as lora_import_agent.py.
        // Older Windows installs already set CIVITAI_TOKEN for the scanner.
        KR_CIVITAI_TOKEN:
          process.env.CIVITAI_TOKEN || process.env.KR_CIVITAI_TOKEN || ''
      },
      out_file: `${LOG_DIR}/kr-download.out.log`,
      error_file: `${LOG_DIR}/kr-download.err.log`,
      merge_logs: true,
      // relay_agent.log / lora_import_agent.log already emit ISO 8601 with the
      // UTC offset as the first field of every line. pm2's prefix would make it
      // twice per line, and pm2's own stamp carries no offset -- strictly worse
      // than ours. One stamp, ours, leading the line so `cut -d' ' -f1` gets it.
      time: false
    },

    // kr-folders — Serendipity's hands on the files here and on Alexandria
    // (serendipity/t-067). She reads every drive, and changes or runs things
    // only in the folders Silas gave full access to on Kind Robots. Its own
    // process, so a render never holds up a question and a restart never costs
    // a render. See folder_agent.py. First run:
    //   C:\Python312\python.exe D:\code\Conductor\ops\home-server\folder_agent.py setup
    {
      name: 'kr-folders',
      cwd: __dirname,
      script: 'C:/Python312/python.exe',
      args: 'folder_agent.py',
      interpreter: 'none',
      windowsHide: true,
      autorestart: true,
      restart_delay: 5000,
      env: {
        KR_RELAY_TOKEN: process.env.KR_RELAY_TOKEN || '',
        KR_BASE_URL: 'https://kindrobots.org',
        PYTHONIOENCODING: 'utf-8'
      },
      out_file: `${LOG_DIR}/kr-folders.out.log`,
      error_file: `${LOG_DIR}/kr-folders.err.log`,
      merge_logs: true,
      time: false
    },

    // kr-lora-train — LoRA Studio training agent (Admin > LoRA Studio). Claims
    // queued trainings via /api/lora/training/claim, pulls the chosen images,
    // pauses the ArtJob queue while it holds the card, trains with kohya
    // sd-scripts (KR_SD_SCRIPTS, the same venv train_all.ps1 set up), registers
    // the file through lora_import_agent's scanner/importer, reports the
    // Resource id, and resumes the queue. See lora_train_agent.py's docstring.
    //
    // Opt-in, like the relay:
    //   pm2 start ecosystem.config.js --only kr-lora-train
    //   pm2 save
    // Optional: setx KR_LORA_TRAIN_HOURS "22-7" to start trainings only overnight.
    // FLUX trainings also need KR_FLUX_CLIP_L, KR_FLUX_T5XXL and KR_FLUX_AE.
    {
      name: 'kr-lora-train',
      cwd: __dirname,
      script: 'C:/Python312/python.exe',
      args: 'lora_train_agent.py',
      interpreter: 'none',
      windowsHide: true,
      autorestart: true,
      restart_delay: 30000,
      kill_timeout: 10000,
      env: {
        KR_RELAY_TOKEN: process.env.KR_RELAY_TOKEN || '',
        KR_BASE_URL: 'https://kindrobots.org',
        KR_ENGINE_MODEL_ROOT: KR_ENGINE_MODEL_ROOT,
        KR_MODEL_ROOT: process.env.KR_MODEL_ROOT || KR_ENGINE_MODEL_ROOT,
        KR_LORA_DIR: process.env.KR_LORA_DIR || `${KR_ENGINE_MODEL_ROOT}/Lora`,
        KR_SD_SCRIPTS: process.env.KR_SD_SCRIPTS || 'D:/ai/sd-scripts',
        KR_LORA_TRAIN_WORK: process.env.KR_LORA_TRAIN_WORK || 'D:/ai/lora-train',
        KR_LORA_TRAIN_POLL_SECONDS:
          process.env.KR_LORA_TRAIN_POLL_SECONDS || '60',
        KR_LORA_TRAIN_HOURS: process.env.KR_LORA_TRAIN_HOURS || '',
        KR_LORA_TRAIN_STOP_RELAY: process.env.KR_LORA_TRAIN_STOP_RELAY || '',
        KR_FLUX_CLIP_L: process.env.KR_FLUX_CLIP_L || '',
        KR_FLUX_T5XXL: process.env.KR_FLUX_T5XXL || '',
        KR_FLUX_AE: process.env.KR_FLUX_AE || '',
        CACHE_DB: process.env.CACHE_DB || `${LOG_DIR}/.lora-cache.sqlite`,
        KR_CIVITAI_TOKEN:
          process.env.CIVITAI_TOKEN || process.env.KR_CIVITAI_TOKEN || '',
        PYTHONIOENCODING: 'utf-8'
      },
      out_file: `${LOG_DIR}/kr-lora-train.out.log`,
      error_file: `${LOG_DIR}/kr-lora-train.err.log`,
      merge_logs: true,
      time: false
    }
  ]
}