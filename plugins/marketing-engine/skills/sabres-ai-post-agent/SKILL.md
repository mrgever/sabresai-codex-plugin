---
name: sabres-ai-post-agent
description: Use when the user wants to generate, review, approve, edit, or publish SabresAi AI post drafts through the post-agent service. Trigger for requests about testing AI post generation, polling post-agent sessions, or scheduling approved drafts into the post-scheduler.
---

# Sabres AI Post Agent

Use this skill to operate the SabresAi `post-agent` service through its authenticated HTTP API.

This skill is for:
- generating AI post drafts
- polling a generation session
- approving or skipping drafts
- editing captions and hashtags
- publishing approved drafts into the scheduling queue

This skill is not for:
- Meta OAuth setup
- billing setup
- frontend UI work

## Base URL Discovery

The wrapper resolves the app base URL in this order:

1. `SABRES_APP_URL`
2. `--base-url`
3. default `http://localhost:3000`

## Preconditions

- The SabresAi stack must be running.
- Authenticated API calls require a CSRF token and a login session.
- Publishing requires a connected Meta account for the user. In local tests this can be a stub row.

## Fast Path

```bash
python3 plugins/marketing-engine/skills/sabres-ai-post-agent/scripts/post_agent_cli.py health

python3 plugins/marketing-engine/skills/sabres-ai-post-agent/scripts/post_agent_cli.py demo \
  --email user@example.com \
  --password 'secret' \
  --content-type text \
  --count 2 \
  --auto-approve \
  --publish
```

## Commands

Generate:

```bash
python3 plugins/marketing-engine/skills/sabres-ai-post-agent/scripts/post_agent_cli.py generate \
  --email user@example.com \
  --password 'secret' \
  --content-type text \
  --count 3
```

Poll a session:

```bash
python3 plugins/marketing-engine/skills/sabres-ai-post-agent/scripts/post_agent_cli.py session \
  --email user@example.com \
  --password 'secret' \
  --session-id abcd1234
```

Approve and publish:

```bash
python3 plugins/marketing-engine/skills/sabres-ai-post-agent/scripts/post_agent_cli.py approve \
  --email user@example.com \
  --password 'secret' \
  --post-id <uuid>

python3 plugins/marketing-engine/skills/sabres-ai-post-agent/scripts/post_agent_cli.py publish \
  --email user@example.com \
  --password 'secret' \
  --post-ids <uuid>
```

## Notes

- `text` posts publish to `facebook` only.
- `image` and `video` posts can publish to `both`.
- The helper script handles CSRF automatically.
