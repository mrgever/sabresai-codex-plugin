---
name: marketing-engine
description: Use when the user wants to analyze images or videos and generate platform-ready marketing posts with the SabresAi marketing-engine CLI. Trigger for requests about turning media into hooks, captions, CTAs, hashtags, or social post variants through the existing CLI instead of ad hoc prompting.
---

# Marketing Engine

Use this skill to run the SabresAi `marketing-engine` CLI.

This skill is for:
- analyzing media assets
- generating social post variants
- applying brand configs
- exporting JSON and Markdown outputs
- batch generation for folders of assets

This skill is not for:
- social publishing
- paid ads account setup
- billing
- dashboard UI changes

## CLI Discovery Order

The wrapper resolves the CLI in this order:

1. `MARKETING_ENGINE_BIN`
2. `MARKETING_ENGINE_HOME`
3. `marketing-engine` on `PATH`
4. repo-local fallback at `content-agent/.venv/bin/marketing-engine`

## Bootstrap

If the CLI is not installed yet, bootstrap it from source:

```bash
python3 plugins/marketing-engine/skills/marketing-engine/scripts/bootstrap_marketing_engine.py \
  --source-dir /path/to/marketing-engine-source
```

## Default Workflow

1. Confirm the CLI exists.
2. Choose one asset or an input directory.
3. Optionally choose a brand config.
4. Run `analyze`, `generate`, or `batch`.
5. Read outputs from `content-agent/output/`.

## Fast Path

Run the bundled wrapper:

```bash
python3 plugins/marketing-engine/skills/marketing-engine/scripts/marketing_engine_cli.py analyze \
  --file /absolute/path/to/file.jpg

python3 plugins/marketing-engine/skills/marketing-engine/scripts/marketing_engine_cli.py generate \
  --file /absolute/path/to/file.jpg \
  --platform instagram
```

## Commands

Analyze:

```bash
python3 plugins/marketing-engine/skills/marketing-engine/scripts/marketing_engine_cli.py analyze \
  --file /absolute/path/to/file.jpg
```

Generate:

```bash
python3 plugins/marketing-engine/skills/marketing-engine/scripts/marketing_engine_cli.py generate \
  --file /absolute/path/to/file.jpg \
  --platform instagram \
  --tone premium \
  --language he \
  --variants 4
```

Batch:

```bash
python3 plugins/marketing-engine/skills/marketing-engine/scripts/marketing_engine_cli.py batch \
  --input-dir /absolute/path/to/input \
  --platform instagram \
  --brand-config /absolute/path/to/brand.json
```

## Notes

- This plugin intentionally wraps the existing CLI instead of duplicating business logic.
- Outputs are written to the source checkout's `output/` directory.
- Organic content generation is the stable path right now.
- Ads generation and full orchestration remain partial.
- For public distribution, prefer setting `MARKETING_ENGINE_BIN` or `MARKETING_ENGINE_HOME` instead of relying on repo-local fallback.
