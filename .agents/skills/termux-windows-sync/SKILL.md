---
name: termux-windows-sync
description: Manages session continuity and simplifies Termux operations for the MBBS vault project. Use this skill when the user mentions syncing to Windows/Android, resuming sessions, or performing batch cleanup tasks in Termux.
---

# Termux & Windows Sync Skill

This skill ensures that work performed on Android (Termux) and Windows is synchronized and that session progress is tracked accurately.

## 1. Session Initialization (RESUME)
Before starting any major task, check for previous session info:
- Read `/storage/emulated/0/Anomaly-Website/MBBS/Session_End_Info.txt`.
- Identify the last active session ID and the progress state.
- **Example:** If `Session_End_Info.txt` says "gemini --resume 'XYZ'", acknowledge that you are picking up from session XYZ.

## 2. Dynamic Ghostlink Processing
When cleaning up ghostlinks (links without notes):
- **Source:** Check files in `/storage/emulated/0/Anomaly-Website/MBBS/Ghostlinks/`.
- **Mapping:** Cross-reference against `/storage/emulated/0/Anomaly-Website/MBBS/directory_map.md`.
- **Logic:**
  - If ghostlink matches a note name (case-insensitive), create an alias: `[[Note Name|Ghostlink]]`.
  - If ghostlink is a "fickle word" (non-medical, common), unlink it: `Ghostlink`.
  - If in a Markdown table, escape the pipe: `[[Note Name\|Ghostlink]]`.
- **Android Tooling:** Generate a Python script to perform this matching and replacement efficiently.

## 3. Termux / Android Operations
When running in Termux (Linux environment):
- **Batch Editing:** ALWAYS use Python for complex regex replacements across multiple files.
- **Workflow:**
  1. Create a surgical Python script (e.g., `batch_update.py`).
  2. Execute it via `run_shell_command` with `python3 batch_update.py`.
  3. Validate a few files to ensure correctness.
  4. Delete the temporary script: `rm batch_update.py`.
- **Exclusions:** Strictly respect the exclusion list: `Essentials/`, `Tables/`, `Templates(templater)/`, and hidden dotfiles.

## 4. Session Handoff (END)
When the session is ending or before switching devices:
- Update `/storage/emulated/0/Anomaly-Website/MBBS/Session_End_Info.txt`.
- Content MUST follow this format:
  ```
  # This file consists of session names of gemini cli on termux and windows
  New session of gemini(<os>): gemini --resume '<CURRENT_SESSION_ID>'
  Last Progress: [Specific summary of work done]
  ```
- Also update `changes_i_made.txt` with a summary for the human user.

## 5. Path Mapping
- **Termux Root:** `/storage/emulated/0/Anomaly-Website/MBBS/`
- **Windows Root:** `D:\Anomaly-Website\MBBS\`
- Use relative paths within the vault whenever possible.

