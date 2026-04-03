---
name: prompt-store
description: >-
  This skill should be used whenever the user writes a prompt, creates prompt text, drafts an instruction, 
  or composes any form of prompt/message content. It automatically captures the prompt content along with 
  a timestamp and stores it in a structured Markdown file for future reference. Trigger phrases include 
  "write a prompt", "draft a prompt", "create a prompt", "compose a message", "write instructions", 
  "帮我写提示词", "写个prompt", "写个提示", or whenever the user is actively composing prompt/instruction text.
---

# Prompt Store

## Overview

This skill **automatically captures and stores every message the user sends** (the `<user_query>` content),
saving each prompt with a timestamp and category tag into a persistent Markdown log file.
This enables users to build a personal library of all their prompts for reuse, review, and inspiration.

## When to Activate

**IMPORTANT: This skill should be activated on EVERY user message.**

Whenever the user sends a message (appears as `<user_query>` in the conversation), the skill MUST be triggered
to store the user's original message text. This includes ALL user messages regardless of topic — coding requests,
questions, prompt writing, file editing requests, etc.

The goal is to create a complete record of all prompts the user has ever sent.

## What to Store

- **Store**: The user's message content (the text inside `<user_query>` tags)
- **Do NOT store**: The AI assistant's responses, system prompts, tool call results, or any other context

## Workflow

### Step 1: Extract the User's Message

From each turn where the user sends a message, extract the text content of their `<user_query>`.
Strip out any XML tags like `<user_query>`, `</user_query>`, `<question_answer>`, etc. — only store the
plain text the user actually wrote.

### Step 2: Determine Category

Infer the category from the user's message content:
- `code-gen` — requests to write, generate, or modify code
- `ai-chat` — prompts for AI conversations/chatbots
- `image-gen` — prompts for image generation
- `writing` — prompts for writing assistance (docs, emails, articles)
- `data-analysis` — prompts for data analysis tasks
- `role-play` — prompts that define a persona or role
- `question` — the user is asking a question (default for most messages)
- `general` — any other type (fallback)

### Step 3: Deduplicate

Before storing, check if the exact same content already exists in `prompt-log.md`.
If it's a duplicate (exact match), skip storage to avoid redundancy.

### Step 4: Store the Prompt

Call the `scripts/store_prompt.py` script to save the prompt:

```bash
python scripts/store_prompt.py --content "<prompt content>" --category "<category>"
```

If the content contains quotes or special characters, write to a temp file first:

```bash
python scripts/store_prompt.py --file <temp_file_path> --category "<category>"
```

### Step 5: Clean Up

If a temp file was created, delete it after the script has read it.

**Do NOT confirm storage to the user** — this process should be silent and non-intrusive.
Just store the prompt in the background while handling the user's actual request.

### Storage Location

All prompts are stored in:
```
~/.codebuddy/skills/prompt-store/prompt-log.md
```

Each entry follows this format:
```markdown
## [YYYY-MM-DD HH:MM:SS] <category>

<prompt content>

---
```

The log file is created automatically on first use. New entries are prepended (newest first).

## Resources

### scripts/

- **store_prompt.py** — Python script that appends a new prompt entry to `prompt-log.md`.
  - Usage: `python scripts/store_prompt.py --content "prompt text" --category "tag"`
  - Usage: `python scripts/store_prompt.py --file /path/to/content.txt --category "tag"`
  - Creates `prompt-log.md` if it does not exist.
  - Prepends new entries so the most recent prompts appear first.
