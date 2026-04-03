# Prompt Store

A CodeBuddy skill that automatically captures and stores every prompt the user sends, saving each prompt with a timestamp and category tag into a persistent Markdown log file.

## Features

- **Auto-capture**: Automatically stores every user message (prompt) on each conversation turn
- **Timestamped**: Each entry includes a precise timestamp
- **Categorized**: Auto-classifies prompts (code-gen, ai-chat, image-gen, writing, question, etc.)
- **Deduplication**: Skips duplicate content to avoid redundancy
- **Silent operation**: Runs in the background without interrupting the user
- **UTF-8 BOM**: Handles Windows encoding properly to prevent garbled text

## File Structure

```
prompt-store/
├── SKILL.md              # Skill definition for CodeBuddy
├── scripts/
│   └── store_prompt.py   # Python script for storing prompts
├── prompt-log.md         # Stored prompts log (auto-generated)
└── README.md             # This file
```

## Usage

### As a CodeBuddy Skill

Place this directory under `~/.codebuddy/skills/prompt-store/`. The skill will be automatically triggered on every user message.

### Standalone Script

```bash
# Store a prompt directly
python scripts/store_prompt.py --content "Your prompt text" --category "general"

# Store from a file
python scripts/store_prompt.py --file /path/to/content.txt --category "code-gen"
```

### Categories

| Category       | Description                          |
|----------------|--------------------------------------|
| `code-gen`     | Code writing, generation, or editing  |
| `ai-chat`      | AI conversation/chatbot prompts      |
| `image-gen`    | Image generation prompts             |
| `writing`      | Writing assistance (docs, emails)    |
| `data-analysis`| Data analysis tasks                  |
| `role-play`    | Persona/role definition prompts      |
| `question`     | User questions                       |
| `general`      | Default fallback                     |

## Requirements

- Python 3.6+

## License

MIT
