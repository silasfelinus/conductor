"""Fetch the finished ArtJobs of a round ledger as WebP files. Read only."""
import io, json, os, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin, urlparse

import yaml
from PIL import Image

BASE = 'https://kindrobots.org'
TOKEN = os.environ['KR_API_TOKEN']


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


opener = urllib.request.build_opener(NoRedirect)


def get(url):
    req = urllib.request.Request(url, headers={'Authorization': 'Bearer ' + TOKEN})
    try:
        with opener.open(req, timeout=60) as r:
            return r.status, r.headers, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers, e.read()
    except OSError as e:
        return type(e).__name__, {}, b''


def one(subject):
    job = next(iter((subject.get('jobs') or {}).values()), None)
    if not job:
        return subject['key'], job, 'not submitted yet'
    code, _, body = get(f'{BASE}/api/art/queue/{job}')
    if code != 200:
        return subject['key'], job, f'HTTP {code}'
    data = json.loads(body).get('data') or {}
    record = data.get('job') or data
    status, image = record.get('status'), record.get('artImageId')
    if status != 'DONE' or not isinstance(image, int):
        return subject['key'], job, status
    url = f'{BASE}/api/art/images/{image}/file'
    for _ in range(4):
        code, headers, body = get(url)
        if code not in (301, 302, 303, 307, 308):
            break
        url = urljoin(url, headers['Location'])
        p = urlparse(url)
        assert p.scheme == 'https' and p.netloc == 'kindrobots.org' and p.path.startswith('/images/')
    if code != 200:
        return subject['key'], job, f'DONE, file HTTP {code}'
    img = Image.open(io.BytesIO(body)).convert('RGB')
    img.save(out / f"{subject['key']}.webp", 'WEBP', quality=92, method=6)
    return subject['key'], job, f'DONE {img.width}x{img.height}'


out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
subjects = yaml.safe_load(Path(sys.argv[1]).read_text())['subjects']
# Look once a minute until every render is finished or WAIT_MINUTES run out.
left, end, seen = subjects, time.time() + float(os.environ.get("WAIT_MINUTES", "0")) * 60, {}
while True:
    with ThreadPoolExecutor(max_workers=2) as pool:
        states = list(pool.map(one, left))
    for key, job, state in states:
        if seen.get(key) != state:
            print(time.strftime('%H:%M:%S'), job, key, state, flush=True)
            seen[key] = state
    over = {key for key, _, state in states if str(state).startswith(('DONE ', 'FAILED', 'CANCEL'))}
    left = [s for s in left if s['key'] not in over]
    if not left or time.time() > end:
        break
    time.sleep(60)
# look 2
