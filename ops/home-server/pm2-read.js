'use strict';

// Read PM2's process list without ever starting PM2.
//
// Every pm2 command, `pm2 jlist` included, launches a new PM2 daemon when it
// cannot reach one, and it treats a refused connection the same way: a PM2
// started as administrator refuses a normal window. A check that runs every
// five minutes can therefore leave another daemon behind each time. This talks
// to the existing daemon's socket directly and only reports.
//
// Exit 0: JSON list on stdout. 3: no daemon. 4: a daemon is there but refused
// this account. 5: no answer in time. 2: anything else.
// Usage: node pm2-read.js [path to pm2, its launcher, or its folder]

const fs = require('fs');
const os = require('os');
const path = require('path');
const { safeSnapshot } = require('./pm2-jlist-snapshot.js');

const EXIT = { failed: 2, absent: 3, refused: 4, silent: 5 };
const TIMEOUT_MS = Number(process.env.PM2_READ_TIMEOUT_MS) || 20000;

function leave(code, message) {
  process.stderr.write(`${message}\n`);
  process.exit(code);
}

function pm2Folder(hint) {
  const candidates = [];
  if (hint) {
    let real = hint;
    try {
      real = fs.realpathSync(hint);
    } catch {
      // A missing hint still leaves the usual places to try.
    }
    const beside = path.dirname(hint);
    candidates.push(
      real,
      path.resolve(path.dirname(real), '..'),
      path.join(beside, 'node_modules', 'pm2'),
      path.join(beside, '..', 'pm2'),
      path.join(beside, '..', 'lib', 'node_modules', 'pm2'),
    );
  }
  if (process.env.APPDATA) {
    candidates.push(path.join(process.env.APPDATA, 'npm', 'node_modules', 'pm2'));
  }
  return candidates.find((folder) => fs.existsSync(path.join(folder, 'paths.js')));
}

function load(folder, name) {
  const bundled = path.join(folder, 'modules', name);
  return require(
    fs.existsSync(bundled) ? bundled : require.resolve(name, { paths: [folder] }),
  );
}

function socketPath() {
  if (process.platform === 'win32') return '\\\\.\\pipe\\rpc.sock';
  return path.join(process.env.PM2_HOME || path.join(os.homedir(), '.pm2'), 'rpc.sock');
}

function main() {
  const folder = pm2Folder(process.argv[2]);
  if (!folder) leave(EXIT.failed, 'pm2 is not installed where this check can find it');
  const axon = load(folder, 'pm2-axon');
  const rpc = load(folder, 'pm2-axon-rpc');
  const socket = axon.socket('req');
  const client = new rpc.Client(socket);

  setTimeout(
    () => leave(EXIT.silent, 'the PM2 daemon did not answer in time'),
    TIMEOUT_MS,
  );
  const failed = (error) => {
    const code = (error && error.code) || 'unknown';
    if (code === 'EPERM' || code === 'EACCES') {
      leave(EXIT.refused, `a PM2 daemon is running but refused this account (${code})`);
    }
    leave(EXIT.absent, `no PM2 daemon is reachable (${code}); not starting one`);
  };
  socket.on('error', failed);
  socket.on('ignored error', failed);
  socket.on('socket error', failed);
  socket.on('reconnect attempt', () => failed(null));
  socket.once('connect', () => {
    client.call('getMonitorData', {}, (error, list) => {
      if (error) leave(EXIT.failed, 'the PM2 daemon could not list its apps');
      let text;
      try {
        text = JSON.stringify(safeSnapshot(list));
      } catch {
        leave(EXIT.failed, 'the PM2 daemon returned an unreadable list');
      }
      process.stdout.write(text, () => process.exit(0));
    });
  });
  socket.connect(socketPath());
}

main();
