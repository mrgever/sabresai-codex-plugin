# SabresAi Codex Plugin

Downloadable Codex plugin bundle for SabresAi services.

This repository packages two installable skills:

- `marketing-engine`
- `sabres-ai-post-agent`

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
    skills/
      marketing-engine/
      sabres-ai-post-agent/
    scripts/
      package_plugin.py
```

## Build Downloadable ZIP

```bash
python3 plugins/marketing-engine/scripts/package_plugin.py --output-dir ./dist --version 0.1.0
```

The archive will be written to:

```text
./dist/marketing-engine-plugin-0.1.0.zip
```

## Install From Source

Clone the repository and use the plugin folder:

```bash
git clone https://github.com/mrgever/sabresai-codex-plugin.git
cd sabresai-codex-plugin
```

The plugin root is:

```text
./plugins/marketing-engine
```

## Skill Prerequisites

### `marketing-engine`

You need a working `marketing-engine` CLI.

The bundled wrapper resolves it in this order:

1. `MARKETING_ENGINE_BIN`
2. `MARKETING_ENGINE_HOME`
3. `marketing-engine` on `PATH`
4. repo-local fallback

### `sabres-ai-post-agent`

You need a running SabresAi app stack.

The bundled wrapper resolves the app base URL in this order:

1. `SABRES_APP_URL`
2. `--base-url`
3. default `http://localhost:3000`

## Release Artifact

GitHub releases should attach the generated ZIP file so users can download the plugin directly.

## License

MIT
