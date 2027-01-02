# Installing a finished 3D model

One route takes a finished GLB from a cloud session, or any machine, into
Holodeck's **3D assets** library. Nobody renames or moves a file. It runs in
the downloader that is already on Ferngrotto (`kr-download` under PM2), and
needs no token on the sending side.

## Sending one

```
python scripts/install_model.py record "Midnight Cat.glb"
```

checks the file and writes `ops/home-server/model-installs/<sha256>.json`: the
hash and the size, never the name. Get that one file onto `main` with a pull
request. Then:

```
python scripts/install_model.py send "Midnight Cat.glb"
```

hands the model over and waits until Ferngrotto has saved it. GitHub can take
five minutes to show a new record, so `send` keeps asking. `--name` gives the
model another name at home.

**Never commit the model itself**, to this or any other repository. Use a plain
name for a private subject's pull request, because that text is public.

## What happens

1. **The record is the permission.** Only someone who can merge to Conductor's
   `main` can add one, and it fits one exact file.
2. **Kind Robots holds the file for a moment** (`/api/model-installs`, see
   `docs/model-installs.md` there). It takes only bytes that match a record and
   keeps them in its private folder, off the web.
3. **kr-download brings it home** (`relay_model_install.py`) on its usual poll.
   It reads the record for itself and checks the hash and the model.
4. **It is saved under its own name** in `3d-assets` on Alexandria, the folder
   Holodeck's 3D assets library reads. Kind Robots then deletes its copy.

## What it will and won't do

- The bytes are never changed, so skeleton, moves, colours and blinks survive.
- A file that is not one whole, self-contained GLB is refused, with the reason.
  The limit is 64 MiB.
- Nothing is replaced. A different file under a name that is taken is saved as
  `Name (2).glb`; the same file again is left as it is.
- If Alexandria does not answer, the model waits and is tried again.
- The tablet lists it within a minute: **Library > 3D assets**. A cat with a
  skeleton and "cat" or "kitten" in its name also shows under **Familiar**.
- Everyone who may open 3D assets can open it. Nothing is published.

## On Ferngrotto

`kr-download` has to run this code: pull, then `pm2 restart kr-download`. Its
log says `3D model <hash>: saved as ...`. Set `KR_HOLODECK_MODELS_DIR` only if
3D assets lives somewhere else.
