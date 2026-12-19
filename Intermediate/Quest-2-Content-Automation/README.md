# Content automation bot

Intermediate Quest 2 — Adithya Jayachandran

This n8n workflow monitors the Arduino blog and uses a locally hosted Qwen model to draft captions for LinkedIn, Instagram and X. The drafts are sent to a Discord channel for human review, rather than being published to social media automatically.

## Project files

- [workflow.json](workflow.json) — importable n8n workflow (credentials removed; inactive on import).
- [Content_Automation_Demo.mp4](Content_Automation_Demo.mp4) — 44-second demonstration of a successful workflow execution and delivery to Discord.

## How it works

1. RSS Feed Trigger polls `https://blog.arduino.cc/feed/` once per minute for new articles.
2. Basic LLM Chain passes each article's title, summary and link into a prompt.
3. Ollama Chat Model runs `qwen2.5:3b` locally and returns three English captions.
4. Discord sends the drafts and original article link to `#content-approval` using a webhook.

## Setup (macOS)

Tested with n8n 2.50.16, Node.js 24.24.0 and Ollama 0.40.24.

Install compatible Node.js and Ollama using Homebrew:

```bash
brew install node@24 ollama
export PATH="$(brew --prefix node@24)/bin:$PATH"
npx n8n
```

In a separate terminal, start Ollama:

```bash
ollama serve
```

In another terminal, download the local model:

```bash
ollama pull qwen2.5:3b
```

Open `http://localhost:5678`, create a workflow and import `workflow.json` from the workflow menu. Configure the Ollama Chat Model credential with base URL `http://127.0.0.1:11434` and select `qwen2.5:3b`. No AI API key is required locally.

In your own Discord server, create a text channel for approvals and add an incoming webhook through the channel's Integrations settings. In n8n, configure a Discord webhook credential using that URL and select it on the Discord node. Keep the URL private; anyone possessing it can send messages to the channel.

Execute the workflow manually and check Discord for three draft captions and the source link. Once verified, publish the workflow to activate scheduled monitoring (both n8n and Ollama must remain running, and the Mac needs internet access).

## Review and limitations

The demo shows one manual end-to-end execution. The published RSS trigger is configured to detect new articles automatically. The bot does not implement automatic social posting or a separate approval button; a person reviews the drafts in Discord. The local model may misstate facts or dates, so the reviewer must check the source article before publishing. Discord messages also have length limits, so unusually long model outputs may need shortening.

The repository contains no live webhook URL, API key or local credential identifiers.
