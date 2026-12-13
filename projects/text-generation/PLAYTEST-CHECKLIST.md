# Text generation: human testing checklist

Every finite task (t-001 to t-022) is done. This is optional hands-on testing, not a gate. Feedback goes to TALKBACK.md or a new task.

Where: kindrobots.org, signed in as an admin, at Admin, then Text Manager (`/admin/text-manager`). The Art Manager's text lane links there too.

1. **Splash and status.** The art splash shows whether a local worker is online and the GPU state (art, text or hold).
2. **Choose a checkpoint.** Only checkpoints the home GPU serves are selectable; anything else shows as disabled.
3. **Queue a request.** Write a prompt, optionally add a system prompt, and pick Text or JSON, a priority, a start time (now or later), a due window, max tokens and temperature. Then queue it. The Latest card follows it from pending to done, with copy and a Todo handoff.
4. **Queue view.** The job appears with its status. Reuse refills the composer from any earlier job.
5. **Duties.** Scheduled duties (recurring text jobs) can be created and paused.
6. **Art keeps going.** Queue text while art is rendering; art should keep its turn on the GPU, and text should slot in at art boundaries or by deadline.

Known limits: generation is local only (Ollama on Ferngrotto), with no cloud fallback. A batch's first job pays the model load (about 15 to 20 s for 8B).
