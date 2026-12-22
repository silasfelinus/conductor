import test from 'node:test'
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { fileURLToPath } from 'node:url'
import { checkoutState } from '../scripts/pm2-checkout-state.mjs'

const live = 'D:\\code\\kind_robots'
const other = { pid: 17, pm2_env: { status: 'online', pm_cwd: 'D:\\code\\conductor',
  pm_exec_path: 'D:\\code\\conductor\\relay.py', Path: 'synthetic', PATH: 'synthetic' } }
const state = (...apps) => checkoutState(JSON.stringify(apps), live)

test('PM2 inventory handles mixed-case env keys but never returns their values', () => {
  assert.equal(state(other), 'SAFE')
  const result = spawnSync(process.execPath, [fileURLToPath(new URL('../scripts/pm2-checkout-state.mjs', import.meta.url)), live],
    { input: JSON.stringify([other]), encoding: 'utf8' })
  assert.equal(result.status, 0)
  assert.equal(result.stdout.trim(), 'SAFE')
  assert.equal(result.stderr, '')
})
test('active consumers block, including case-insensitive paths and executable-only references', () => {
  assert.equal(state(other, { ...other, pm2_env: { ...other.pm2_env, pm_cwd: 'd:\\CODE\\Kind_Robots\\server' } }), 'BLOCKED')
  assert.equal(state({ ...other, pm2_env: { ...other.pm2_env, pm_exec_path: live + '\\worker.py' } }), 'BLOCKED')
  assert.equal(state({ ...other, pm2_env: { ...other.pm2_env, pm_cwd: live + '-backup' } }), 'SAFE')
})
test('stopped zero-PID consumers are safe; invalid and unknown inventories fail closed', () => {
  assert.equal(state({ pid: 0, pm2_env: { status: 'stopped', pm_cwd: live } }), 'SAFE')
  assert.equal(state(), 'INVALID')
  assert.equal(checkoutState('not json', live), 'INVALID')
  assert.equal(state({ pid: 1, pm2_env: { status: 'online', pm_cwd: live } }), 'INVALID')
  assert.equal(state({ ...other, pm2_env: { ...other.pm2_env, pm_cwd: 'relative' } }), 'INVALID')
})
