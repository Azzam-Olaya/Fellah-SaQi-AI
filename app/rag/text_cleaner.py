
import re


class TextCleaner:

    def clean(self, text):

        # Remove invisible characters
        text = text.replace("\x00", "")

        # Normalize spaces and tabs
        text = re.sub(r"[ \t]+", " ", text)

        # Normalize line breaks
        text = re.sub(r"\n\s*\n+", "\n\n", text)

        # Remove spaces at the beginning and end
        text = text.strip()

        return text

    def is_empty(self, text):
        return not text.strip()
