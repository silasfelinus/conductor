"""Living portraits courier: queue drawings through the normal art queue and collect finished ones.

Usage: portraits.py <jobs.json> <source pictures dir> <out dir> <state.json>
Each job: {name, body, <image field>: <source picture name>}. Prints names and states only; pictures
leave the runner only inside the encrypted package."""
import base64, io, json, os, sys, time, urllib.error, urllib.request
from pathlib import Path
from urllib.parse import urljoin, urlparse

BASE = os.environ.get('KR_BASE_URL', 'https://kindrobots.org')
TOKEN = os.environ['KR_API_TOKEN']
IMAGES = ('sourceImageBase64', 'firstImageBase64', 'secondImageBase64')
TYPES = {'image/webp': 'webp', 'image/png': 'png', 'image/jpeg': 'jpg', 'video/mp4': 'mp4', 'video/webm': 'webm'}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


opener = urllib.request.build_opener(NoRedirect)


def call(url, body=None):
    headers = {'Authorization': 'Bearer ' + TOKEN}
    if body is not None:
        headers['Content-Type'] = 'application/json'
        body = json.dumps(body).encode()
    try:
        with opener.open(urllib.request.Request(url, data=body, headers=headers), timeout=120) as r:
            return r.status, r.headers, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers, e.read()
    except OSError as e:
        return type(e).__name__, {}, b''


def picture(folder, name):
    path = next(p for p in sorted(folder.glob(name + '.*')))
    kind = {'.png': 'png', '.webp': 'webp', '.jpg': 'jpeg'}[path.suffix]
    return f'data:image/{kind};base64,' + base64.b64encode(path.read_bytes()).decode()


def save(image, out, name):
    url = f'{BASE}/api/art/images/{image}/file'
    for _ in range(4):
        code, headers, body = call(url)
        if code not in (301, 302, 303, 307, 308):
            break
        url = urljoin(url, headers['Location'])
        assert urlparse(url).scheme == 'https' and urlparse(url).netloc == urlparse(BASE).netloc
    kind = (headers.get('Content-Type') or '').split(';')[0]
    if code != 200 or kind not in TYPES:
        return f'file {code} {kind}'
    (out / f'{name}.{TYPES[kind]}').write_bytes(body)
    return f'saved {len(body)} bytes'


jobs, sources, out, state_file = json.loads(Path(sys.argv[1]).read_text()), *map(Path, sys.argv[2:5])
out.mkdir(parents=True, exist_ok=True)
state = json.loads(state_file.read_text()) if state_file.exists() else {}
say = lambda *a: print(time.strftime('%H:%M:%S'), *a, flush=True)
for job in jobs:
    name = job['name']
    if name in state:
        continue
    body = dict(job['body'])
    for field in IMAGES:
        if field in job:
            body[field] = picture(sources, job[field])
    code, _, raw = call(f'{BASE}/api/art/enqueue', body)
    try:
        answer = json.loads(raw)
    except ValueError:
        answer = {}
    data = answer.get('data') or {}
    say(name, 'queued' if data.get('jobId') else 'REFUSED', code, data.get('jobId', ''), str(answer.get('message', ''))[:160])
    if data.get('jobId'):
        state[name] = {'job': data['jobId'], 'status': 'PENDING'}
for path in ('control', 'estimate'):
    # Numbers and switches only, so nothing about other art is shown.
    code, _, raw = call(f'{BASE}/api/art/queue/{path}')
    data = (json.loads(raw).get('data') or {}) if code == 200 else {}
    flat = {f'{k}.{j}': w for k, v in data.items() if isinstance(v, dict) for j, w in v.items()} | data
    say('queue', path, code, {k: v for k, v in flat.items() if isinstance(v, (bool, int, float))})
end, had = time.time() + 60 * float(os.environ.get('WAIT_MINUTES', '2')), len(list(out.iterdir()))
while True:
    for name, held in state.items():
        if held['status'] in ('SAVED', 'FAILED', 'CANCELLED'):
            continue
        code, _, raw = call(f"{BASE}/api/art/queue/{held['job']}")
        if code != 200:
            say(name, held['job'], 'status', code)
            continue
        row = json.loads(raw)['data']['job']
        status = row.get('status')
        if status == 'DONE' and row.get('artImageId'):
            note = save(row['artImageId'], out, name)
            held['image'] = row['artImageId']
            say(name, held['job'], 'DONE image', row['artImageId'], note)
            status = 'SAVED' if note.startswith('saved') else status
        elif status != held['status']:
            say(name, held['job'], status)
        held['status'] = status
    state_file.write_text(json.dumps(state))
    if all(h['status'] in ('SAVED', 'FAILED', 'CANCELLED') for h in state.values()):
        print('nothing in progress', flush=True)
        break
    if time.time() > end or len(list(out.iterdir())) > had:
        break
    time.sleep(float(os.environ.get('POLL_SECONDS', '30')))
