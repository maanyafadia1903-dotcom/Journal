import threading
import multiprocessing
from typing import List
from Advanced_PY.MyProjectAdvPy.models import Entry
from Advanced_PY.MyProjectAdvPy.analyser import Analyser

def export_to_file(entries: List[Entry], filepath:str) -> None:
    """Exports/writes a nicely formated text i.e human readable"""
    with open(filepath,"w") as f:
        f.write("-" *50 +"\n")
        f.write ("\nMY JOURNAL - EXPORTED\n")

        for entry in entries:
            f.write(f"Entry #{entry.id}  —  {entry.timestamp}\n")
            f.write(f"Mood : {entry.mood}\n")
            f.write(f"Tags : {', '.join(entry.tags) if entry.tags else 'none'}\n")
            f.write(f"Words: {entry.word_count}\n")
        
        f.write(f"\nTotal entries: {len(entries)}\n")

def export_in_bg(entries : List[Entry],filepath:str) -> None:
        """Runs export_to_file in a separate thread so the app doesn't freeze."""
        def task():
             export_to_file(entries,filepath)
        thread = threading.Thread(target=task, daemon = True) # threading.Thread() --> py single thread hoy so to get another thread.. daemon = True --> if main prog ma user exit kare to program close thava dese stopping this bg work then and there  task and not task() as if latter then main ma j run thyi jase
        thread.start()          

def _analyze_chunk(chunk: List[Entry]) -> dict:
    """Analyze a chunk of entries — used by multiprocessing."""
    analyser = Analyser(chunk)
    return {
        "count": len(chunk),
        "avg_words": analyser.average_word_count(),
        "mood_summary": analyser.mood_summary(),
    }
