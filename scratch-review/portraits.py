"""Living portraits courier: saves looks, queues art, and packs new drawings for review.

Usage: portraits.py run <commands.json> <looks dir or -> <out dir>
Commands: {"who","action"[,"key"]}; action look reads <looks dir>/<who>-look.png.
Prints only slot names and states. Pictures leave the runner only inside the encrypted package."""
import base64, json, os, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

BASE = os.environ.get('KR_BASE_URL', 'https://kindrobots.org')
TOKEN = os.environ['KR_API_TOKEN']
CAST = ('ruby', 'vivienne', 'serendipity', 'sabrina')


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


opener = urllib.request.build_opener(NoRedirect)


def call(path, body=None):
    headers = {'Authorization': 'Bearer ' + TOKEN}
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers['Content-Type'] = 'application/json'
    req = urllib.request.Request(BASE + '/api/serendipity/living-portraits/' + path, data=data, headers=headers)
    try:
        with opener.open(req, timeout=120) as r:
            return r.status, r.headers.get('Content-Type', ''), r.read()
    except urllib.error.HTTPError as e:
        return e.code, '', e.read()
    except OSError as e:
        return type(e).__name__, '', b''


def report(who):
    for _ in range(4):
        code, _, body = call(who)
        if code == 200:
            return json.loads(body)['data']
        time.sleep(10)
    print(who, 'report failed', code, flush=True)
    return None


def main(commands, looks, out):
    out.mkdir(parents=True, exist_ok=True)
    touched = []
    for c in commands:
        who, action = c['who'], c['action']
        assert who in CAST and action in ('look', 'start', 'make', 'keep', 'redo', 'watch')
        if who not in touched:
            touched.append(who)
        if action == 'watch':
            continue
        body = {'action': action, 'key': c.get('key', '')}
        if action == 'look':
            if (report(who) or {}).get('look'):
                print(who, 'already has a look; left alone', flush=True)
                continue
            body['image'] = 'data:image/png;base64,' + base64.b64encode((looks / f'{who}-look.png').read_bytes()).decode()
        code, _, raw = call(who, body)
        try:
            said = json.loads(raw).get('message', '')
        except ValueError:
            said = ''
        print(who, action, c.get('key', ''), code, said[:120], flush=True)
    had = len(list(out.iterdir()))
    end = time.time() + 60 * float(os.environ.get('WAIT_MINUTES', '60'))
    seen = {}
    while True:
        busy = False
        for who in touched:
            r = report(who)
            if not r:
                busy = True
                continue
            for slot, s in r['slots'].items():
                mark = (s['state'], s['take'], s['candidate'])
                if s['state'] != 'wanted' and seen.get((who, slot)) != mark:
                    seen[(who, slot)] = mark
                    print(time.strftime('%H:%M:%S'), who, slot, s['state'], 'take', s['take'], flush=True)
                busy |= s['state'] in ('drawing', 'waiting')
                name = out / f"{who}__{slot.replace(':', '-')}__t{s['take']}"
                if s['candidate'] and not list(out.glob(name.name + '.*')):
                    code, kind, raw = call(f'{who}/media?candidate=1&slot=' + urllib.parse.quote(slot))
                    if code == 200:
                        ext = kind.split('/')[-1].split(';')[0]
                        Path(f'{name}.{ext}').write_bytes(raw)
                    else:
                        print(who, slot, 'file', code, flush=True)
        if not busy:
            print('nothing in progress', flush=True)
            return
        if time.time() > end or len(list(out.iterdir())) > had:
            return
        time.sleep(float(os.environ.get('POLL_SECONDS', '45')))


main(json.loads(Path(sys.argv[2]).read_text()), Path(sys.argv[3]), Path(sys.argv[4]))
