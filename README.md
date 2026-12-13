# LLM Project Wiki

A Markdown memory system for coding agents working across many sessions. One setup prompt gives your agent a way to remember decisions, trace connections across the codebase and check which advice still applies.

**[Open the copyable prompt](https://raw.githubusercontent.com/samrusani/llm-project-wiki/main/PROMPT.md)** · [Read the rules](PROMPT.md) · [See the worked example](EXAMPLE.md) · [Try the demo](demo/)

## Why connect the code to its history?

An order appears on screen but is missing from a CSV. Changing one line would make it appear. Can a coding agent also find the decision that explains why that change would break monthly reconciliation?

I adapted [Andrej Karpathy’s LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) for software projects that span many sessions. I wanted the next agent to find the reasons behind the code, especially when the decision, the implementation and the symptom use different words.

## What this prompt does

It asks a coding agent to maintain a plain Markdown wiki in your project. The agent reads three short files at startup. It opens deeper material as needed.

| File | Question it answers |
| --- | --- |
| `NOW.md` | Where did we stop, and what limits still apply? |
| `RULES.md` | Which standing directions did the owner give? |
| `INDEX.md` | Where should I look next? |

The wiki keeps current facts separate from history. When an answer takes several sources to work out, the agent saves the explanation with its evidence and the conditions that would change it. A later agent can search for the underlying decision or symbol and find the conclusions that need another look.

## Use it

1. Open a project in a coding agent that can read and write local files. The generated checker uses Python 3. Search uses ripgrep or grep.
2. Read [PROMPT.md](PROMPT.md) and paste the [raw text](https://raw.githubusercontent.com/samrusani/llm-project-wiki/main/PROMPT.md) into the agent once. Alternatively, give the agent the file and ask it to follow the setup instructions.
3. Review the changes to `wiki/` and the agent's startup instructions. Decide where to keep project memory before sharing a repository. An ignored wiki needs its own backup.
4. Start a fresh session and ask a question that crosses two areas. See whether the agent can explain the connection, cite evidence and identify what it still cannot establish.

The prompt works as a setup request for a new wiki or a gradual upgrade to an existing one. It asks the agent to build and test a local checker. This repository contains the prompt and a small example. Different agents may implement the checker differently.

## Connect an existing wiki

After setup, try this follow-up. Replace the bracketed text with a workflow that crosses team or component boundaries.

> Trace [a saved order through reporting and monthly reconciliation] across the existing wiki. Search both the words a user would use and the names in the code. Where does one part of the project rely on a decision made in another? Verify those connections, update the relevant pages and explain what would invalidate the conclusion. Show me one assumption you could confirm, any unresolved conflicts and which areas you actually reviewed. Leave product code unchanged.

## Try it without using your own project

Copy only the two files in [demo/](demo/) into an empty folder. This keeps the expected answer outside the agent's working directory. Run `python3 orders.py` there and give the agent the prompt. Tell it the goal is to maintain order reporting, the wiki stays local, and the demo files should remain unchanged.

Ask “Why is order 102 missing from the spreadsheet?” In a fresh session, ask “Could we fix this by making just the CSV read live orders? What else would that affect?” Compare the answer with the [walkthrough](EXAMPLE.md).

## What I’d like to learn

If you try it, please [share a small, anonymized example](https://github.com/samrusani/llm-project-wiki/issues/new?template=agent-feedback.md). Which question did you ask, what did the agent retrieve, and which connection did it miss? Include the agent, model, rough wiki size and whether it was a fresh session. Leave private project data out.

This is a proposed workflow. The demo illustrates one concrete trade-off. It does not measure long-term recall or token savings across models.

## License

The prompt, documentation and demo are available under the [MIT License](LICENSE).
