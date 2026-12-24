# Mushroom Throne runtime candidate (Holodeck t-085)

ArtJob 84083's delivered, approved shape-only model is 90,000 triangles. Keep that
artifact immutable. Before a room placement, prepare a separate private static
candidate with the existing Blender probe, a 10,000-triangle maximum and
a digest-bound receipt. This is not catalog promotion or a headset benchmark.

On Ferngrotto after the software PR merges, run from the Conductor checkout
with the existing Python and configured Blender executable:

```powershell
$cfg = pm2 env 2
$b = (($cfg | Select-String '^KR_MESH_BLENDER_EXECUTABLE:').Line -replace '^KR_MESH_BLENDER_EXECUTABLE:\s*','').Trim()
$s = (($cfg | Select-String '^KR_MESH_STAGING_ROOT:').Line -replace '^KR_MESH_STAGING_ROOT:\s*','').Trim()
python ops/home-server/prepare_runtime_mesh.py --blender "$b" --source (Join-Path $s 'artjob-84083-attempt-1\validated.glb') --sha256 18f2e089db049304a16955aac28a29d8a49e3946709c831e7482e99b2307edc4 --output 'D:\holodeck-work\mushroom-throne-runtime-v1'
```

If the staging file no longer exists, use the immutable delivered model path
instead; the same SHA must match. The destination must be absent. A failed
attempt must not overwrite it. Only the new candidate directory is written;
no ArtJob, catalog, room or relay state is changed. The printed receipt records
actual Blender re-import metrics, source digest and candidate digest. Inspect
silhouette and dimensions before authorizing placement; check rendering and
frame timing on Quest 2 separately. Do not label it a textured output.

## 2026-12-18: runtime-v1 was torn; regenerate

The first candidate (sha256 47428646…, 702,356 bytes) passed every digest check
but was 61% open edges: glTF import keeps one vertex per face corner, so the
decimator treated the throne as loose triangles and pulled it apart. The probe
now welds coincident points (a millionth of the model diagonal) before
decimating, shades smooth, and refuses any result whose open-edge share
exceeds max(1.5 x source, 2%). Reproduced locally with Blender 5.2.5 from the
delivered original: old code gave byte-identical 47428646…; fixed code gives a
closed 9,000-triangle mesh (0.06% open edges, 221,316 bytes). It was never
recorded in Kind Robots. Regenerate to a new output directory and replace the
unrecorded runtime-v1 folder's two files.

## 2026-12-23: the relay does this itself (t-015)

Between jobs the relay writes `runtime-v1/` into the delivery folder of every
delivered model that has none, newest first, each tried once per relay start.
Nothing needs running by hand; the command above is for a single re-made copy.
The copy is still a candidate: Kind Robots serves it after an admin approves it.
