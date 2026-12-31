# bog-witch — task history archive

Full `note:` prose for completed bog-witch tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-011 — Card frames and card backs

<!-- note:begin t-011 -->
Done: painted frames for familiar, potion and hex, on every enlarged card (kind_robots PR #8028). Left: the ingredient frame and the card backs. The game shows no card backs yet.

Original botanical bog-deck card back in approved Recipe Pen and Wash style, optimized 640x960 WebP (261524 bytes), registered in the shared art manifest and admin art room. WebP magic bytes and catalog test passed. Branch worker/bog-witch-t011-myawpify, head b2ed4037e6a88613dd7619c651183ff42303011a. Market card back, ingredient frame, implementation of face-down stacks and phone-size visual proof remain.

Partial scope merged in Kind Robots #8064 at a2a8269f9eb37198d9ae015206c82ee19b53a042. Exact head b2ed4037e6a88613dd7619c651183ff42303011a passed the Main ruleset TypeScript, Contract verifiers and verify checks, changed-file formatting and GitGuardian. Reviewed actual 640x960 botanical raster card back and art catalog registration. Market back, ingredient frame, face-down stack integration and phone visual proof remain. No release or deployment requested. Return Ready.

Finished in Kind Robots #8081, #8084 and #8088: a purple market back beside the bog back, both decks lying face down on the table with the bog's count on it, the frame round the ingredient pictures in the "Still in the bog" list, and thin painted borders for the small market cards. Looked at on the live site at phone, tablet and desktop size with a match in play.
<!-- note:end t-011 -->

## t-012 — Ingredients, curses, buttons and interface icons

<!-- note:begin t-012 -->
Done: five ingredients, the curse and the curse meter as cut-out paintings (kind_robots PRs #8028, #8029). Painted wooden boards for every button in the match, with lit and not-yet states, and painted icons for forage, keep, pass, renown, the harvest and whose turn it is (kind_robots PRs #8081, #8084). The skill and pace switches on the title page are still plain site controls; they go with t-021.
<!-- note:end t-012 -->
