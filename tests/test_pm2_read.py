"""pm2-read.js reports on a PM2 daemon and never starts one.

Real PM2 7.1.4 showed the fault (2026-12-25): with the daemon's socket out of
reach, two `pm2 jlist` calls left three daemons running, and three reads through
this script left the count alone. PM2 is not installed in CI, so a stand-in for
its two client modules plays the daemon's answers here."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

READER = Path(__file__).resolve().parents[1] / "ops/home-server/pm2-read.js"
NODE = shutil.which("node")

AXON = """
const { EventEmitter } = require('events');
exports.socket = () => {
  const socket = new EventEmitter();
  socket.connect = () => setImmediate(() => {
    const code = process.env.FAKE_ERROR;
    if (code === 'SILENT') return;
    if (code) socket.emit('socket error', Object.assign(new Error(code), { code }));
    else socket.emit('connect');
  });
  return socket;
};
"""
RPC = """
exports.Client = class {
  call(method, _args, done) {
    done(null, [{ name: 'kr-relay', pid: 7, pm2_env: {
      status: 'online', restart_time: 2, env: { KR_RELAY_TOKEN: 'do-not-print' } } }]);
  }
};
"""


@pytest.fixture
def pm2(tmp_path):
    if NODE is None:
        pytest.skip("node is not available")
    folder = tmp_path / "npm" / "node_modules" / "pm2"
    for name, source in (("pm2-axon", AXON), ("pm2-axon-rpc", RPC)):
        (folder / "modules" / name).mkdir(parents=True)
        (folder / "modules" / name / "index.js").write_text(source, encoding="utf-8")
    (folder / "paths.js").write_text("", encoding="utf-8")
    launcher = tmp_path / "npm" / "pm2.cmd"
    launcher.write_text("", encoding="utf-8")
    return launcher


def read(launcher, error=""):
    return subprocess.run([NODE, str(READER), str(launcher)], capture_output=True, text=True,
                          timeout=20, check=False,
                          env={"PATH": "", "FAKE_ERROR": error, "PM2_READ_TIMEOUT_MS": "300"})


def test_lists_apps_without_their_environment(pm2):
    result = read(pm2)
    assert result.returncode == 0, result.stderr
    app, = json.loads(result.stdout)
    assert (app["name"], app["pid"], app["pm2_env"]["restart_time"]) == ("kr-relay", 7, 2)
    assert "do-not-print" not in result.stdout + result.stderr


@pytest.mark.parametrize(("error", "code"), [
    ("EPERM", 4), ("EACCES", 4), ("ENOENT", 3), ("ECONNREFUSED", 3), ("SILENT", 5)])
def test_unreachable_daemon_is_reported_by_kind(pm2, error, code):
    result = read(pm2, error)
    assert result.returncode == code and result.stdout == "" and result.stderr.strip()


def test_missing_pm2_is_reported(tmp_path):
    if NODE is None:
        pytest.skip("node is not available")
    assert read(tmp_path / "nowhere" / "pm2.cmd").returncode == 2
