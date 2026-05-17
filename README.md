# TranslaPy

**TranslaPy** is a desktop GUI application for managing multilingual translation files used in python/pyqt projects. It lets you visually edit, organise, and synchronise translations stored as Python dictionaries, with built-in Google Translate support for filling in missing entries.

---

## Table of Contents

- [Screenshots](#screenshots)
- [Features](#features)
- [Supported Languages](#supported-languages)
- [File Format](#file-format)
- [Installation](#installation)
- [Usage](#usage)
- [Keyboard Shortcuts](#keyboard-shortcuts)
- [Configuration & Settings](#configuration--settings)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

---

## Screenshots

### Main Window

![Main Window](assets/screenshot_main.png)

### Add Missing Key Dialog

![Add Missing Key](assets/screenshot_add_missing_key.png)

---

## Features

### Editing
- **Multi-tab interface** — each language lives in its own tab with a two-column tree (Key / Text)
- **Sections** — group keys under named sections (shown as collapsible tree headers); add, rename, or delete sections freely
- **Inline editing** — double-click any key or value to edit it in place
- **Drag & drop** — reorder entries and sections by dragging them within the tree
- **Add / Delete entries** — `[+]` and `[-]` buttons, or via the Edit menu
- **Undo / Redo** — 50-level history (`Ctrl+Z` / `Ctrl+Y`)

### Navigation & Search
- **Find & Replace** dialog (`Ctrl+F` / `Ctrl+H`) with case-sensitive, whole-word, and scope (keys / values / both) options
- **Find Next / Previous** via `F3` / `Shift+F3`, even with the dialog closed
- **Ctrl+Arrow** shortcuts to move entries up, down, or between adjacent sections

### Language Management
- **Language Manager** dialog — add or remove languages via checkboxes; double-click to edit language name or code
- **Sync Languages** — detects keys present in the reference language but missing in others, then offers:
  - *Review One by One* — editable dialog per missing key, pre-filled with Google's suggestion
  - *Accept All* — auto-fills all missing keys with Google Translate in one shot
- **Refresh Order** — reorders all language tabs to match the key/section order of the first (reference) tab
- **Remove Duplicates** — finds and removes duplicate keys within a language, keeping the first occurrence

### File Handling
- Opens and saves Python translation files (`*.py`) in a format that is directly importable
- Preserves the original file format exactly on save (concatenated strings, comments, etc.)
- Recent files list (last 10 files, persisted across sessions)

### UI
- **Multilingual interface** — the application UI itself can be switched between any language present in `translation.py` (Options → Languages); currently ships with English and Arabic
- **RTL support** — full right-to-left layout for Arabic, Hebrew, Persian, Urdu, and Sindhi
- **Title bar** always shows the current filename and its full path
- Settings and recent files are stored in an INI file under `%APPDATA%\TranslationManager\` (Windows) or `~/.TranslationManager/`

---

## Supported Languages

TranslaPy can manage translations for **any language** whose BCP-47 code Google Translate recognises. The default registry includes:

| Language | Code | | Language | Code |
|---|---|---|---|---|
| English | `en` | | Turkish | `tr` |
| Arabic | `ar` | | Dutch | `nl` |
| French | `fr` | | Polish | `pl` |
| German | `de` | | Persian | `fa` |
| Spanish | `es` | | Hindi | `hi` |
| Italian | `it` | | Hebrew | `he` |
| Portuguese | `pt` | | Urdu | `ur` |
| Russian | `ru` | | Sindhi | `sd` |
| Chinese (Simplified) | `zh-cn` | | Japanese | `ja` |
| Korean | `ko` | | | |

Custom languages can be added at any time through the Language Manager.

---

## File Format

TranslaPy reads and writes plain Python files that define a `translations` dictionary:

```python
translations = {
    "en": {
        # General
        "app_title": "My Application",
        "save_button": "Save",
        "cancel_button": "Cancel",
    },
    "fr": {
        # General
        "app_title": "Mon Application",
        "save_button": "Enregistrer",
        "cancel_button": "Annuler",
    },
}
```

- Keys are plain strings.
- Values can be simple strings or concatenated expressions (e.g. `"TeX " + "نص"`) — both are preserved verbatim on save.
- Comment lines (`# Section Name`) are parsed as section headers and round-tripped back into the saved file.

In your project, import the file like any other Python module:

```python
from translation import translations

lang = "fr"
def tr(key): return translations.get(lang, {}).get(key, key)
```

---

## Installation

### Prerequisites

- Python **3.8** or newer
- pip

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/TranslaPy.git
cd TranslaPy

# 2. (Recommended) Create a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run
python TranslaPy.py
```

> **Windows users:** if you intend to distribute the app as a standalone executable, see the [PyInstaller](https://pyinstaller.org) documentation or use:
> ```bash
> pip install pyinstaller
> pyinstaller --onefile --windowed --icon=TranslaPy.ico TranslaPy.py
> ```

---

## Usage

### Opening a file
Go to **File → Open** (`Ctrl+O`) and select an existing `translation.py` file, or use **File → New** (`Ctrl+N`) to start from scratch.

### Adding a new language
1. Open **Options → Settings** (or click the ⚙ toolbar button).
2. Tick the checkbox next to the language you want to add (or click **Add Language** to define a custom one).
3. Click **OK** — a new tab appears with empty entries mirroring the reference language's structure.

### Filling missing translations
1. Open **Options → Sync Languages** (or click the ↔ toolbar button).
2. TranslaPy counts every key present in the first language but absent in at least one other.
3. Choose **Review One by One** to approve or edit each suggestion, or **Accept All** to auto-fill everything with Google Translate.

### Saving
**File → Save** (`Ctrl+S`) writes the file back in place, preserving its original formatting.

---

## Keyboard Shortcuts

| Shortcut | Action |
|---|---|
| `Ctrl+N` | New file |
| `Ctrl+O` | Open file |
| `Ctrl+S` | Save file |
| `Ctrl+W` | Close file |
| `Ctrl+Z` | Undo |
| `Ctrl+Y` | Redo |
| `Ctrl+F` | Find |
| `Ctrl+H` | Find & Replace |
| `F3` | Find Next |
| `Shift+F3` | Find Previous |
| `Ctrl+Up` | Move entry / section up |
| `Ctrl+Down` | Move entry / section down |
| `Ctrl+Left` | Move entry to previous section |
| `Ctrl+Right` | Move entry to next section |

---

## Configuration & Settings

Settings are persisted automatically in an INI file:

| Platform | Path |
|---|---|
| Windows | `%APPDATA%\TranslaPy\TranslaPy.ini` |
| macOS / Linux | `~/.TranslaPy/TranslaPy.ini` |

The INI file stores:
- **Recent files** list (up to 10 entries)
- **Custom language registry** (any languages you added or renamed)
- **UI language** preference

### Adding a UI language

To translate the application interface itself into a new language:

1. Open `translation.py`.
2. Copy the `"en"` block and paste it as a new entry (e.g. `"fr": { ... }`).
3. Translate every value.
4. Restart TranslaPy — the new language appears automatically under **Options → Languages**.

---

## Project Structure

```
TranslaPy/
├── TranslaPy.py          # Main application (entry point)
├── translation.py        # UI translation strings (all supported languages)
├── TranslaPy.svg         # Application icon
├── license.txt  
├── requirements.txt
└── README.md
```

---

## Contributing

Contributions are welcome! To contribute:

1. **Fork** the repository and create a feature branch:
   ```bash
   git checkout -b feature/my-feature
   ```
2. Make your changes and ensure the app runs without errors.
3. Open a **Pull Request** with a clear description of what was changed and why.

### Ideas for contributions
- Additional UI language translations in `translation.py`
- Support for JSON / YAML / XLIFF translation file formats
- Export to `.po` / `.pot` (gettext) format
- Dark mode / theme switcher
- Batch import of keys from source code

---

## License

This project is licensed under the **GPLv3 License** — see the [LICENSE](LICENSE) file for details.

---

*Built with [PyQt5](https://riverbankcomputing.com/software/pyqt/) and [googletrans](https://pypi.org/project/googletrans/).*
