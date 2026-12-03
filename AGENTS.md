# ForgeMoji

Original emoji artwork (163 SVGs and 163 transparent 192x192 PNGs) mapped to ordinary Unicode, published as `@forgesworn/forgemoji`, with a JavaScript lookup (`definitions`, `artwork`, `vectorArtwork`, `withSkinTone`) and a `manifest.json`. Needs: a browser or Node.js to read static SVG and PNG files. No network, no account, no money, no Nostr, no Lightning. The module only exposes metadata and Unicode helpers: it must never fetch images, contact an API, inject a CDN or add analytics. Generated assets are committed, and CI fails if they are stale.

## Build & Test

| Command | Purpose |
|---------|---------|
| `npm ci` | Install dependencies (Node 22+; CI uses Node 24) |
| `npm run build` | Rebuild PNG metadata, vectors, gallery and vector review |
| `npm run build:svg` | Rebuild vectors, gallery and vector review (what CI runs) |
| `npm test` | Run `node --test` (`test/pack.test.mjs`) |
| `npm run verify:vectors` | Check the SVG set |
| `npm run verify:archive` | Check the vector archive (`python3 scripts/vector_archive.py --check`) |
| `npm run optimize:vectors` | Optimise vector masters, then `build:svg` |
| `npm run rebuild:vectors` | Reconstruct vectors from sources (python3), optimise, then `build:svg` |
| `npm run build:archive` | Rebuild the vector archive |
| `npm run preview` | Serve the gallery on 127.0.0.1:8765 |
| `npm pack --dry-run` | Check the published file list |

CI (`.github/workflows/verify.yml`) runs `npm ci`, `npm run build:svg`, a `git diff --exit-code` over `svg`, `manifest.json`, `index.html`, `vector-review.html` and the three focused review pages, then `npm test`, `npm run verify:archive` and `npm pack --dry-run`. There is no separate lint or typecheck script.

## Structure

```
svg/ png/            Distribution artwork
sources/ prompts/    Original sprite sheets and exact generation prompts
scripts/             Build, vector authoring (python3) and verification scripts; definitions.mjs maps emoji to sprite cells
review/vectors/      Comparison pages and archived drawings
test/                pack.test.mjs
index.mjs index.d.ts Package entry point and types
manifest.json        Generated emoji manifest
index.html vector-review.html   Generated galleries (no external requests)
```

## Conventions

- British English in prose and comments.
- Each image maps to ordinary Unicode. Brand entries use `kind: "custom"`, category `forgesworn` and exact `:fs_*:` shortcodes; Bitcoin is `kind: "symbol"` (U+20BF).
- Tone `0` is the yellow default; `1` to `5` map to U+1F3FB to U+1F3FF. Hand gestures keep all six variants.
- SVGs contain paths, gradients, masks and small filters only: no embedded rasters, scripts or external resources. Respect the per-file size budgets documented in the README.
- Original PNGs and unrelated SVGs stay byte-for-byte unchanged unless the task is about them.

## Key Files

| File | Purpose |
|------|---------|
| `manifest.json` | Canonical sequences, slugs, kinds, file paths, byte counts, SHA-256 hashes |
| `index.mjs` | Metadata exports and `withSkinTone` |
| `scripts/definitions.mjs` | Semantic row/column mapping from sprite sheets |
| `scripts/build.mjs`, `scripts/build-vectors.mjs` | Generate PNGs, manifest and vector metadata |
| `scripts/verify-vectors.mjs` | SVG constraint checks |
| `package.json` | Exports and the `files` allow-list |

## Common Pitfalls

- Never hand-edit generated files (`manifest.json`, `index.html`, `vector-review.html`, review pages). Change the generator, run `npm run build:svg`, and commit the result, or CI fails on the `git diff` check.
- Do not add runtime dependencies or any network behaviour to `index.mjs`.
- Do not add third-party artwork. The sacred stone reference photograph is not redistributed.
- Unknown emoji and unknown shortcodes must fall back to platform text; do not invent entries.
- Matching must normalise variation selector U+FE0F; use the manifest's canonical sequence when sending.
