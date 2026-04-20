# Marketing Engine Plugin

Installable Codex plugin bundle for SabresAi services.

Included skills:

- `marketing-engine`
- `sabres-ai-post-agent`

## Quick Install

Use this folder as the plugin root:

```text
plugins/marketing-engine
```

Or download the packaged ZIP from the GitHub release and install that bundle.

## Skills

### `marketing-engine`

Turns media into marketing-ready outputs:

- hooks
- captions
- CTAs
- hashtags
- platform-adapted variants

### `sabres-ai-post-agent`

Works against a running SabresAi app:

- generate drafts
- review and edit drafts
- approve or skip drafts
- publish approved drafts

## Runtime Configuration

### `marketing-engine`

The wrapper resolves the executable in this order:

1. `MARKETING_ENGINE_BIN`
2. `MARKETING_ENGINE_HOME`
3. `marketing-engine` on `PATH`
4. repo-local fallback

### `sabres-ai-post-agent`

The wrapper resolves the SabresAi app URL in this order:

1. `SABRES_APP_URL`
2. `--base-url`
3. default `http://localhost:3000`

## Build The ZIP

```bash
python3 scripts/package_plugin.py --output-dir ../../dist/plugins --version 0.1.1
```
