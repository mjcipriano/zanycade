# Efficient overlay batches

Group uncovered favorites and personal-collection games by installed core. Reuse the existing renderer, style and installer. Each game's actions and original artwork still require review.

1. Capture core identity/hash, applicable configuration/remaps, controller profile, original presets/art and runtime status once per batch. Reuse cached source only at the matching pinned revision. Compare parsed option values rather than formatting.
2. If delegation helps, use one subagent with only the ROM IDs, exact revision, source-cache paths and expected result fields: actions, active players, input table, URLs/hashes and caveats. Keep deployment in the parent. Do not copy full conversation history.
3. Update the control catalog, placements, evidence and targets using existing schemas. Inspect originals and preserve instruction panels. Keep unresolved mappings pending.
4. Copy `templates/batch-job.example.json` to the private batch directory and fill paths. Run `python3 tools/build_overlay_batch.py /path/to/batch/job.json`. It regenerates the catalog, builds, renders, validates and packages. Detailed output goes to sibling `build-logs/`; the console prints one result per step. `--plan` prints commands without writes. Nonempty output directories are refused.
5. Inspect each play/help image once and run appropriate tests once. Recheck captured settings, run the installer plan, apply the authorized batch and independently verify assets, overrides and backups. Preserve the running session. Physical play tests remain separate.
6. Publish exact artifacts, originals, reviewed rollback records, evidence and inline examples. Update coverage/counts, commit/push, and record host health before/after.

Keep full manifests, source and logs on disk. Search exact symbols and narrow ranges; print summaries and failed checks. Batch independent reads/downloads. Do not reuse mappings merely because games share a parent or generic driver. No physical verification or LED assignment follows from a successful build.
