# Copilot instructions for seestar-stuff

This repository contains a small Python GUI utility that organizes FIT and JPEG files into per-folder "Lights" and "Jpegs" folders.

---

Build / test / lint

- No build system, test suite, or linter is included.
- Run the tool: python seestar_prep_tool/seestar_folder_prep_tool.py
- Requirements: Python 3 and the standard-library tkinter GUI package.

---

High-level architecture

- Single-module GUI tool located at seestar_prep_tool/seestar_folder_prep_tool.py.
- Main components:
  - main(): user-facing Tk dialogs to select a folder and show summaries.
  - find_subfolders(base_path): returns directories whose names end with "_sub" (walks tree).
  - organize_files(base_path): creates "Lights" and "Jpegs", moves .fit/.fits to Lights, moves .jpg/.jpeg to Jpegs, deletes thumbnail files matching *_thn.jpg / *_thn.jpeg.
  - open_folder(path): opens the given folder in the platform file explorer (win/mac/linux).
- Typical run: user selects a folder → if any _sub folders exist they are processed; otherwise the selected folder is processed → summary dialogs and optional folder-opening prompts.

---

Key conventions and repo-specific patterns

- Folder selection rule: directories whose names end with "_sub" are considered targets. If any are present, only those are processed; otherwise the base folder is processed.
- Target folders are named exactly: "Lights" and "Jpegs" (case-sensitive on case-sensitive filesystems).
- File handling rules:
  - .fit and .fits files → moved to Lights
  - .jpg and .jpeg files → moved to Jpegs
  - Files that end with "_thn.jpg" or "_thn.jpeg" → deleted
  - Files are MOVED, not copied.
- Cross-platform behavior for opening folders is implemented. The GUI requires an interactive environment (not headless).
- No CI or test runner detected in repository; there are no single-test or suite commands to document.

---

Other assistant/AI config discovered

- No AI assistant config files found (CLAUDE.md, .cursorrules, AGENTS.md, .windsurfrules, CONVENTIONS.md, etc.).

---

Where to look next

- seestar_prep_tool/seestar_folder_prep_tool.py for the core logic and any future changes to behavior.
- Add tests, CI, or a CLI mode if automation / headless operation is desired.

---

If any details should be expanded (examples of inputs, additional command-line wrappers, or CI/test integration), say which and they will be added.

---

MCP servers / CI added

- A GitHub Actions workflow has been added at .github/workflows/python-runner.yml.
  - Purpose: lightweight "Python runner" that verifies syntax and executes a non-GUI smoke test.
  - It runs on push and pull_request and executes .github/scripts/smoke_test.py which imports the core functions and exercises organize_files() in a temporary directory.
  - This provides a simple MCP-style runner for Python validation and prevents regressions to the core file-processing logic.


