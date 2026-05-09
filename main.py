import copy
import logging
import os
import sys


logging.basicConfig(
    filename="journal.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

from Advanced_PY.MyProjectAdvPy.manager import JournalManager
from Advanced_PY.MyProjectAdvPy.analyser import Analyser
from Advanced_PY.MyProjectAdvPy.exporter import export_in_bg
from Advanced_PY.MyProjectAdvPy.prompts import prompt_generator

JOURNAL_FILE = "journal.json"
EXPORT_FILE = "journal_export.txt"

manager = JournalManager(JOURNAL_FILE)
_prompt_gen = prompt_generator()
_undo_snapshot = None 

def main() -> int:
    global _undo_snapshot

    print("═" * 50)
    print("  PERSONAL JOURNAL")
    print("═" * 50)
    print(f"  {len(manager)} entries loaded")
    print("─" * 50)

    while True:
        print("\n  1. Add new entry")
        print("  2. List all entries")
        print("  3. Search entries")
        print("  4. Filter by mood")
        print("  5. Show statistics")
        print("  6. Export to file (background)")
        print("  7. Writing prompt")
        print("  8. Undo last entry")
        print("  9. View recent entries")
        print("  0. Exit")
        print("─" * 50)

        try:
            choice = input("  Choose an option: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\n  Goodbye!")
            return 0

        if choice == "0":
            print("\n  Goodbye!")
            return 0

        elif choice == "1":
            print("\n  NEW ENTRY")
            print("─" * 50)
            text = input("  Write your entry:\n  > ").strip()
            if text:
                mood = input("  Mood (e.g. happy, tired, focused): ").strip() or "neutral"
                tags_input = input("  Tags (comma-separated, or leave blank): ").strip()
                tags = [t.strip() for t in tags_input.split(",") if t.strip()] if tags_input else []
                
                _undo_snapshot = copy.deepcopy(manager.get_all())
                
                entry = manager.add_entry(text, mood, tags)
                print(f"\n  Entry #{entry.id} saved! ({entry.word_count} words)")
                logging.info(f"New entry added: id={entry.id}, mood={mood}, tags={tags}")
            else:
                print("  Entry cannot be empty.")

        elif choice == "2":
            entries = manager.get_all()
            if not entries:
                print("\n  No entries yet.")
            else:
                print(f"\n  ALL ENTRIES ({len(entries)} total)")
                print("─" * 50)
                for e in entries:
                    print(e)

        elif choice == "3":
            keyword = input("\n  Search keyword or tag: ").strip()
            if keyword:
                results = manager.search(keyword)
                print(f"\n  Found {len(results)} result(s) for '{keyword}':")
                print("─" * 50)
                for e in results:
                    print(e)
            else:
                print("  Please enter a keyword.")

        elif choice == "4":
            mood = input("\n Filter by mood: ").strip()
            if mood:
                results = manager.filter_by_mood(mood)
                print(f"\n  Found {len(results)} '{mood}' entries:")
                print("─" * 50)
                for e in results:
                    print(e)

        elif choice == "5":
            entries = manager.get_all()
            if entries:
                analyser = Analyser(entries)
                analyser.display()
            else:
                print("\n  No entries to analyze.")

        elif choice == "6":
            entries = manager.get_all()
            if entries:
                export_in_bg(entries, EXPORT_FILE)
            else:
                print("\n  Nothing to export.")

        elif choice == "7":
            prompt = next(_prompt_gen)
            print(f"\n  Writing Prompt:\n")
            print(f"  \"{prompt}\"")

        elif choice == "8":
            removed = manager.undo_last()
            if removed:
                print(f"\n  Removed entry #{removed.id}: \"{removed.text[:40]}...\"")
                logging.info(f"Undo: removed entry id={removed.id}")
            else:
                print("\n No entries to undo.")

        elif choice == "9":
            try:
                n = int(input("\n  How many recent entries? ").strip())
                print(f"\n  LAST {n} ENTRIES")
                print("─" * 50)
                for e in manager.get_recent(n):
                    print(e)
            except ValueError:
                print(" Please enter a number.")

        else:
            print(" Invalid option. Please choose 0-9.")

if __name__ == "__main__":
    sys.exit(main())