# SabresAi Codex Plugin

![SabresAi logo](./plugins/marketing-engine/assets/logo.png)

Downloadable Codex plugin bundle for SabresAi services.

This repository packages two installable skills:

- `marketing-engine`
- `sabres-ai-post-agent`

## Download

- Latest release: [v0.1.1](https://github.com/mrgever/sabresai-codex-plugin/releases/tag/v0.1.1)
- Direct ZIP: [marketing-engine-plugin-0.1.1.zip](https://github.com/mrgever/sabresai-codex-plugin/releases/download/v0.1.1/marketing-engine-plugin-0.1.1.zip)

## What It Does

### `marketing-engine`

Uses the `marketing-engine` CLI to:

- analyze images and videos
- generate hooks, captions, CTAs, and hashtags
- create platform-adapted social post variants
- export JSON and Markdown outputs

### `sabres-ai-post-agent`

Uses the SabresAi app API to:

- generate AI post drafts
- poll post-generation sessions
- approve, skip, or edit drafts
- publish approved drafts into the scheduler queue

## Repository Layout

```text
plugins/
  marketing-engine/
    .codex-plugin/plugin.json
    README.md
    assets/
    skills/
      marketing-engine/
      sabres-ai-post-agent/
    scripts/
      package_plugin.py
```

## Install From Source

```bash
git clone https://github.com/mrgever/sabresai-codex-plugin.git
cd sabresai-codex-plugin
```

Plugin root:

```text
./plugins/marketing-engine
```

## Build Downloadable ZIP

```bash
python3 plugins/marketing-engine/scripts/package_plugin.py --output-dir ./dist/plugins --version 0.1.1
```

Archive output:

```text
./dist/plugins/marketing-engine-plugin-0.1.1.zip
```

## Prerequisites

### `marketing-engine`

You need a working `marketing-engine` CLI.

Resolution order:

1. `MARKETING_ENGINE_BIN`
2. `MARKETING_ENGINE_HOME`
3. `marketing-engine` on `PATH`
4. repo-local fallback

### `sabres-ai-post-agent`

You need a running SabresAi app stack.

Resolution order:

1. `SABRES_APP_URL`
2. `--base-url`
3. default `http://localhost:3000`

## Included Files

- Plugin manifest
- Marketplace entry
- Two installable skills
- Bootstrap helper for `marketing-engine`
- Packaging script
- Branded assets

## License

MIT
