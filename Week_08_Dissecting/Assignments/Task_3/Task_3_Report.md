# Task 3 — Research Report: AGENTS.md Support in VS Code

## Summary

I use GitHub Copilot in VS Code. It supports `AGENTS.md` as a project-instructions file: the file gives an existing coding agent repository-specific guidance, such as conventions, architecture context, and test commands. It is not a custom agent definition, and it does not require a special slash command.

## Creating the file

There are two straightforward ways to create or update project instructions:

1. **VS Code interface:** Open the Command Palette, run **Chat: Open Customizations**, select the **Instructions** tab, then use the `+` control beside **Workspace** to choose a project instructions file such as `AGENTS.md`.
2. **Directly or through a prompt:** Create or edit `AGENTS.md` in the repository root as a Markdown file, or ask Copilot in an ordinary chat prompt to draft or update it. For example: “Create or update the root `AGENTS.md` with concise, verified project conventions and test commands.” A slash command is not required. If the file already exists, update it rather than creating a competing copy.

Project-level `AGENTS.md` files need no YAML frontmatter. Their content should be concise and actionable, and should cover guidance that is broadly useful for work in the repository.

## How support works

For Copilot in VS Code, the selected **agent harness** determines which instruction files are discovered; choosing a particular language model does not itself switch the harness. In the Copilot harness, the documented project-wide options include `AGENTS.md` and `.github/copilot-instructions.md`. Copilot also supports nested `AGENTS.md` files for more localized guidance. Other harnesses can have different supported paths and discovery rules, so an `AGENTS.md` file is not guaranteed to be read identically by every coding assistant.

Instructions guide the agent but do not guarantee that it will follow every rule. They are also separate from custom agent definitions, which specify a specialized role or workflow.

## Iterating and checking the result

Start with a small number of rules that address a real, recurring issue. After saving the file, start a new chat and give the agent a small task without repeating the rule in the prompt. Check whether the file was included in the response references (when available), whether the change follows the guidance, and whether the agent runs the relevant tests. If the result is wrong, revise the instructions and test again. The file should complement, not replace, tests and code review.

## AGENTS.md in this repository

AGENTS.md file is located in the root of the repository. This way it is applied to every directory.