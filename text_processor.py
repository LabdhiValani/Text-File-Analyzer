import re
import string
from collections import Counter


class TextAnalyzer:
    """Class to clean text, analyze words, and extract email IDs."""

    def __init__(self, text):
        if not text or not text.strip():
            raise ValueError("Error: The file is empty. Please provide a file with text.")
        self.raw_text = text
        self.email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
        self.cleaned_words = self._clean_and_split_words()

    def _clean_and_split_words(self):
        """Removes email IDs, converts to lowercase, and strips punctuation."""
        # 1. Remove email IDs before splitting into words
        text_no_emails = re.sub(self.email_pattern, " ", self.raw_text)
        # 2. Convert to lowercase
        text_lower = text_no_emails.lower()
        # 3. Split and strip punctuation around each word
        words = []
        for token in text_lower.split():
            clean_word = token.strip(string.punctuation)
            if clean_word:
                words.append(clean_word)
        return words

    def get_statistics(self):
        """Returns line count, word count, and character count (including spaces & newlines)."""
        lines = len(self.raw_text.splitlines())
        words = len(self.cleaned_words)
        characters = len(self.raw_text)
        return lines, words, characters

    def get_unique_words(self):
        """Returns a sorted list of unique words in alphabetical order."""
        return sorted(list(set(self.cleaned_words)))

    def get_word_frequencies(self):
        """Returns a dictionary of all word counts and the top 5 most frequent words."""
        counts = Counter(self.cleaned_words)
        freq_dict = dict(sorted(counts.items()))
        top_five = counts.most_common(5)
        return freq_dict, top_five

    def search_word(self, target_word):
        """Searches for a word (case-insensitive) and returns its occurrence count."""
        clean_target = target_word.strip().lower().strip(string.punctuation)
        return clean_target, self.cleaned_words.count(clean_target)

    def extract_emails(self):
        """Extracts all email IDs using a regular expression."""
        return re.findall(self.email_pattern, self.raw_text)