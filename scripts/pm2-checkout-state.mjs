// Read PM2 jlist from stdin; emit fixed result codes only, never inventory or env.
import { readFileSync } from 'node:fs'
import { win32 } from 'node:path'

function absoluteWindowsPath(value) {
  return typeof value === 'string' && /^(?:[a-z]:[\\/]|[\\/]{2}[^\\/]+[\\/][^\\/]+)/i.test(value)
}

function insideCheckout(root, candidate) {
  const relative = win32.relative(root, candidate)
  return relative === '' || (!win32.isAbsolute(relative) && relative !== '..' && !relative.startsWith('..\\'))
}

export function checkoutState(raw, live) {
  if (!absoluteWindowsPath(live)) return 'INVALID'
  let apps
  try { apps = JSON.parse(raw.replace(/^\uFEFF/, '').trim()) } catch { return 'INVALID' }
  if (!Array.isArray(apps) || apps.length === 0) return 'INVALID'
  for (const app of apps) {
    const env = app?.pm2_env
    if (!env || typeof env.status !== 'string' || !Number.isInteger(app.pid) || app.pid < 0) return 'INVALID'
    if (['stopped', 'errored'].includes(env.status) && app.pid === 0) continue
    const candidates = [env.pm_cwd, env.pm_exec_path]
    // Unknown or ambiguous process paths must not authorize the checkout swap.
    if (candidates.some(path => !absoluteWindowsPath(path))) return 'INVALID'
    if (candidates.some(path => insideCheckout(live, path))) return 'BLOCKED'
  }
  return 'SAFE'
}

if (process.argv[1] && process.argv[1].endsWith('pm2-checkout-state.mjs')) {
  try {
    const state = checkoutState(readFileSync(0, 'utf8'), process.argv[2])
    process.stdout.write(state + '\n')
    process.exitCode = state === 'SAFE' ? 0 : state === 'BLOCKED' ? 3 : 2
  } catch {
    process.stdout.write('INVALID\n')
    process.exitCode = 2
  }
}
