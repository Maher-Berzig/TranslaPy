# TranslaPy.py
import sys
import os
os.environ["QT_LOGGING_RULES"] = "qt.qpa.fonts=false"
os.environ["QT_LOGGING_RULES"] = "*.warning=false"

import re
import copy
import time
import configparser
from dataclasses import dataclass, field
from collections import OrderedDict, deque


from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QFileDialog,
    QTabWidget, QTreeWidget, QTreeWidgetItem,
    QVBoxLayout, QHBoxLayout, QPushButton,
    QMessageBox, QAction, QDialog, QDialogButtonBox,
    QScrollArea, QCheckBox, QToolBar, QActionGroup, QMenu
)
from PyQt5.QtWidgets import QLineEdit, QInputDialog, QToolButton
from PyQt5.QtGui import QColor, QFont, QIcon, QPixmap
from PyQt5.QtCore import Qt, qInstallMessageHandler, QtMsgType 
from googletrans import Translator



def qt_message_handler(mode, context, message):
    if "OpenType support missing" in message:
        return

    if mode == QtMsgType.QtWarningMsg:
        print(f"[Qt Warning] {message}", file=sys.stderr)
    elif mode == QtMsgType.QtCriticalMsg:
        print(f"[Qt Critical] {message}", file=sys.stderr)
    elif mode == QtMsgType.QtFatalMsg:
        print(f"[Qt Fatal] {message}", file=sys.stderr)
    elif mode == QtMsgType.QtInfoMsg:
        print(f"[Qt Info] {message}")
    else:
        print(message)

qInstallMessageHandler(qt_message_handler)



try:
    from translation import translations
except SyntaxError as e:
    print(f"[WARNING] translation.py has a syntax error: {e}")
    print("[WARNING] Starting with English-only fallback.")
    translations = {
        "en": {
            # Minimal fallback so the app can start
            "default_title": "TransPy",
            "new_file_title": "Translation Manager - New File",
            # ── File menu ──────────────────────────────────────────────────
            "file": "File",
            "new": "New",
            "open": "Open",
            "close": "Close",
            "save": "Save",
            "exit": "Exit",
            # ── Edit menu ──────────────────────────────────────────────────
            "edit": "Edit",
            "undo": "↶  Undo",
            "redo": "↷  Redo",
            "find": "Find",
            "replace": "Replace",
            "find_next": "Find Next",
            "find_previous": "Find Previous",
            "find_and_replace_title": "Find and Replace",
            "find_replace_btn": "Find / Replace",
            "move_up": "Move Up",
            "move_down": "Move Down",
            "move_to_prev_section": "Move to Previous Section",
            "move_to_next_section": "Move to Next Section",
            # ── Options menu ───────────────────────────────────────────────
            "options": "Options",
            "settings": "Settings",
            "sync_languages": "Sync Languages",
            "refresh": "Refresh",
            "languages": "Languages",
            # ── Help menu ──────────────────────────────────────────────────
            "help": "Help",
            "about": "About",
            # ── Recent files ───────────────────────────────────────────────
            "recent_files": "Recent Files",
            "empty": "(empty)",
            "clear_recent_files": "Clear Recent Files",
            "clear_recent_prompt": "Clear all recent files?",
            # ── Generic ────────────────────────────────────────────────────
            "error": "Error",
            "no_translations_found": "No translations found in file.",
            "no_data": "No Data",
            "no_translations_to_save": "No translations to save.",
            "saved": "Saved",
            "file_saved_successfully": "File saved successfully.",
            "no_file": "No File",
            "open_or_create_first": "Please open or create a file first.",
            "add_missing_key": "Add missing key in '{code}'?",
            # ── File operations ────────────────────────────────────────────
            "close_current_file": "Close Current File",
            "close_current_file_prompt": "Close current file and start new?",
            "close_file": "Close File",
            "close_file_prompt": "Close the current file?",
            "file_not_found": "File Not Found",
            "file_not_found_msg": "File not found: {path}",
            # ── Tree columns ───────────────────────────────────────────────
            "key": "Key",
            "text": "Text",
            "language": "Language",
            "code": "Code",
            "active": "Active",
            # ── Language management ────────────────────────────────────────
            "add_language": "Add Language",
            "delete_language": "Delete Language",
            "new_language": "New Language",
            "language_settings": "Language Settings",
            "delete": "Delete",
            "delete_language_title": "Delete Language",
            "cannot_delete_last": "Cannot delete the last remaining language.",
            "delete_language_prompt": "Delete language '{language}' ({code})?",
            # ── Section management ─────────────────────────────────────────
            "add_section": "Add Section",
            "edit_section": "Edit Section",
            "delete_section": "Delete Section",
            "section_title": "Section name",
            "before": "Before",
            "after": "After",
            "cancel": "Cancel",
            "cannot_delete_last_section": "Cannot delete the last remaining section.",
            "delete_section_prompt": "Delete section '{section}' and merge its entries?",
            # ── Entry management ───────────────────────────────────────────
            "remove_duplicates": "Remove Duplicates",
            "expand_all": "Expand All",
            "collapse_all": "Collapse All",
            "no_selection": "No Selection",
            "select_section_to_add": "Select a section to add an entry.",
            "invalid_selection": "Invalid Selection",
            "select_entry_to_delete": "Select an entry to delete.",
            "confirm_delete": "Confirm Delete",
            "delete_key_prompt": "Delete key '{key}'?",
            "confirm_delete_language": "Confirm Delete",
            # ── Toolbar ────────────────────────────────────────────────────
            "main_toolbar": "Main Toolbar",
            # ── Sync ───────────────────────────────────────────────────────
            "no_missing_translations": "All languages are in sync.",
            "sync_missing_title": "Sync Missing",
            "sync_missing_text": "Found {count} missing translation(s).",
            "one_by_one": "One by One",
            "accept_all": "Accept All",
            "refuse_all": "Refuse All",
            "missing_translation": "Missing Translation",
            "add_missing_key": "Add missing key in '{code}'?",
            "key_label": "Key",
            "original_label": "Original",
            "translated_label": "Translated",
            "sync_complete": "Sync Complete",
            "sync_complete_msg": "Added {added} translation(s).",
            # ── Refresh ────────────────────────────────────────────────────
            "refresh_complete": "Refresh complete.",
            "refresh_complete_msg": "Language order refreshed successfully.",
            # ── Duplicates ─────────────────────────────────────────────────
            "no_duplicates_found": "No duplicates found.",
            "duplicates_found": "Found {count} duplicate(s).",
            "duplicates_confirm": "Remove them?",
            "duplicates_removed": "Removed {count} duplicate(s).",
            # ── Misc ───────────────────────────────────────────────────────
            "need_two_languages": "Need at least 2 languages.",
            # ── About ──────────────────────────────────────────────────────
            "app_name": "Translation Manager",
            "version_label": "Version",
            "version_value": "1.0.0",
            "author_label": "Author",
            "author_value": "Your Name",
            "email_label": "Email",
            "email_value": "your.email@provider.com",
            "license_label": "License",
            "license_value": "GPLv3 License",
            "about_description": "A translation management tool for LaTeX projects.",
            "website_label": "Website",
            "website_url": "https://github.com/yourusername/yourrepo",
            "copyright_notice": "Copyright © 2026 Your Name. All rights reserved.",
        }
    }

# ============================================================
# APPLICATION LANGUAGE SETTING
# Change this value to switch the entire UI language.
# Available values are the keys in `translations` dict,
# e.g. "en", "ar". Adding a new language block in
# translation.py automatically makes it available here.
# ============================================================
lang = "en"

# ============================================================
# Helper: get translated string by key
# ============================================================
# def tr(translation_key, **kwargs):
    # """Return the translated string for the current lang.
    # Falls back to English, then to the raw key."""
    # text = translations.get(lang, {}).get(translation_key)
    # if text is None:
        # text = translations.get("en", {}).get(translation_key, translation_key)
    # if kwargs:
        # text = text.format(**kwargs)
    # return text

def tr(translation_key, **kwargs):
    """Return the translated string for the current lang.
    Falls back to English, then to the raw key.
    If formatting fails (KeyError), fall back to the English string or raw key."""
    # 1. Get the translation for the current language
    text = translations.get(lang, {}).get(translation_key)
    if text is None:
        text = translations.get("en", {}).get(translation_key, translation_key)

    # 2. If there are keyword arguments, try to format the string.
    #    If that fails because of missing placeholders, fall back to the English version.
    if kwargs:
        try:
            text = text.format(**kwargs)
        except KeyError:
            # Fallback: try formatting with the English string
            eng_text = translations.get("en", {}).get(translation_key, translation_key)
            try:
                text = eng_text.format(**kwargs)
            except KeyError:
                # If even English fails, return the unformatted string (preserve placeholders)
                pass
    return text


#from translation import translations
RTL_LANGUAGES = {"ar", "he", "fa", "ur", "ckb", "sd"}


# Build a map of language code -> display name for the chooser
_LANG_DISPLAY_NAMES = {
    "en": "English",
    "ar": "العربية",
    "fa": "فارسی",
    "ur": "اردو",        
    "sd": "سنڌي",    
    "fr": "Français",
    "tr": "Türkçe",
    "de": "Deutsch",
    "it": "Italiano",
    "es": "Español",
    "pt": "Português",
    "ru": "Русский",
    "nl": "Nederlands",
    "zh-cn": "中文(简体)",
    "he": "עברית",
    "ja": "日本語",    
    "ko": "한국어",
    "pl": "Polski",
    "hi": "हिन्दी",    
}

def get_available_ui_languages():
    """Return OrderedDict of code -> display name for every
    language present in the translations dict."""
    available = OrderedDict()
    for code in translations:
        available[code] = _LANG_DISPLAY_NAMES.get(code, code)
    return available

# =========================
# Default Language Registry
# =========================
DEFAULT_LANGUAGE_REGISTRY = OrderedDict({
    "English": "en",
    "Arabic": "ar",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Chinese (Simplified)": "zh-cn",
    "Japanese": "ja",
    "Korean": "ko",
    "Turkish": "tr",
    "Dutch": "nl",
    "Polish": "pl",
    "Persian": "fa",
    "Hindi": "hi",
    "Hebrew": "he",
    "Urdu": "ur",        
    "Sindhi": "sd",
})

# =========================
# Paths & INI
# =========================
APPDATA_PATH = os.path.join(os.getenv("APPDATA") or os.path.expanduser("~"), "TranslaPy")
os.makedirs(APPDATA_PATH, exist_ok=True)
INI_FILE = os.path.join(APPDATA_PATH, "translaPy.ini")

# =========================
# Data model
# =========================
@dataclass
class TranslationEntry:
    key: str
    value: str
    original_format: str = None  # Store original format like '"TeX "+"أغلق"'

@dataclass
class TranslationSection:
    name: str
    entries: OrderedDict = field(default_factory=OrderedDict)

@dataclass
class LanguageBlock:
    code: str
    sections: OrderedDict = field(default_factory=OrderedDict)

# =========================
# Parsing
# =========================
SECTION_RE = re.compile(r"#\s*(.+)")
ENTRY_RE = re.compile(r'"([^"]+)"\s*:\s*(.+?)(?:,\s*$|$)', re.MULTILINE)

def parse_translations(filepath):
    languages = OrderedDict()
    current_lang = None
    current_section = None
    with open(filepath, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip()
            lang_match = re.match(r'\s*"([\w-]+)"\s*:\s*{', line)
            if lang_match:
                code = lang_match.group(1)
                current_lang = LanguageBlock(code)
                languages[code] = current_lang
                current_section = None
                continue
            sec_match = SECTION_RE.search(line)
            if sec_match and current_lang:
                sec_name = sec_match.group(1)
                current_section = TranslationSection(sec_name)
                current_lang.sections[sec_name] = current_section
                continue
            ent_match = ENTRY_RE.search(line)
            if ent_match and current_lang:
                k, v = ent_match.groups()
                if current_section is None:
                    current_section = TranslationSection("Default")
                    current_lang.sections["Default"] = current_section
                current_section.entries[k] = TranslationEntry(k, v)
    return languages

def parse_concatenated_string_preserve(value_expr):
    """
    Parse concatenated strings while preserving the original structure.
    This stores the original expression so it can be written back unchanged.
    """
    # Find all quoted strings
    parts = re.findall(r'"([^"]*)"', value_expr)
    
    # Concatenate for display
    result = ''.join(parts)
    
    # Store original expression format
    return result
    
def clean_excessive_backslashes(text):
    """
    Clean up excessive backslashes that accumulate during save/load cycles.
    """
    # Replace multiple backslashes with single backslash
    # First, handle the common case: \\\\u -> \u (unicode escapes)
    text = re.sub(r'\\\\+([a-zA-Z0-9])', r'\\\1', text)
    
    # Handle multiple backslashes that aren't followed by special chars
    while '\\\\\\\\' in text:
        text = text.replace('\\\\\\\\', '\\\\')
    
    return text
    
def parse_translations_preserve_format(filepath):
    """
    Parse while keeping the ORIGINAL text exactly as written.
    - Display the raw value expression in the Text column
    - Store it for saving back unchanged
    """
    languages = OrderedDict()
    current_lang = None
    current_section = None
    
    with open(filepath, encoding="utf-8") as f:
        lines = f.readlines()
    
    for line in lines:
        line_stripped = line.strip()
        
        # Match language block
        lang_match = re.match(r'"([\w-]+)"\s*:\s*{', line_stripped)
        if lang_match:
            code = lang_match.group(1)
            current_lang = LanguageBlock(code)
            languages[code] = current_lang
            current_section = None
            continue
        
        # Match section
        sec_match = SECTION_RE.search(line)
        if sec_match and current_lang:
            sec_name = sec_match.group(1).strip()
            current_section = TranslationSection(sec_name)
            current_lang.sections[sec_name] = current_section
            continue
        
        # Match entry: "key": "value" or "key": "val1"+"val2"
        entry_match = re.match(r'"([^"]+)"\s*:\s*(.+?)(?:,\s*)?$', line_stripped)
        if entry_match and current_lang:
            key = entry_match.group(1)
            value_expr = entry_match.group(2).strip().rstrip(',')
            
            if current_section is None:
                current_section = TranslationSection("Default")
                current_lang.sections["Default"] = current_section
            
            entry = TranslationEntry(key, value_expr)
            entry.original_format = value_expr
            
            current_section.entries[key] = entry
    
    return languages


def serialize_preserve_format(self):
    """Serialize preserving original + concatenation format."""
    lines = ["translations = {"]
    
    for lang in self.languages.values():
        lines.append(f'    "{lang.code}": {{')
        
        for sec in lang.sections.values():
            if sec.name != "Default":
                lines.append(f"        # {sec.name}")
            
            for e in sec.entries.values():
                if hasattr(e, 'original_format') and e.original_format:
                    value_expr = e.original_format
                else:
                    value_expr = serialize_value_with_concatenation(e.value)
                
                lines.append(f'        "{e.key}": {value_expr},')
            
            if sec.entries:
                lines.append("")
        
        lines.append("    },")
    
    lines.append("}")
    return "\n".join(lines)




# =========================
# Find/Replace Dialog
# =========================
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QCheckBox, QRadioButton, 
                             QButtonGroup, QGroupBox)
from PyQt5.QtCore import Qt

class FindReplaceDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(tr("find_and_replace_title"))
        self.resize(500, 250)
        self.main_window = parent
        
        # Current search state
        self.last_search_text = ""
        self.last_match_items = []
        self.current_match_index = -1
        
        layout = QVBoxLayout(self)
        
        # Find field
        find_layout = QHBoxLayout()
        find_layout.addWidget(QLabel(tr("find") + ":"))
        self.find_edit = QLineEdit()
        self.find_edit.textChanged.connect(self.on_find_text_changed)
        find_layout.addWidget(self.find_edit)
        layout.addLayout(find_layout)
        
        # Replace field
        replace_layout = QHBoxLayout()
        replace_layout.addWidget(QLabel(tr("replace") + ":"))
        self.replace_edit = QLineEdit()
        replace_layout.addWidget(self.replace_edit)
        layout.addLayout(replace_layout)
        
        # Options
        options_group = QGroupBox("Options")
        options_layout = QVBoxLayout()
        
        # Case sensitive
        self.case_sensitive_cb = QCheckBox("Case sensitive")
        options_layout.addWidget(self.case_sensitive_cb)
        
        # Whole words
        self.whole_words_cb = QCheckBox("Whole words only")
        options_layout.addWidget(self.whole_words_cb)
        
        # Search in
        search_in_layout = QHBoxLayout()
        search_in_layout.addWidget(QLabel("Search in:"))
        self.search_keys_rb = QRadioButton("Keys")
        self.search_values_rb = QRadioButton("Values")
        self.search_both_rb = QRadioButton("Both")
        self.search_both_rb.setChecked(True)
        
        self.search_group = QButtonGroup()
        self.search_group.addButton(self.search_keys_rb)
        self.search_group.addButton(self.search_values_rb)
        self.search_group.addButton(self.search_both_rb)
        
        search_in_layout.addWidget(self.search_keys_rb)
        search_in_layout.addWidget(self.search_values_rb)
        search_in_layout.addWidget(self.search_both_rb)
        search_in_layout.addStretch()
        options_layout.addLayout(search_in_layout)
        
        options_group.setLayout(options_layout)
        layout.addWidget(options_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.find_next_btn = QPushButton(tr("find_next") + " (F3)")
        self.find_prev_btn = QPushButton(tr("find_previous") + " (Shift+F3)")
        self.replace_btn = QPushButton(tr("replace"))
        self.replace_all_btn = QPushButton(tr("replace") + " All")
        self.close_btn = QPushButton(tr("cancel"))
        
        self.find_next_btn.clicked.connect(self.find_next)
        self.find_prev_btn.clicked.connect(self.find_previous)
        self.replace_btn.clicked.connect(self.replace_current)
        self.replace_all_btn.clicked.connect(self.replace_all)
        self.close_btn.clicked.connect(self.close)
        
        button_layout.addWidget(self.find_next_btn)
        button_layout.addWidget(self.find_prev_btn)
        button_layout.addWidget(self.replace_btn)
        button_layout.addWidget(self.replace_all_btn)
        button_layout.addStretch()
        button_layout.addWidget(self.close_btn)
        
        layout.addLayout(button_layout)
        
        # Status label
        self.status_label = QLabel("")
        layout.addWidget(self.status_label)
    
    def on_find_text_changed(self):
        """Reset search when find text changes."""
        self.current_match_index = -1
        self.last_match_items = []
        self.status_label.setText("")
    
    def get_current_tab(self):
        """Get the currently active language tab."""
        if not self.main_window:
            return None
        current_widget = self.main_window.tabs.currentWidget()
        if isinstance(current_widget, LanguageTab):
            return current_widget
        return None
    
    def search_in_tree(self, forward=True):
        """Search through the tree widget in the current tab."""
        tab = self.get_current_tab()
        if not tab:
            self.status_label.setText("No active tab")
            return False
        
        search_text = self.find_edit.text()
        if not search_text:
            self.status_label.setText("Enter text to find")
            return False
        
        # Get search options
        case_sensitive = self.case_sensitive_cb.isChecked()
        whole_words = self.whole_words_cb.isChecked()
        search_keys = self.search_keys_rb.isChecked() or self.search_both_rb.isChecked()
        search_values = self.search_values_rb.isChecked() or self.search_both_rb.isChecked()
        
        # If search text changed, rebuild match list
        if search_text != self.last_search_text:
            self.last_search_text = search_text
            self.last_match_items = []
            self.current_match_index = -1
            
            # Build list of all matching items
            tree = tab.tree
            for i in range(tree.topLevelItemCount()):
                section = tree.topLevelItem(i)
                for j in range(section.childCount()):
                    item = section.child(j)
                    key = item.text(0)
                    value = item.text(1)
                    
                    if self._matches(key if search_keys else "", 
                                   value if search_values else "", 
                                   search_text, case_sensitive, whole_words):
                        self.last_match_items.append((section, item))
        
        if not self.last_match_items:
            self.status_label.setText(f"'{search_text}' not found")
            return False
        
        # Move to next/previous match
        if forward:
            self.current_match_index = (self.current_match_index + 1) % len(self.last_match_items)
        else:
            self.current_match_index = (self.current_match_index - 1) % len(self.last_match_items)
        
        # Select and scroll to the match
        section, item = self.last_match_items[self.current_match_index]
        tree = tab.tree
        tree.setCurrentItem(item)
        tree.scrollToItem(item)
        section.setExpanded(True)
        
        self.status_label.setText(f"Match {self.current_match_index + 1} of {len(self.last_match_items)}")
        return True
    
    def _matches(self, key, value, search_text, case_sensitive, whole_words):
        """Check if key or value matches the search text."""
        text_to_search = key + " " + value
        
        if not case_sensitive:
            text_to_search = text_to_search.lower()
            search_text = search_text.lower()
        
        if whole_words:
            import re
            pattern = r'\b' + re.escape(search_text) + r'\b'
            return bool(re.search(pattern, text_to_search))
        else:
            return search_text in text_to_search
    
    def find_next(self):
        """Find next occurrence."""
        self.search_in_tree(forward=True)
    
    def find_previous(self):
        """Find previous occurrence."""
        self.search_in_tree(forward=False)
    
    def replace_current(self):
        """Replace the currently selected match."""
        tab = self.get_current_tab()
        if not tab:
            return
        
        if self.current_match_index < 0 or not self.last_match_items:
            self.status_label.setText("No match selected. Use Find Next first.")
            return
        
        search_text = self.find_edit.text()
        replace_text = self.replace_edit.text()
        
        if not search_text:
            return
        
        section, item = self.last_match_items[self.current_match_index]
        
        case_sensitive = self.case_sensitive_cb.isChecked()
        search_keys = self.search_keys_rb.isChecked() or self.search_both_rb.isChecked()
        search_values = self.search_values_rb.isChecked() or self.search_both_rb.isChecked()
        
        if search_keys:
            old_key = item.text(0)
            if case_sensitive:
                new_key = old_key.replace(search_text, replace_text)
            else:
                import re
                pattern = re.compile(re.escape(search_text), re.IGNORECASE)
                new_key = pattern.sub(replace_text, old_key)
            
            if new_key != old_key:
                item.setText(0, new_key)
                tab.on_item_changed(item, 0)
        
        if search_values:
            old_value = item.text(1)
            if case_sensitive:
                new_value = old_value.replace(search_text, replace_text)
            else:
                import re
                pattern = re.compile(re.escape(search_text), re.IGNORECASE)
                new_value = pattern.sub(replace_text, old_value)
            
            if new_value != old_value:
                item.setText(1, new_value)
                tab.on_item_changed(item, 1)
        
        self.last_match_items.pop(self.current_match_index)
        if self.last_match_items:
            self.current_match_index = min(self.current_match_index, len(self.last_match_items) - 1)
            self.find_next()
        else:
            self.status_label.setText("No more matches")
            self.current_match_index = -1
    
    def replace_all(self):
        """Replace all occurrences in the current tab."""
        tab = self.get_current_tab()
        if not tab:
            return
        
        search_text = self.find_edit.text()
        replace_text = self.replace_edit.text()
        
        if not search_text:
            self.status_label.setText("Enter text to find")
            return
        
        case_sensitive = self.case_sensitive_cb.isChecked()
        whole_words = self.whole_words_cb.isChecked()
        search_keys = self.search_keys_rb.isChecked() or self.search_both_rb.isChecked()
        search_values = self.search_values_rb.isChecked() or self.search_both_rb.isChecked()
        
        count = 0
        tree = tab.tree
        
        tree.blockSignals(True)
        
        try:
            for i in range(tree.topLevelItemCount()):
                section = tree.topLevelItem(i)
                for j in range(section.childCount()):
                    item = section.child(j)
                    
                    if search_keys:
                        old_key = item.text(0)
                        if self._matches(old_key, "", search_text, case_sensitive, whole_words):
                            if case_sensitive:
                                new_key = old_key.replace(search_text, replace_text)
                            else:
                                import re
                                pattern = re.compile(re.escape(search_text), re.IGNORECASE)
                                new_key = pattern.sub(replace_text, old_key)
                            
                            if new_key != old_key:
                                item.setText(0, new_key)
                                tab.on_item_changed(item, 0)
                                count += 1
                    
                    if search_values:
                        old_value = item.text(1)
                        if self._matches("", old_value, search_text, case_sensitive, whole_words):
                            if case_sensitive:
                                new_value = old_value.replace(search_text, replace_text)
                            else:
                                import re
                                pattern = re.compile(re.escape(search_text), re.IGNORECASE)
                                new_value = pattern.sub(replace_text, old_value)
                            
                            if new_value != old_value:
                                item.setText(1, new_value)
                                tab.on_item_changed(item, 1)
                                count += 1
        finally:
            tree.blockSignals(False)
        
        self.status_label.setText(f"Replaced {count} occurrence(s)")
        self.last_match_items = []
        self.current_match_index = -1


class MissingTranslationDialog(QDialog):
    """Custom dialog for reviewing missing translations with editable suggestion field."""
    
    def __init__(self, key, original_text, translated_text, src_lang, dest_lang, parent=None):
        super().__init__(parent)
        self.setWindowTitle(tr("missing_translation"))
        self.resize(600, 300)
        
        self.key = key
        self.original_text = original_text
        self.translated_text = translated_text
        self.src_lang = src_lang
        self.dest_lang = dest_lang
        
        self.user_suggestion = None
        
        layout = QVBoxLayout(self)
        
        header_label = QLabel(f"<b>{tr('add_missing_key', code=dest_lang)}</b>")
        layout.addWidget(header_label)
        
        layout.addSpacing(10)
        
        key_layout = QHBoxLayout()
        key_layout.addWidget(QLabel(f"<b>{tr('key_label')}:</b>"))
        key_value = QLabel(key)
        key_value.setStyleSheet("color: #0066cc;")
        key_layout.addWidget(key_value)
        key_layout.addStretch()
        layout.addLayout(key_layout)
        
        layout.addSpacing(5)
        
        orig_layout = QHBoxLayout()
        orig_layout.addWidget(QLabel(f"<b>{tr('original_label')} ({src_lang}):</b>"))
        orig_value = QLabel(original_text)
        orig_value.setWordWrap(True)
        orig_layout.addWidget(orig_value, 1)
        layout.addLayout(orig_layout)
        
        layout.addSpacing(5)
        
        auto_layout = QVBoxLayout()
        auto_layout.addWidget(QLabel(f"<b>{tr('translated_label')} ({dest_lang}) [Google Translate]:</b>"))
        self.auto_label = QLabel(translated_text)
        self.auto_label.setWordWrap(True)
        self.auto_label.setStyleSheet("background-color: #f0f0f0; padding: 5px; border: 1px solid #ccc;")
        auto_layout.addWidget(self.auto_label)
        layout.addLayout(auto_layout)
        
        layout.addSpacing(10)
        
        suggestion_layout = QVBoxLayout()
        suggestion_label = QLabel(f"<b>{tr('translated_label')} ({dest_lang}) [Editable]:</b>")
        suggestion_label.setStyleSheet("color: #009900;")
        suggestion_layout.addWidget(suggestion_label)
        
        self.suggestion_edit = QLineEdit()
        self.suggestion_edit.setText(translated_text)
        self.suggestion_edit.setPlaceholderText("Enter your custom translation here...")
        self.suggestion_edit.setStyleSheet("background-color: #ffffcc; padding: 5px; border: 2px solid #009900;")
        suggestion_layout.addWidget(self.suggestion_edit)
        
        hint_label = QLabel("💡 Tip: You can edit the translation above. Your version will be saved.")
        hint_label.setStyleSheet("color: #666; font-size: 9pt; font-style: italic;")
        suggestion_layout.addWidget(hint_label)
        
        layout.addLayout(suggestion_layout)
        
        layout.addSpacing(10)
        
        button_layout = QHBoxLayout()
        
        self.btn_accept = QPushButton("✓ &Accept")
        self.btn_accept.setStyleSheet("background-color: #4CAF50; color: white; padding: 8px 20px; font-weight: bold;")
        self.btn_accept.clicked.connect(self.accept_translation)
        
        self.btn_skip = QPushButton("✗ &Skip")
        self.btn_skip.setStyleSheet("background-color: #f44336; color: white; padding: 8px 20px; font-weight: bold;")
        self.btn_skip.clicked.connect(self.reject)
        
        self.btn_copy_auto = QPushButton("📋 Use Auto-translation")
        self.btn_copy_auto.setToolTip("Reset to Google Translate's suggestion")
        self.btn_copy_auto.clicked.connect(self.copy_auto_translation)
        
        button_layout.addWidget(self.btn_accept)
        button_layout.addWidget(self.btn_skip)
        button_layout.addStretch()
        button_layout.addWidget(self.btn_copy_auto)
        
        layout.addLayout(button_layout)
        
        self.suggestion_edit.setFocus()
        self.suggestion_edit.selectAll()
    
    def copy_auto_translation(self):
        self.suggestion_edit.setText(self.translated_text)
        self.suggestion_edit.selectAll()
        self.suggestion_edit.setFocus()
    
    def accept_translation(self):
        self.user_suggestion = self.suggestion_edit.text().strip()
        if not self.user_suggestion:
            self.user_suggestion = self.translated_text
        self.accept()
    
    def get_translation(self):
        return self.user_suggestion if self.user_suggestion else self.translated_text


# =========================
# Section Add Dialog
# =========================
class AddSectionDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(tr("add_section"))
        self.resize(300, 120)

        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText(tr("section_title"))

        btn_before = QPushButton(tr("before"))
        btn_after = QPushButton(tr("after"))
        btn_cancel = QPushButton(tr("cancel"))

        btn_before.clicked.connect(lambda: self.done(1))
        btn_after.clicked.connect(lambda: self.done(2))
        btn_cancel.clicked.connect(self.reject)

        hl = QHBoxLayout()
        hl.addWidget(btn_before)
        hl.addWidget(btn_after)
        hl.addWidget(btn_cancel)

        layout = QVBoxLayout(self)
        layout.addWidget(self.name_edit)
        layout.addLayout(hl)

# =========================
# Language Manager Dialog
# =========================
class LanguageManagerDialog(QDialog):
    def __init__(self, registry, existing_langs, parent=None):
        super().__init__(parent)
        self.setWindowTitle(tr("language_settings"))
        self.resize(700, 500)
        self.registry = registry
        self.existing_langs = existing_langs
        self.checkboxes = {}

        self.table = QTreeWidget()
        self.table.setColumnCount(3)
        self.table.setHeaderLabels([tr("language"), tr("code"), tr("active")])
        self.table.setRootIsDecorated(False)
        self.table.setAlternatingRowColors(True)
        self.table.setColumnWidth(0, 200)
        self.table.setColumnWidth(1, 100)
        self.table.setColumnWidth(2, 80)
        self.table.setEditTriggers(QTreeWidget.NoEditTriggers)

        for name, code in registry.items():
            item = QTreeWidgetItem([name, code, ""])
            item.setFlags(item.flags() | Qt.ItemIsEditable)
            self.table.addTopLevelItem(item)
            cb = QCheckBox()
            cb.setChecked(code in existing_langs)
            self.checkboxes[self.table.indexOfTopLevelItem(item)] = cb
            container = QWidget()
            layout = QHBoxLayout(container)
            layout.addWidget(cb)
            layout.setAlignment(Qt.AlignCenter)
            layout.setContentsMargins(0, 0, 0, 0)
            self.table.setItemWidget(item, 2, container)

        self.table.itemDoubleClicked.connect(self.on_item_double_clicked)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        container_widget = QWidget()
        layout_inner = QVBoxLayout()
        layout_inner.addWidget(self.table)
        container_widget.setLayout(layout_inner)
        scroll.setWidget(container_widget)

        layout = QVBoxLayout(self)
        layout.addWidget(scroll)

        hl = QHBoxLayout()
        btn_add = QPushButton(tr("add_language"))
        btn_del = QPushButton(tr("delete_language"))
        hl.addWidget(btn_add)
        hl.addWidget(btn_del)
        hl.addStretch()
        layout.addLayout(hl)

        btn_add.clicked.connect(self.add_row)
        btn_del.clicked.connect(self.delete_row)

        self.buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.buttons.accepted.connect(self.accept)
        self.buttons.rejected.connect(self.reject)
        layout.addWidget(self.buttons)

    def on_item_double_clicked(self, item, column):
        if column in [0, 1]:
            self.table.setEditTriggers(QTreeWidget.DoubleClicked | QTreeWidget.EditKeyPressed)
            self.table.editItem(item, column)
            self.table.itemChanged.connect(self.disable_editing)

    def disable_editing(self):
        self.table.setEditTriggers(QTreeWidget.NoEditTriggers)
        self.table.itemChanged.disconnect(self.disable_editing)

    def add_row(self):
        item = QTreeWidgetItem([tr("new_language"), "xx", ""])
        item.setFlags(item.flags() | Qt.ItemIsEditable)
        self.table.addTopLevelItem(item)
        cb = QCheckBox()
        cb.setChecked(False)
        index = self.table.indexOfTopLevelItem(item)
        self.checkboxes[index] = cb
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.addWidget(cb)
        layout.setAlignment(Qt.AlignCenter)
        layout.setContentsMargins(0, 0, 0, 0)
        self.table.setItemWidget(item, 2, container)

    def delete_row(self):
        item = self.table.currentItem()
        if item:
            index = self.table.indexOfTopLevelItem(item)
            self.table.takeTopLevelItem(index)
            if index in self.checkboxes:
                del self.checkboxes[index]
            self.rebuild_checkbox_dict()

    def rebuild_checkbox_dict(self):
        new_checkboxes = {}
        for i in range(self.table.topLevelItemCount()):
            item = self.table.topLevelItem(i)
            widget = self.table.itemWidget(item, 2)
            if widget:
                cb = widget.findChild(QCheckBox)
                if cb:
                    new_checkboxes[i] = cb
        self.checkboxes = new_checkboxes

    def get_registry(self):
        registry = OrderedDict()
        for i in range(self.table.topLevelItemCount()):
            item = self.table.topLevelItem(i)
            name = item.text(0).strip()
            code = item.text(1).strip()
            if name and code:
                registry[name] = code
        return registry

    def get_active_languages(self):
        active = []
        for i in range(self.table.topLevelItemCount()):
            item = self.table.topLevelItem(i)
            if i in self.checkboxes and self.checkboxes[i].isChecked():
                code = item.text(1).strip()
                if code:
                    active.append(code)
        return active

# =========================
# Language Tab UI
# =========================
class LanguageTab(QWidget):
    def __init__(self, language_block, main_window=None):
        super().__init__()
        self.block = language_block
        self.main_window = main_window
        self.tree = QTreeWidget()
        self.tree.setColumnCount(2)
        self.tree.setHeaderLabels([tr("key"), tr("text")])
        self.tree.setColumnWidth(0, 350)
        self.tree.itemChanged.connect(self.on_item_changed)

        # Drag & Drop
        self.tree.setDragEnabled(True)
        self.tree.setAcceptDrops(True)
        self.tree.setDropIndicatorShown(True)
        self.tree.setDragDropMode(QTreeWidget.InternalMove)
        self.tree.model().rowsMoved.connect(self.on_rows_moved)
        
        # Install event filter to capture Ctrl+Arrow keys
        self.tree.installEventFilter(self)

        self.populate()

        btn_sec_add = QPushButton(tr("add_section"))
        btn_sec_edit = QPushButton(tr("edit_section"))
        btn_sec_del = QPushButton(tr("delete_section"))
        btn_add = QPushButton("[+]")
        btn_del = QPushButton("[-]")
        btn_expand = QPushButton(tr("expand_all"))
        btn_collapse = QPushButton(tr("collapse_all"))
        btn_delete_lang = QPushButton(tr("delete"))
        btn_remove_dupes = QPushButton(tr("remove_duplicates"))

        btn_sec_add.clicked.connect(self.add_section)
        btn_sec_edit.clicked.connect(self.edit_section)
        btn_sec_del.clicked.connect(self.delete_section)
        btn_add.clicked.connect(self.add_entry)
        btn_del.clicked.connect(self.delete_item)
        btn_delete_lang.clicked.connect(self.delete_language)
        btn_remove_dupes.clicked.connect(self.remove_duplicates)
        btn_expand.clicked.connect(self.tree.expandAll)
        btn_collapse.clicked.connect(self.tree.collapseAll)

        hl = QHBoxLayout()
        hl.addWidget(btn_delete_lang)
        hl.addWidget(btn_remove_dupes)
        hl.addSpacing(10)
        hl.addWidget(btn_sec_add)
        hl.addWidget(btn_sec_edit)
        hl.addWidget(btn_sec_del)
        hl.addSpacing(10)
        hl.addWidget(btn_add)
        hl.addWidget(btn_del)
        hl.addStretch()
        hl.addWidget(btn_expand)
        hl.addWidget(btn_collapse)

        layout = QVBoxLayout(self)
        layout.addLayout(hl)
        layout.addWidget(self.tree)    


    def eventFilter(self, obj, event):
        """Handle Ctrl+Arrow key combinations for tree navigation."""
        if obj == self.tree and event.type() == event.KeyPress:
            modifiers = event.modifiers()
            key = event.key()
            
            if modifiers == Qt.ControlModifier:
                if key == Qt.Key_Up:
                    self.move_item_up()
                    return True
                elif key == Qt.Key_Down:
                    self.move_item_down()
                    return True
                elif key == Qt.Key_Left:
                    self.promote_item()
                    return True
                elif key == Qt.Key_Right:
                    self.demote_item()
                    return True
        
        return super().eventFilter(obj, event)

    def move_item_up(self):
        """Move selected item up in the tree (Ctrl+Up)."""
        item = self.tree.currentItem()
        if not item:
            return
        
        parent = item.parent()
        
        if parent is None:
            data = item.data(0, Qt.UserRole)
            if not data or data[0] != "section":
                return
            
            index = self.tree.indexOfTopLevelItem(item)
            if index <= 0:
                return
            
            self.tree.takeTopLevelItem(index)
            self.tree.insertTopLevelItem(index - 1, item)
            self.tree.setCurrentItem(item)
            self.rebuild_sections_from_tree()
        
        else:
            data = item.data(0, Qt.UserRole)
            if not data or data[0] != "entry":
                return
            
            index = parent.indexOfChild(item)
            if index <= 0:
                return
            
            parent.takeChild(index)
            parent.insertChild(index - 1, item)
            self.tree.setCurrentItem(item)
            
            _, sec_name, _ = data
            self.rebuild_section_entries(sec_name, parent)

    def move_item_down(self):
        """Move selected item down in the tree (Ctrl+Down)."""
        item = self.tree.currentItem()
        if not item:
            return
        
        parent = item.parent()
        
        if parent is None:
            data = item.data(0, Qt.UserRole)
            if not data or data[0] != "section":
                return
            
            index = self.tree.indexOfTopLevelItem(item)
            if index >= self.tree.topLevelItemCount() - 1:
                return
            
            self.tree.takeTopLevelItem(index)
            self.tree.insertTopLevelItem(index + 1, item)
            self.tree.setCurrentItem(item)
            self.rebuild_sections_from_tree()
        
        else:
            data = item.data(0, Qt.UserRole)
            if not data or data[0] != "entry":
                return
            
            index = parent.indexOfChild(item)
            if index >= parent.childCount() - 1:
                return
            
            parent.takeChild(index)
            parent.insertChild(index + 1, item)
            self.tree.setCurrentItem(item)
            
            _, sec_name, _ = data
            self.rebuild_section_entries(sec_name, parent)

    def promote_item(self):
        """Promote item to previous section (Ctrl+Left)."""
        item = self.tree.currentItem()
        if not item or not item.parent():
            return
        
        data = item.data(0, Qt.UserRole)
        if not data or data[0] != "entry":
            return
        
        _, current_sec_name, key = data
        current_section_item = item.parent()
        
        current_sec_index = self.tree.indexOfTopLevelItem(current_section_item)
        if current_sec_index <= 0:
            QMessageBox.information(self, tr("move_to_prev_section"), 
                                   "No previous section to move this entry to.")
            return
        
        prev_section_item = self.tree.topLevelItem(current_sec_index - 1)
        prev_sec_data = prev_section_item.data(0, Qt.UserRole)
        if not prev_sec_data or prev_sec_data[0] != "section":
            return
        
        prev_sec_name = prev_sec_data[1]
        entry_key = item.text(0)
        entry_value = item.text(1)
        
        current_section = self.block.sections.get(current_sec_name)
        if current_section and entry_key in current_section.entries:
            entry = current_section.entries.pop(entry_key)
            
            prev_section = self.block.sections.get(prev_sec_name)
            if prev_section:
                if entry_key in prev_section.entries:
                    QMessageBox.warning(self, tr("confirm_delete"),
                                       f"Key '{entry_key}' already exists in section '{prev_sec_name}'!")
                    current_section.entries[entry_key] = entry
                    return
                
                prev_section.entries[entry_key] = entry
                current_section_item.removeChild(item)
                
                new_item = QTreeWidgetItem([entry_key, entry_value])
                new_item.setFlags(new_item.flags() | Qt.ItemIsEditable)
                new_item.setData(0, Qt.UserRole, ("entry", prev_sec_name, entry_key))
                prev_section_item.addChild(new_item)
                
                current_section_item.setText(0, f"{current_sec_name} [{len(current_section.entries)}]")
                prev_section_item.setText(0, f"{prev_sec_name} [{len(prev_section.entries)}]")
                
                self.tree.setCurrentItem(new_item)
                prev_section_item.setExpanded(True)

    def demote_item(self):
        """Demote item to next section (Ctrl+Right)."""
        item = self.tree.currentItem()
        if not item or not item.parent():
            return
        
        data = item.data(0, Qt.UserRole)
        if not data or data[0] != "entry":
            return
        
        _, current_sec_name, key = data
        current_section_item = item.parent()
        
        current_sec_index = self.tree.indexOfTopLevelItem(current_section_item)
        if current_sec_index >= self.tree.topLevelItemCount() - 1:
            QMessageBox.information(self, tr("move_to_next_section"),
                                   "No next section to move this entry to.")
            return
        
        next_section_item = self.tree.topLevelItem(current_sec_index + 1)
        next_sec_data = next_section_item.data(0, Qt.UserRole)
        if not next_sec_data or next_sec_data[0] != "section":
            return
        
        next_sec_name = next_sec_data[1]
        entry_key = item.text(0)
        entry_value = item.text(1)
        
        current_section = self.block.sections.get(current_sec_name)
        if current_section and entry_key in current_section.entries:
            entry = current_section.entries.pop(entry_key)
            
            next_section = self.block.sections.get(next_sec_name)
            if next_section:
                if entry_key in next_section.entries:
                    QMessageBox.warning(self, tr("confirm_delete"),
                                       f"Key '{entry_key}' already exists in section '{next_sec_name}'!")
                    current_section.entries[entry_key] = entry
                    return
                
                next_section.entries[entry_key] = entry
                current_section_item.removeChild(item)
                
                new_item = QTreeWidgetItem([entry_key, entry_value])
                new_item.setFlags(new_item.flags() | Qt.ItemIsEditable)
                new_item.setData(0, Qt.UserRole, ("entry", next_sec_name, entry_key))
                next_section_item.insertChild(0, new_item)
                
                current_section_item.setText(0, f"{current_sec_name} [{len(current_section.entries)}]")
                next_section_item.setText(0, f"{next_sec_name} [{len(next_section.entries)}]")
                
                self.tree.setCurrentItem(new_item)
                next_section_item.setExpanded(True)

    def rebuild_sections_from_tree(self):
        """Rebuild the sections OrderedDict from the current tree order."""
        new_sections = OrderedDict()
        
        for i in range(self.tree.topLevelItemCount()):
            sec_item = self.tree.topLevelItem(i)
            data = sec_item.data(0, Qt.UserRole)
            if not data or data[0] != "section":
                continue
            
            sec_name = data[1]
            
            if sec_name in self.block.sections:
                section = self.block.sections[sec_name]
            else:
                section = TranslationSection(sec_name)
            
            new_entries = OrderedDict()
            for j in range(sec_item.childCount()):
                child = sec_item.child(j)
                entry_data = child.data(0, Qt.UserRole)
                if entry_data and entry_data[0] == "entry":
                    _, _, entry_key = entry_data
                    if entry_key in section.entries:
                        new_entries[entry_key] = section.entries[entry_key]
            
            section.entries = new_entries
            new_sections[sec_name] = section
        
        self.block.sections = new_sections

    def rebuild_section_entries(self, sec_name, section_item):
        """Rebuild entries OrderedDict for a specific section from tree order."""
        section = self.block.sections.get(sec_name)
        if not section:
            return
        
        new_entries = OrderedDict()
        
        for i in range(section_item.childCount()):
            child = section_item.child(i)
            data = child.data(0, Qt.UserRole)
            if data and data[0] == "entry":
                _, _, key = data
                if key in section.entries:
                    new_entries[key] = section.entries[key]
        
        section.entries = new_entries

    def add_section(self):
        item = self.tree.currentItem()
        if not item:
            QMessageBox.warning(self, tr("no_selection"), tr("select_section_to_add"))
            return

        if item.parent():
            item = item.parent()

        data = item.data(0, Qt.UserRole)
        if not data or data[0] != "section":
            return

        dlg = AddSectionDialog(self)
        result = dlg.exec_()
        if result not in (1, 2):
            return

        new_name = dlg.name_edit.text().strip()
        if not new_name:
            return

        if self.main_window:
            self.main_window.save_state()

        sections = self.block.sections
        keys = list(sections.keys())
        idx = keys.index(data[1])

        if result == 2:  # after
            idx += 1

        new_sections = OrderedDict()
        inserted = False
        for i, name in enumerate(keys):
            if i == idx:
                new_sections[new_name] = TranslationSection(new_name)
                inserted = True
            new_sections[name] = sections[name]

        if not inserted:
            new_sections[new_name] = TranslationSection(new_name)

        self.block.sections = new_sections
        self.populate()

    def edit_section(self):
        item = self.tree.currentItem()
        if not item:
            return

        if item.parent():
            item = item.parent()

        data = item.data(0, Qt.UserRole)
        if not data or data[0] != "section":
            return

        old_name = data[1]
        text, ok = QInputDialog.getText(
            self,
            tr("edit_section"),
            tr("section_title"),
            text=old_name
        )
        if not ok or not text.strip():
            return

        new_name = text.strip()
        if new_name == old_name:
            return

        if self.main_window:
            self.main_window.save_state()
        
        new_sections = OrderedDict()
        for name, sec in self.block.sections.items():
            if name == old_name:
                sec.name = new_name
                new_sections[new_name] = sec
            else:
                new_sections[name] = sec

        self.block.sections = new_sections
        self.populate()

    def delete_section(self):
        item = self.tree.currentItem()
        if not item:
            return

        if item.parent():
            item = item.parent()

        data = item.data(0, Qt.UserRole)
        if not data or data[0] != "section":
            return

        name = data[1]
        sections = self.block.sections
        keys = list(sections.keys())

        if len(keys) <= 1:
            QMessageBox.warning(self, tr("error"), tr("cannot_delete_last_section"))
            return

        reply = QMessageBox.question(
            self, tr("confirm_delete"),
            tr("delete_section_prompt", section=name),
            QMessageBox.Yes | QMessageBox.No
        )
        if reply != QMessageBox.Yes:
            return

        if self.main_window:
            self.main_window.save_state()
        
        idx = keys.index(name)

        if idx > 0:
            target = sections[keys[idx - 1]]
        elif idx + 1 < len(keys):
            target = sections[keys[idx + 1]]
        else:
            target = TranslationSection("Default")
            sections["Default"] = target

        for k, v in sections[name].entries.items():
            if k not in target.entries:
                target.entries[k] = v

        del sections[name]
        self.populate()

    def on_rows_moved(self):
        """Sync data model after drag & drop."""
        new_sections = OrderedDict()

        for i in range(self.tree.topLevelItemCount()):
            sec_item = self.tree.topLevelItem(i)
            sec_name = sec_item.text(0).split(" [")[0].strip()
            section = TranslationSection(sec_name)

            for j in range(sec_item.childCount()):
                child = sec_item.child(j)
                key = child.text(0)
                val = child.text(1)
                section.entries[key] = TranslationEntry(key, val)
                child.setData(0, Qt.UserRole, ("entry", sec_name, key))

            sec_item.setData(0, Qt.UserRole, ("section", sec_name))
            sec_item.setText(0, f"{sec_name} [{len(section.entries)}]")
            new_sections[sec_name] = section

        self.block.sections = new_sections
    
    def remove_duplicates(self):
        """Remove duplicate keys across all sections in this language."""
        seen_keys = {}
        duplicates = []

        for sec_name, sec in self.block.sections.items():
            for key in list(sec.entries.keys()):
                if key in seen_keys:
                    duplicates.append((sec_name, key))
                else:
                    seen_keys[key] = sec_name

        if not duplicates:
            QMessageBox.information(
                self,
                tr("remove_duplicates"),
                tr("no_duplicates_found")
            )
            return

        summary_lines = []
        for sec_name, key in duplicates:
            summary_lines.append(f"  [{sec_name}]  {key}")
        summary = "\n".join(summary_lines)

        reply = QMessageBox.question(
            self,
            tr("remove_duplicates"),
            tr("duplicates_found", count=len(duplicates)) + f"\n\n{summary}\n\n"
            + tr("duplicates_confirm"),
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            for sec_name, key in duplicates:
                if sec_name in self.block.sections:
                    sec = self.block.sections[sec_name]
                    if key in sec.entries:
                        del sec.entries[key]

            self.tree.blockSignals(True)
            try:
                self.tree.clear()
                self.populate()
            finally:
                self.tree.blockSignals(False)

            QMessageBox.information(
                self,
                tr("remove_duplicates"),
                tr("duplicates_removed", count=len(duplicates))
            )
        
    def delete_language(self):
        mw = self.main_window
        if not mw:
            return
        lang_code = mw.tabs.tabText(mw.tabs.indexOf(self))
        if not lang_code:
            return
        reply = QMessageBox.question(
            self, tr("confirm_delete_language"),
            tr("delete_language_prompt", language=lang_code, code=lang_code),
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            if lang_code in mw.languages:
                del mw.languages[lang_code]
                index = mw.tabs.indexOf(self)
                mw.tabs.removeTab(index)
                mw._update_title()
                
    def delete_current_language(self):
        if not self.main_window:
            return
        if len(self.main_window.languages) <= 1:
            QMessageBox.warning(self, tr("delete_language_title"), tr("cannot_delete_last"))
            return
        reply = QMessageBox.question(
            self, tr("delete_language_title"),
            tr("delete_language_prompt", language=self.block.code, code=self.block.code),
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            if self.block.code in self.main_window.languages:
                del self.main_window.languages[self.block.code]
            self.main_window.refresh_tabs()

    def populate(self):
        self.tree.clear()
        for sec in self.block.sections.values():
            sec_item = QTreeWidgetItem([f"{sec.name} [{len(sec.entries)}]", ""])
            sec_item.setFirstColumnSpanned(True)
            sec_item.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            sec_item.setData(0, Qt.UserRole, ("section", sec.name))
            self.tree.addTopLevelItem(sec_item)
            for entry in sec.entries.values():
                item = QTreeWidgetItem([entry.key, entry.value])
                item.setFlags(item.flags() | Qt.ItemIsEditable)
                item.setData(0, Qt.UserRole, ("entry", sec.name, entry.key))
                sec_item.addChild(item)
        self.tree.expandAll()
        
        
    def on_item_changed(self, item, column):
        """Handle editing of BOTH keys (column 0) and values (column 1)."""
        self.tree.blockSignals(True)
        try:
            data = item.data(0, Qt.UserRole)
            if not data or data[0] != "entry":
                return

            _, sec_name, old_key = data
            section = self.block.sections.get(sec_name)
            if not section:
                return

            if self.main_window:
                self.main_window.save_state()

            if column == 0:  # KEY changed
                new_key = item.text(0).strip()
                if not new_key or new_key == old_key:
                    return
                
                if new_key in section.entries and new_key != old_key:
                    QMessageBox.warning(self, "Duplicate Key", f"Key '{new_key}' already exists!")
                    item.setText(0, old_key)
                    return
                
                entry = section.entries.pop(old_key)
                entry.key = new_key
                section.entries[new_key] = entry
                item.setData(0, Qt.UserRole, ("entry", sec_name, new_key))

            elif column == 1:  # VALUE changed
                new_value = item.text(1)
                if old_key in section.entries:
                    entry = section.entries[old_key]
                    entry.value = new_value

        finally:
            self.tree.blockSignals(False)


        
    def check_duplicates(self):
        seen = {}
        for i in range(self.tree.topLevelItemCount()):
            sec = self.tree.topLevelItem(i)
            for j in range(sec.childCount()):
                item = sec.child(j)
                key = item.text(0)
                item.setBackground(0, QColor("white"))
                if key:
                    if key in seen:
                        item.setBackground(0, QColor("red"))
                        seen[key].setBackground(0, QColor("red"))
                    else:
                        seen[key] = item

    def add_entry(self):
        if self.main_window:
            self.main_window.save_state()        
        item = self.tree.currentItem()
        if not item:
            QMessageBox.warning(self, tr("no_selection"), tr("select_section_to_add"))
            return
        if item.parent() is None:
            sec_item = item
        else:
            sec_item = item.parent()
        data = sec_item.data(0, Qt.UserRole)
        if not data or data[0] != "section":
            return
        sec_name = data[1]
        section = self.block.sections.get(sec_name)
        if not section:
            return
        base_key = "new_key"
        key = base_key
        counter = 1
        while key in section.entries:
            key = f"{base_key}_{counter}"
            counter += 1
        entry = TranslationEntry(key, "")
        section.entries[key] = entry
        child = QTreeWidgetItem([key, ""])
        child.setFlags(child.flags() | Qt.ItemIsEditable)
        child.setData(0, Qt.UserRole, ("entry", sec_name, key))
        sec_item.addChild(child)
        sec_item.setText(0, f"{sec_name} [{len(section.entries)}]")

    def delete_item(self):
        item = self.tree.currentItem()
        if not item or item.parent() is None:
            QMessageBox.warning(self, tr("invalid_selection"), tr("select_entry_to_delete"))
            return
        data = item.data(0, Qt.UserRole)
        if not data or data[0] != "entry":
            return
        _, sec_name, key = data
        section = self.block.sections.get(sec_name)
        if section and key in section.entries:
            reply = QMessageBox.question(
                self, tr("confirm_delete"),
                tr("delete_key_prompt", key=key),
                QMessageBox.Yes | QMessageBox.No
            )
            if reply == QMessageBox.Yes:
                if self.main_window:
                    self.main_window.save_state()                
                del section.entries[key]
                sec_item = item.parent()
                sec_item.removeChild(item)
                sec_item.setText(0, f"{sec_name} [{len(section.entries)}]")

# =========================
# Main Window
# =========================
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(tr("default_title"))
        self.resize(900, 600)
        self.translator = Translator()
        self.languages = OrderedDict()
        self.language_registry = DEFAULT_LANGUAGE_REGISTRY.copy()
        self.filepath = None
        self.recent_files = []
        self.max_recent_files = 10
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        self.undo_stack = deque(maxlen=50)
        self.redo_stack = deque(maxlen=50)
        self.current_state = None

        if lang in RTL_LANGUAGES:
            self.setLayoutDirection(Qt.RightToLeft)

        self.ini = configparser.ConfigParser()
        self.ini.optionxform = str
        self.load_ini()
        self.build_menus()
        self.build_toolbar()
        self.update_recent_menu()

    # ─────────────────────────────────────────────────────────────
    # Title bar helper
    # ─────────────────────────────────────────────────────────────
    def _update_title(self):
        """Central method: always call this to keep the title bar consistent.

        Format:
            • No file open          →  <AppName>
            • New unsaved file      →  <AppName>  —  New File
            • Saved file            →  <AppName>  —  <filename.py>   [<full/path/to/file.py>]
        """
        app_name = tr("default_title")
        if self.filepath:
            filename = os.path.basename(self.filepath)
            self.setWindowTitle(f"{app_name}  —  {filename}   [{self.filepath}]")
        elif self.languages:
            self.setWindowTitle(f"{app_name}  —  {tr('new_file_title')}")
        else:
            self.setWindowTitle(app_name)

    def build_menus(self):
        menubar = self.menuBar()

        # ── File Menu ───────────────────────────────────────────────────────
        file_menu = menubar.addMenu(tr("file"))

        self.new_action = QAction(tr("new"), self)
        self.new_action.setShortcut("Ctrl+N")
        self.new_action.triggered.connect(self.new_file)

        self.open_action = QAction(tr("open"), self)
        self.open_action.setShortcut("Ctrl+O")
        self.open_action.triggered.connect(self.open_file)

        self.recent_menu = file_menu.addMenu(tr("recent_files"))

        self.close_action = QAction(tr("close"), self)
        self.close_action.setShortcut("Ctrl+W")
        self.close_action.triggered.connect(self.close_file)

        self.save_action = QAction(tr("save"), self)
        self.save_action.setShortcut("Ctrl+S")
        self.save_action.triggered.connect(self.save_file)

        self.exit_action = QAction(tr("exit"), self)
        self.exit_action.triggered.connect(self.close)

        file_menu.addAction(self.new_action)
        file_menu.addAction(self.open_action)
        file_menu.addMenu(self.recent_menu)
        file_menu.addAction(self.close_action)
        file_menu.addSeparator()
        file_menu.addAction(self.save_action)
        file_menu.addSeparator()
        file_menu.addAction(self.exit_action)

        # ── Edit Menu ───────────────────────────────────────────────────────
        edit_menu = menubar.addMenu(tr("edit"))

        self.undo_action = QAction(tr("undo"), self)
        self.undo_action.setShortcut("Ctrl+Z")
        self.undo_action.triggered.connect(self.undo)
        self.undo_action.setEnabled(False)

        self.redo_action = QAction(tr("redo"), self)
        self.redo_action.setShortcut("Ctrl+Y")
        self.redo_action.triggered.connect(self.redo)
        self.redo_action.setEnabled(False)

        edit_menu.addAction(self.undo_action)
        edit_menu.addAction(self.redo_action)
        edit_menu.addSeparator()

        self.find_action = QAction(tr("find"), self)
        self.find_action.setShortcut("Ctrl+F")
        self.find_action.triggered.connect(self.show_find_replace)

        self.replace_action = QAction(tr("replace"), self)
        self.replace_action.setShortcut("Ctrl+H")
        self.replace_action.triggered.connect(self.show_find_replace)

        self.find_next_action = QAction(tr("find_next"), self)
        self.find_next_action.setShortcut("F3")
        self.find_next_action.triggered.connect(self.find_next)

        self.find_prev_action = QAction(tr("find_previous"), self)
        self.find_prev_action.setShortcut("Shift+F3")
        self.find_prev_action.triggered.connect(self.find_previous)

        edit_menu.addAction(self.find_action)
        edit_menu.addAction(self.replace_action)
        edit_menu.addSeparator()
        edit_menu.addAction(self.find_next_action)
        edit_menu.addAction(self.find_prev_action)
        edit_menu.addSeparator()

        self.move_up_action = QAction(tr("move_up"), self)
        self.move_up_action.setShortcut("Ctrl+Up")
        self.move_up_action.triggered.connect(self.move_current_item_up)

        self.move_down_action = QAction(tr("move_down"), self)
        self.move_down_action.setShortcut("Ctrl+Down")
        self.move_down_action.triggered.connect(self.move_current_item_down)

        self.promote_action = QAction(tr("move_to_prev_section"), self)
        self.promote_action.setShortcut("Ctrl+Left")
        self.promote_action.triggered.connect(self.promote_current_item)

        self.demote_action = QAction(tr("move_to_next_section"), self)
        self.demote_action.setShortcut("Ctrl+Right")
        self.demote_action.triggered.connect(self.demote_current_item)

        edit_menu.addAction(self.move_up_action)
        edit_menu.addAction(self.move_down_action)
        edit_menu.addAction(self.promote_action)
        edit_menu.addAction(self.demote_action)

        # ── Options Menu ────────────────────────────────────────────────────
        options_menu = menubar.addMenu(tr("options"))

        self.settings_action = QAction(tr("settings"), self)
        self.settings_action.triggered.connect(self.open_language_manager)

        self.sync_action = QAction(tr("sync_languages"), self)
        self.sync_action.triggered.connect(self.sync_languages)

        self.refresh_action = QAction(tr("refresh"), self)
        self.refresh_action.triggered.connect(self.refresh_language_order)

        options_menu.addAction(self.settings_action)
        options_menu.addAction(self.sync_action)
        options_menu.addSeparator()
        options_menu.addAction(self.refresh_action)
        options_menu.addSeparator()

        # Languages submenu inside Options
        self.ui_languages_menu = QMenu(tr("languages"), self)
        self.ui_lang_action_group = QActionGroup(self)
        self.ui_lang_action_group.setExclusive(True)

        available_langs = get_available_ui_languages()
        for code, display_name in available_langs.items():
            action = QAction(display_name, self, checkable=True)
            action.setData(code)
            if code == lang:
                action.setChecked(True)
            action.triggered.connect(self.change_ui_language)
            self.ui_lang_action_group.addAction(action)
            self.ui_languages_menu.addAction(action)

        options_menu.addMenu(self.ui_languages_menu)

        # ── Help Menu ───────────────────────────────────────────────────────
        help_menu = menubar.addMenu(tr("help"))
        self.about_action = QAction(tr("about"), self)
        self.about_action.triggered.connect(self.show_about)
        help_menu.addAction(self.about_action)
    

    def build_toolbar(self):
        toolbar = QToolBar(tr("main_toolbar"))
        toolbar.setMovable(False)
        self.addToolBar(toolbar)

        toolbar.addAction(self.new_action)
        toolbar.addAction(self.open_action)
        toolbar.addAction(self.close_action)
        toolbar.addSeparator()
        toolbar.addAction(self.save_action)
        toolbar.addSeparator()
        toolbar.addAction(self.undo_action)
        toolbar.addAction(self.redo_action)
        toolbar.addSeparator()
        toolbar.addAction(self.settings_action)
        toolbar.addAction(self.sync_action)
        toolbar.addAction(self.refresh_action)
        toolbar.addSeparator()

        # Find/Replace split button
        find_replace_btn = QToolButton()
        find_replace_btn.setText(tr("find_replace_btn"))
        find_replace_btn.setPopupMode(QToolButton.MenuButtonPopup)
        find_replace_btn.clicked.connect(self.show_find_replace)

        find_replace_menu = QMenu()
        find_replace_menu.addAction(self.find_action)
        find_replace_menu.addAction(self.replace_action)
        find_replace_menu.addSeparator()
        find_replace_menu.addAction(self.find_next_action)
        find_replace_menu.addAction(self.find_prev_action)

        find_replace_btn.setMenu(find_replace_menu)
        toolbar.addWidget(find_replace_btn)

        toolbar.addSeparator()
        toolbar.addAction(self.about_action)


    # ─────────────────────────────────────────────────────────────
    # Undo / Redo
    # ─────────────────────────────────────────────────────────────
    def save_state(self):
        state = copy.deepcopy(self.languages)
        
        if self.current_state is not None:
            if self._states_equal(state, self.current_state):
                return
        
        if self.current_state is not None:
            self.undo_stack.append(self.current_state)
        
        self.current_state = state
        self.redo_stack.clear()
        self.update_undo_redo_buttons()

    def _states_equal(self, state1, state2):
        if len(state1) != len(state2):
            return False
        for code in state1:
            if code not in state2:
                return False
            lang1 = state1[code]
            lang2 = state2[code]
            if len(lang1.sections) != len(lang2.sections):
                return False
            for sec_name in lang1.sections:
                if sec_name not in lang2.sections:
                    return False
                sec1 = lang1.sections[sec_name]
                sec2 = lang2.sections[sec_name]
                if len(sec1.entries) != len(sec2.entries):
                    return False
                for key in sec1.entries:
                    if key not in sec2.entries:
                        return False
                    if sec1.entries[key].value != sec2.entries[key].value:
                        return False
        return True

    def undo(self):
        if not self.undo_stack:
            return
        if self.current_state is not None:
            self.redo_stack.append(self.current_state)
        self.current_state = self.undo_stack.pop()
        self.languages = copy.deepcopy(self.current_state)
        self.refresh_tabs()
        self.update_undo_redo_buttons()

    def redo(self):
        if not self.redo_stack:
            return
        if self.current_state is not None:
            self.undo_stack.append(self.current_state)
        self.current_state = self.redo_stack.pop()
        self.languages = copy.deepcopy(self.current_state)
        self.refresh_tabs()
        self.update_undo_redo_buttons()

    def update_undo_redo_buttons(self):
        if hasattr(self, 'undo_action'):
            self.undo_action.setEnabled(len(self.undo_stack) > 0)
        if hasattr(self, 'redo_action'):
            self.redo_action.setEnabled(len(self.redo_stack) > 0)

    
    # ─────────────────────────────────────────────────────────────
    # Navigation helpers (Edit menu delegates)
    # ─────────────────────────────────────────────────────────────
    def get_current_language_tab(self):
        current_widget = self.tabs.currentWidget()
        if isinstance(current_widget, LanguageTab):
            return current_widget
        return None

    def move_current_item_up(self):
        tab = self.get_current_language_tab()
        if tab:
            tab.move_item_up()

    def move_current_item_down(self):
        tab = self.get_current_language_tab()
        if tab:
            tab.move_item_down()

    def promote_current_item(self):
        tab = self.get_current_language_tab()
        if tab:
            tab.promote_item()

    def demote_current_item(self):
        tab = self.get_current_language_tab()
        if tab:
            tab.demote_item()
        
    # ─────────────────────────────────────────────────────────────
    # Find / Replace
    # ─────────────────────────────────────────────────────────────
    def show_find_replace(self):
        if not hasattr(self, 'find_replace_dialog') or self.find_replace_dialog is None:
            self.find_replace_dialog = FindReplaceDialog(self)
        self.find_replace_dialog.show()
        self.find_replace_dialog.raise_()
        self.find_replace_dialog.activateWindow()
        self.find_replace_dialog.find_edit.setFocus()
        self.find_replace_dialog.find_edit.selectAll()
    
    def find_next(self):
        if not hasattr(self, 'find_replace_dialog') or self.find_replace_dialog is None:
            self.show_find_replace()
        else:
            self.find_replace_dialog.find_next()
    
    def find_previous(self):
        if not hasattr(self, 'find_replace_dialog') or self.find_replace_dialog is None:
            self.show_find_replace()
        else:
            self.find_replace_dialog.find_previous()
    
    # ─────────────────────────────────────────────────────────────
    # UI Language switching
    # ─────────────────────────────────────────────────────────────
    def change_ui_language(self):
        global lang
        action = self.ui_lang_action_group.checkedAction()
        if action:
            new_lang = action.data()
            if new_lang != lang:
                lang = new_lang
                self.ini['UI'] = {'language': lang}
                self.save_ini()
                self.rebuild_ui()

    def rebuild_ui(self):
        """Rebuild all menus, toolbar, and tabs to reflect the new language."""
        if lang in RTL_LANGUAGES:
            self.setLayoutDirection(Qt.RightToLeft)
        else:
            self.setLayoutDirection(Qt.LeftToRight)

        for tb in self.findChildren(QToolBar):
            self.removeToolBar(tb)
            tb.deleteLater()

        self.menuBar().clear()
        self.build_menus()
        self.build_toolbar()
        self.update_recent_menu()
        self.refresh_tabs()
        self._update_title()
        

    # ─────────────────────────────────────────────────────────────
    # INI handling
    # ─────────────────────────────────────────────────────────────
    def load_ini(self):
        global lang
        if os.path.exists(INI_FILE):
            self.ini.read(INI_FILE, encoding='utf-8')
        if 'UI' in self.ini:
            saved_lang = self.ini['UI'].get('language', '')
            if saved_lang and saved_lang in translations:
                lang = saved_lang
                if lang in RTL_LANGUAGES:
                    self.setLayoutDirection(Qt.RightToLeft)
                else:
                    self.setLayoutDirection(Qt.LeftToRight)
        if 'RecentFiles' in self.ini:
            self.recent_files = [self.ini['RecentFiles'].get(f'file{i}', '')
                                 for i in range(1, 11) if self.ini['RecentFiles'].get(f'file{i}', '')]
        if 'Languages' in self.ini:
            saved_registry = OrderedDict()
            for name, code in self.ini['Languages'].items():
                if name and code:
                    saved_registry[name] = code
            if saved_registry:
                self.language_registry = saved_registry
                

    def save_ini(self):
        if 'RecentFiles' in self.ini:
            self.ini.remove_section('RecentFiles')
        self.ini['RecentFiles'] = {}
        for i, path in enumerate(self.recent_files[:10], start=1):
            self.ini['RecentFiles'][f'file{i}'] = path

        if 'Languages' in self.ini:
            self.ini.remove_section('Languages')
        self.ini['Languages'] = {}
        for name, code in self.language_registry.items():
            self.ini['Languages'][name] = code

        if 'UI' not in self.ini:
            self.ini['UI'] = {}
        self.ini['UI']['language'] = lang

        with open(INI_FILE, 'w', encoding='utf-8') as f:
            self.ini.write(f)
        

    # ─────────────────────────────────────────────────────────────
    # Recent Files
    # ─────────────────────────────────────────────────────────────
    def add_recent_file(self, path):
        if path in self.recent_files:
            self.recent_files.remove(path)
        self.recent_files.insert(0, path)
        self.recent_files = self.recent_files[:self.max_recent_files]
        self.update_recent_menu()
        self.save_ini()

    def update_recent_menu(self):
        self.recent_menu.clear()
        if not self.recent_files:
            empty = QAction(tr("empty"), self)
            empty.setEnabled(False)
            self.recent_menu.addAction(empty)
            return
        for path in self.recent_files:
            act = QAction(path, self)
            act.triggered.connect(lambda checked, p=path: self.open_recent_file(p))
            self.recent_menu.addAction(act)
        self.recent_menu.addSeparator()
        clear_action = QAction(tr("clear_recent_files"), self)
        clear_action.triggered.connect(self.clear_recent_files)
        self.recent_menu.addAction(clear_action)

    def open_recent_file(self, path):
        if not os.path.exists(path):
            QMessageBox.warning(self, tr("file_not_found"),
                                tr("file_not_found_msg", path=path))
            self.recent_files.remove(path)
            self.update_recent_menu()
            self.save_ini()
            return
        self.filepath = path
        self.languages = parse_translations_preserve_format(path)
        if not self.languages:
            QMessageBox.warning(self, tr("error"), tr("no_translations_found"))
            return
        self.refresh_tabs()
        self.add_recent_file(path)
        self._update_title()

    def clear_recent_files(self):
        reply = QMessageBox.question(
            self, tr("clear_recent_files"),
            tr("clear_recent_prompt"),
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.recent_files.clear()
            self.update_recent_menu()
            self.save_ini()

    # ─────────────────────────────────────────────────────────────
    # File operations
    # ─────────────────────────────────────────────────────────────
    def new_file(self):
        if self.languages:
            reply = QMessageBox.question(
                self, tr("close_current_file"),
                tr("close_current_file_prompt"),
                QMessageBox.Yes | QMessageBox.No
            )
            if reply != QMessageBox.Yes:
                return
        self.languages = OrderedDict()
        self.filepath = None
        en_lang = LanguageBlock("en")
        default_sec = TranslationSection("Default")
        en_lang.sections["Default"] = default_sec
        self.languages["en"] = en_lang
        self.refresh_tabs()
        self._update_title()

    def close_file(self):
        if not self.languages:
            return
        reply = QMessageBox.question(
            self, tr("close_file"),
            tr("close_file_prompt"),
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.languages = OrderedDict()
            self.filepath = None
            self.tabs.clear()
            self._update_title()

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self, tr("open"), "", "Python Files (*.py)"
        )
        if not path:
            return
        self.filepath = path
        self.languages = parse_translations_preserve_format(path)
        if not self.languages:
            QMessageBox.warning(self, tr("error"), tr("no_translations_found"))
            return
        self.refresh_tabs()
        self.add_recent_file(path)
        self._update_title()

    def save_file(self):
        if not self.languages:
            QMessageBox.warning(self, tr("no_data"), tr("no_translations_to_save"))
            return
        if not self.filepath:
            path, _ = QFileDialog.getSaveFileName(
                self, tr("save"), "translations.py", "Python Files (*.py)"
            )
            if not path:
                return
            self.filepath = path
        self.update_data_from_tabs()
        with open(self.filepath, "w", encoding="utf-8") as f:
            f.write(self.serialize())
        QMessageBox.information(self, tr("saved"), tr("file_saved_successfully"))
        self.add_recent_file(self.filepath)
        self._update_title()

    def update_data_from_tabs(self):
        for i in range(self.tabs.count()):
            tab = self.tabs.widget(i)
            if isinstance(tab, LanguageTab):
                pass

    def serialize(self):
        """Serialize languages to Python file format, preserving everything exactly."""
        lines = ["translations = {"]
        
        for lang in self.languages.values():
            lines.append(f'    "{lang.code}": {{')
            
            for sec in lang.sections.values():
                if sec.name != "Default":
                    lines.append(f"        # {sec.name}")
                
                for e in sec.entries.values():
                    value_expr = e.value
                    lines.append(f'        "{e.key}": {value_expr},')
                
                if sec.entries:
                    lines.append("")
            
            lines.append("    },")
        
        lines.append("}")
        return "\n".join(lines)

    

    # ─────────────────────────────────────────────────────────────
    # Tab management
    # ─────────────────────────────────────────────────────────────
    def refresh_tabs(self):
        self.tabs.clear()
        for code, lang_block in self.languages.items():
            self.tabs.addTab(LanguageTab(lang_block, main_window=self), lang_block.code)
        
    def refresh_language_order(self):
        if not self.languages or len(self.languages) < 2:
            return

        ref_lang_code = next(iter(self.languages))
        ref_lang = self.languages[ref_lang_code]

        ref_section_order = list(ref_lang.sections.keys())
        ref_key_order = {}
        for sec_name, sec in ref_lang.sections.items():
            ref_key_order[sec_name] = list(sec.entries.keys())

        for code, lang_block in self.languages.items():
            if code == ref_lang_code:
                continue

            new_sections = OrderedDict()
            for sec_name in ref_section_order:
                if sec_name in lang_block.sections:
                    old_sec = lang_block.sections[sec_name]
                    new_sec = TranslationSection(sec_name)
                    if sec_name in ref_key_order:
                        for key in ref_key_order[sec_name]:
                            if key in old_sec.entries:
                                new_sec.entries[key] = old_sec.entries[key]
                        for key, entry in old_sec.entries.items():
                            if key not in new_sec.entries:
                                new_sec.entries[key] = entry
                    else:
                        new_sec.entries = old_sec.entries
                    new_sections[sec_name] = new_sec
                else:
                    new_sections[sec_name] = TranslationSection(sec_name)

            for sec_name, sec in lang_block.sections.items():
                if sec_name not in new_sections:
                    new_sections[sec_name] = sec

            lang_block.sections = new_sections

        self.refresh_tabs()
        QMessageBox.information(self, tr("refresh"), tr("refresh_complete"))

    def refresh_languages(self):
        if not self.languages:
            QMessageBox.warning(self, tr("no_file"), tr("open_or_create_first"))
            return
        if len(self.languages) < 2:
            QMessageBox.information(self, tr("refresh"), tr("need_two_languages"))
            return

        ref_lang = next(iter(self.languages.values()))

        for lang_block in self.languages.values():
            if lang_block is ref_lang:
                continue

            new_sections = OrderedDict()
            for sec_name in ref_lang.sections:
                if sec_name in lang_block.sections:
                    ref_sec = ref_lang.sections[sec_name]
                    old_sec = lang_block.sections[sec_name]
                    new_entries = OrderedDict()
                    for key in ref_sec.entries:
                        if key in old_sec.entries:
                            new_entries[key] = old_sec.entries[key]
                    for key in old_sec.entries:
                        if key not in new_entries:
                            new_entries[key] = old_sec.entries[key]
                    old_sec.entries = new_entries
                    new_sections[sec_name] = old_sec
                else:
                    new_sections[sec_name] = TranslationSection(sec_name)

            for sec_name in lang_block.sections:
                if sec_name not in new_sections:
                    new_sections[sec_name] = lang_block.sections[sec_name]

            lang_block.sections = new_sections

        self.refresh_tabs()
        QMessageBox.information(self, tr("refresh"), tr("refresh_complete_msg"))
    

    def open_language_manager(self):
        if not self.languages:
            QMessageBox.warning(self, tr("no_file"), tr("open_or_create_first"))
            return

        existing_langs = list(self.languages.keys())

        clean_registry = OrderedDict(self.language_registry)
        for code in existing_langs:
            found = any(v == code for v in clean_registry.values())
            if not found:
                clean_registry[code] = code

        dlg = LanguageManagerDialog(clean_registry, existing_langs, self)
        if dlg.exec_():
            self.save_state()
            self.language_registry = dlg.get_registry()
            active = dlg.get_active_languages()

            for code in active:
                if code not in self.languages:
                    lang_block = LanguageBlock(code)
                    if self.languages:
                        first_lang = next(iter(self.languages.values()))
                        for sec_name in first_lang.sections.keys():
                            lang_block.sections[sec_name] = TranslationSection(sec_name)
                    else:
                        lang_block.sections["Default"] = TranslationSection("Default")
                    self.languages[code] = lang_block

            to_remove = [code for code in list(self.languages.keys()) if code not in active]
            for code in to_remove:
                has_data = any(len(sec.entries) > 0 for sec in self.languages[code].sections.values())
                if has_data:
                    reply = QMessageBox.question(
                        self,
                        tr("confirm_delete_language"),
                        tr("delete_language_prompt", language=code, code=code),
                        QMessageBox.Yes | QMessageBox.No
                    )
                    if reply != QMessageBox.Yes:
                        continue
                del self.languages[code]

            reordered = OrderedDict()
            for code in active:
                if code in self.languages:
                    reordered[code] = self.languages[code]
            for code in self.languages:
                if code not in reordered:
                    reordered[code] = self.languages[code]
            self.languages = reordered

            self.refresh_tabs()
            self.save_ini()
        
    # ─────────────────────────────────────────────────────────────
    # Sync Languages
    # ─────────────────────────────────────────────────────────────
    def sync_languages(self):
        if not self.languages:
            QMessageBox.warning(self, tr("no_file"), tr("open_or_create_first"))
            return

        if len(self.languages) < 2:
            QMessageBox.information(self, tr("sync_languages"), tr("need_two_languages"))
            return

        ref_lang = next(iter(self.languages.values()))
        missing_count = 0

        for lang in self.languages.values():
            if lang is ref_lang:
                continue
            for sec_name, ref_sec in ref_lang.sections.items():
                sec = lang.sections.get(sec_name)
                for key in ref_sec.entries:
                    if sec is None or key not in sec.entries:
                        missing_count += 1

        if missing_count == 0:
            QMessageBox.information(self, tr("sync_languages"), tr("no_missing_translations"))
            return

        msg = QMessageBox(self)
        msg.setWindowTitle(tr("sync_missing_title"))
        msg.setText(tr("sync_missing_text", count=missing_count) + "\n\nHow do you want to proceed?")

        btn_one = msg.addButton(tr("one_by_one"), QMessageBox.ActionRole)
        btn_all = msg.addButton(tr("accept_all"), QMessageBox.AcceptRole)
        btn_refuse = msg.addButton(tr("cancel"), QMessageBox.RejectRole)


        btn_one.setText("&" + btn_one.text())
        btn_all.setText("&" + btn_all.text())
        btn_refuse.setText("&" + btn_refuse.text())

        msg.exec_()
        clicked = msg.clickedButton()

        if clicked == btn_refuse:
            return

        added = 0

        for lang in self.languages.values():
            if lang is ref_lang:
                continue

            for sec_name, ref_sec in ref_lang.sections.items():
                if sec_name not in lang.sections:
                    lang.sections[sec_name] = TranslationSection(sec_name)

                sec = lang.sections[sec_name]

                for key, ref_entry in ref_sec.entries.items():
                    if key not in sec.entries:
                        try:
                            translated = self.translator.translate(
                                ref_entry.value,
                                src=ref_lang.code,
                                dest=lang.code
                            ).text
                        except Exception:
                            translated = f"[ERROR] {ref_entry.value}"
                            
                        time.sleep(0.5)

                        if clicked == btn_all:
                            sec.entries[key] = TranslationEntry(key, translated)
                            added += 1

                        elif clicked == btn_one:
                            dialog = MissingTranslationDialog(
                                key=key,
                                original_text=ref_entry.value,
                                translated_text=translated,
                                src_lang=ref_lang.code,
                                dest_lang=lang.code,
                                parent=self
                            )
                            
                            if dialog.exec_() == QDialog.Accepted:
                                final_translation = dialog.get_translation()
                                sec.entries[key] = TranslationEntry(key, final_translation)
                                added += 1

        if added > 0:
            self.save_state()

        self.refresh_tabs()
        QMessageBox.information(
            self, tr("sync_complete"),
            tr("sync_complete_msg", added=added)
        )
    

    # ─────────────────────────────────────────────────────────────
    # About
    # ─────────────────────────────────────────────────────────────
    def show_about(self):
        box = QMessageBox(self)
        box.setWindowTitle(tr("about"))
        box.setTextFormat(Qt.RichText)
        box.setTextInteractionFlags(Qt.TextBrowserInteraction)
        box.setText(
            f"<h2>{tr('app_name')}</h2>"
            f"<p><b>{tr('version_label')}:</b> {tr('version_value')}</p>"
            f"<p><b>{tr('author_label')}:</b> {tr('author_value')}</p>"
            f"<p><b>{tr('email_label')}:</b> {tr('email_value')}</p>"
            f"<p><b>{tr('license_label')}:</b> {tr('license_value')}</p>"
            f"<p>{tr('about_description')}</p>"
            f"<p><b>{tr('website_label')}:</b> "
            f"<a href='{tr('website_url')}'>{tr('website_url')}</a></p>"
            f"<hr>"
            f"<p style='color:gray;'>{tr('copyright_notice')}</p>"
        )
        box.exec_()    
# =========================
# Run
# =========================
if __name__ == "__main__":
    import os
    os.environ["QT_LOGGING_RULES"] = "qt.qpa.fonts=false"
    
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon("TranslaPy.svg"))
    app.setFont(QFont("Segoe UI", 10))
    app.setStyle("Fusion")
    win = MainWindow()
    win.show()
    win.showMaximized()
    sys.exit(app.exec_())