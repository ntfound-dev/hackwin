# Build the critical loop

## Scope
One end-to-end path only. Define the critical user journey with observable assertions before coding. Thin UI, single authoritative state, stable integration interfaces. Keep production paths and simulations explicit.

## Engineering
- Inspect repo, branch, and real integration docs before editing. Never erase user changes.
- Verify SDK versions and documented APIs. For blockchain: check chain, wallet consent, transaction status, and state. Never request private keys.
- Test happy path plus failure, retry, and stale data. A mock test does not prove production integration.
- Record commit, build, URL, and network identifiers for the deployed revision. No fabricated deployment.

## Visual bar
The interface must look intentional, not like a default template. Before claiming a visual pass:
- Capture actual renders of the critical flow at desktop and mobile.
- Check hierarchy, contrast (WCAG AA where applicable), touch targets, and overflow.
- One idea per screen. No ornamental clutter or unlabeled dense screenshots.
- Compare against a named visual reference relevant to the category. Do not copy branded assets.
- If no browser or screenshot capability, mark visual QA blocked. Do not claim visual pass from code alone.

## Efficiency
- Targeted search and file ranges only. Exclude vendor, build, and generated directories.
- Batch compatible changes. Run targeted tests after fixes; full CI only at checkpoints and before release.
- Do not reread unchanged files. Cache source URLs and findings; refresh only when stale.
- After two failed fixes for the same symptom, stop and isolate. Do not poll unchanged CI in tight loops.
- One active workflow. Do not spawn duplicate agents or request many visual variants.
