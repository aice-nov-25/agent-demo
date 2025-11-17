# Code Reviewer Agent Setup

## Installation

1. Clone the project:
```bash
git clone <repository_url>
```

2. Create a virtual environment and install dependencies:
```bash
uv venv
uv sync
```

3. Configure environment variables:
```bash
cp sample.env .env
```
Replace YOUR_KEY_HERE with your Google genAI API key.

## Running the Agent

### From the Command Line:
Run the agent in your terminal:
```bash
uv run adk run code_reviewer
```

### From Web Dashboard:
Run the web UI for enhanced tool call logging and diagnostics:
```bash
uv run adk web
```

## Usage
After starting the agent:
- Try chatting with the agent to review files
- Place files you want reviewed in `code_to_review/` directory
- The agent will provide feedback on code quality and best practices

How can we make this more useful?

- Create a tool for the commenter agent to insert comments into the review file at the correct line reference.

- Make a custom tool that allows the root agent to look at other directories.

- Enhance the architecture with a workflow agent to review the whole codebase and return a summary.

- Create a code model subagent to edit the code automatically. Maybe we can take a leaf out of aider's book and use git
  to make this safer to the codebase?
