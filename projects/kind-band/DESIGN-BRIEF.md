# Kind Band — private music platform

Independent coordination in Conductor; Kind Robots owns catalog, admin and identity; Holodeck owns play/runtime. Source: owner direction 2026-12-21 PT and merged Conductor #9182. Master issue [#7738](https://github.com/silasfelinus/kind_robots/issues/7738).

## Catalog contract
Title-only entries may be created without a licensed recording. Track composition, arrangement and recording identity separately; each attachment must carry source, rights state, author/uploader, revision and permission scope. Only authorized playable parts are exposed to the runtime. Catalog seeds are an onboarding handoff, not production data or proof of content readiness. Resolve ambiguous titles/artists before source attachment. 

## Seed and exercise handoff
The [seed catalog](seed-catalog.json) contains 200 unique title rows across ten instrument collections and 50 Greatest Hits tags. Rights are unreviewed and sources empty; do not treat these as available songs. The [original practice and preset draft](practice-presets.json) provides initial implementation fixtures. Runtime data belongs in Kind Robots, not this coordination repository.

## Migration
Holodeck t-111 and t-113–t-124 moved verbatim except milestone assignment, dependencies on new catalog tasks and the external t-107 integration readiness check. Historical cancelled redirects in Holodeck reserve old IDs; they are not completion receipts. Existing merged work and notes remain under the original IDs in Kind Band. No separate runtime or jobs. Cross-project YouTube availability is a documented integration prerequisite rather than an invalid local dependency.
