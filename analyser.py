import itertools
from collections import Counter
from typing import List, Dict, Optional
from Advanced_PY.MyProjectAdvPy.models import Entry

STOP_WORDS = {"the", "and", "is", "a", "an", "in", "on", "at", "to", "of", "i", "it",
              "was", "for", "my", "but", "with", "that", "this", "be", "me", "so", "are"} # connecting words to aeni freq bav high so not to look that
class Analyser:
    def __init__(self, entries: List[Entry]):
        self.entries = entries

    def word_frequency(self) -> Dict[str,int]:
        """Returns the top 10 most common words across all entries, excluding stop words."""
        all_words = list(itertools.chain.from_iterable(e.text.lower().split() for e in self.entries)) # so aa itertools.chain.... acess 1 item at a time and convert to 1d list so making it memory efficient than loops
        filtered = [w.strip(".,!?;:\"()") for w in all_words if w not in STOP_WORDS and len(w) > 2] 
        return dict(Counter(filtered).most_common(10))
    
    def mood_summary(self) -> Dict[str,int]:
        """"Returns a count of how many entries there are for each mood."""
        return dict(Counter(e.mood.lower() for e in self.entries))
    
    def average_word_count(self) -> float:
        """Returns the average words per entry."""
        if not self.entries: # so this is the middleman between self._entries(private variable) and user
            return 0.00
        return sum(e.word_count for e in self.entries)/len(self.entries)
    
    def longest_entry(self) -> Optional[Entry]:
        """Returns the entry with the most words, or None if there are no entries."""
        if not self.entries:
            return None
        longest_entry = None
        highest_word_count = 0
        for e in self.entries:
            if e.word_count > highest_word_count:
                longest_entry = e
                highest_word_count = e.word_count
        return longest_entry
    
    def display(self):
        print("----Journal Statistics----")

        print(f"\n Total entries: {len(self.entries)}")
        print(f"\n Average word count : {self.average_word_count():.1f} words/entry")
        print(f"\n Mood Summary:")
        for mood,count in sorted(self.mood_summary().items(),key = lambda x: -x[1]) :# so it is sorting with value i.e "value" of dict as index 0 is key and 1 is value and minus means ascending
            print(f"  {mood.capitalize()}: {count} entries")
        
        print(f"\n Top 10 Words:")
        for word, count in self.word_frequency().items():
            print(f"  {word}: {count} occurrences")
        
        longest = self.longest_entry()
        if longest:
            print(f"\n  Longest Entry  : #{longest.id} ({longest.word_count} words)")
            preview = longest.text[:60] + ("..." if len(longest.text) > 60 else "")
            print(f" {preview}")

        else:
            print("\n No entries to analyze.")