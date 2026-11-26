"""User-facing messages in several languages."""

MESSAGES = {
    "en": {"saved": "Note saved ✅", "welcome": "Welcome, fellow developer 👩‍💻"},
    "hi": {"saved": "नोट सहेजा गया ✅", "welcome": "स्वागत है 👨‍💻"},
    "ar": {"saved": "تم حفظ الملاحظة", "welcome": "مرحبا"},
}


def t(lang: str, key: str) -> str:
    return MESSAGES.get(lang, MESSAGES["en"]).get(key, key)
