# Workspace Rule: Multi-Novel Translation Hub

Whenever translating, editing, or updating glossaries for a novel in this repository (`c:\Users\Nick\Desktop\Novels\<Novel Folder>`):

1. **ZERO TERMINAL COMMANDS (`run_command` IS STRICTLY FORBIDDEN)**:
   - **NEVER call `run_command`** (do NOT run `pwsh`, `Measure-Object`, `Select-String`, `Get-Content`, `python`, or any shell command) during translation, glossary updates, or editorial review.
   - Calling `run_command` triggers interactive permission prompts that halt unattended/overnight runs.
   - Use **ONLY** native file tools (`view_file`, `write_to_file`, `replace_file_content`). `view_file` already displays `Total Lines` and `Total Bytes` in its output header.
2. **Strict Workspace Boundary**:
   - **NEVER** read, write, or reference any file outside `c:\Users\Nick\Desktop\Novels`.
   - Each novel lives in its own subfolder `c:\Users\Nick\Desktop\Novels\<Novel Folder>\` with its own `raw_chapters/`, `translated_chapters/`, `GLOSSARY.md`, `TRANSLATOR_PROMPT.md`, and optional `novel.json`. Always resolve chapter and glossary files inside the active novel's subfolder.
3. **Activate `novel-translator` Skill**:
   - For any request to translate chapters, polish translations, or manage terminology, follow `.agents/skills/novel-translator/SKILL.md` and the active novel's `TRANSLATOR_PROMPT.md` (if present in that novel's folder).
4. **Subagent Model Tier Requirement (Explicit User Preference)**:
   - When the main Reviewer/Editor agent (running on **Gemini Neon (High)** or **Orchestrator (Neon)**) invokes subagents via `invoke_subagent` to translate chapters, **ALWAYS** set `Model: "Gemini Helium (Medium)"` or `Model: "Gemini Helium (Low)"` (low/medium only for translation drafting — never High for drafting). Reserve **`Gemini Neon (High)`** strictly for Stage 2 Chief Editor checking.
5. **Always Consult & Sync `GLOSSARY.md`**:
   - Read `GLOSSARY.md` before translating.
   - If `English Name (optional)` or `Location English Name (optional)` is filled in by the user, use that English name instead of the default name.
   - Automatically append newly discovered characters, locations, sects, manuals, and recurring terms to `GLOSSARY.md` after translating a chapter.
6. **Strictly Enforce Custom Dialogue & Monologue Formatting**:
   - **Direct 1st-person inner monologue**: `[MONOLOGUE HERE]`
   - **Attributed dialogue (new line per speaker)**: `—"Speech here,"-Speaker said, action.`
   - **Unattributed dialogue (hover tooltip for speaker)**: `[—"Speech here."](# "Speaker: Character Name")`
   - **Culturally adapted idioms/slang (hover tooltip for CN original)**: `[adapted English phrase](# "Literal CN: ... — meaning")`
   - **In-story exam questions & notices**: Markdown blockquotes (`>`)
   - **Book & manual titles**: `*Italics*`
