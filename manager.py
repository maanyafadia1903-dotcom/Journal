from typing import Generator, List, Optional, Set
from Advanced_PY.MyProjectAdvPy.decorators import log_call,timing
from Advanced_PY.MyProjectAdvPy.models import Entry
from Advanced_PY.MyProjectAdvPy.storage import load_entries, save_entries

FILEPATH = "journal.json" # if users dont give filepath use this
class JournalManager:
    def __init__(self, filepath: str = FILEPATH ):
        self.filepath = filepath
        self._entries:List[Entry] = load_entries(filepath) # "_" --> for making the variable is private. the ":List[Entry]"--> variable has list of only Entry and load_entries is func that converts json to py objs  
        self._next_id : int = max((e.id for e in self._entries),default = 0) +1 

    def _save(self):
        save_entries(self.filepath,self._entries)
        
    @log_call

    def add_entry(self,text:str, mood: str, tags: List[str]) -> Entry:
        entry = Entry(id = self._next_id,text = text, mood = mood, tags = tags)
        self._next_id += 1
        self._entries.append(entry)
        self._save()
        return entry # taki timestamp word count jode we can return
    def get_all(self) -> List[Entry]:
        return self._entries
    
    @log_call # seperate func mate seperate decorators
    def search(self,keyword : str) -> List[Entry]:
        keyword = keyword.lower()
        return [e for e in self._entries if keyword in e.text.lower() or keyword in [t.lower() for t in e.tags]]
    
    @log_call
    def filter_by_mood(self,mood:str)->List[Entry]:
        mood = mood.lower()
        return [e for e in self._entries if e.mood.lower()== mood]
    
    # so ahiya decorator log nathi lagyu and we have not wrapped it by decorator bcz not so imp function for which we need a readable history to find the error and debug(work of decorator) as everytime jornal is opened it is going to ri=un creating a "noise" if we wrap with decorator
    def get_tags(self) -> Set[str] : # set to give only unique tags
        unique_tag = set()
        for e in self._entries:
            for tag in e.tags:
                unique_tag.add(tag)
        return unique_tag
    
    def get_recent(self,n:int) -> Generator[Entry,None,None]: # yield an entry obj sending none to generator and returns none can use Iterator[Entry] instead of writing none twice in generator ... to import Iterator from typing
        for entry in self._entries[-n:]:
            yield entry
    
    @timing
    def filter_entries(self,**criteria) -> List[Entry]: 
        """general filter can have: mood = , tag =, keyword=criteria. """
        results = list(self._entries)
        if "mood" in criteria: # so dict banse of criteria and checking k criteria mood che tag che etc...
            results = [e for e in results if e.mood.lower()== criteria["mood"].lower()] # criteria dict has the mood that is currently searched...and checking if such mood exists in the entries
        if "tag" in criteria:
            results = [e for e in results if criteria["tag"] in e.tags] # tags is a list of strings in Entry so we have to compare a string and not the whole list of tags with criteria so cant use like moods
        if "keyword" in criteria:
            results = [e for e in results if criteria["keyword"].lower() in e.text.lower()] # to get a word in the text or letter or letters from a word
        return results
    def undo_last(self) -> Optional[Entry]:
        """Remove and return the last entry (undo support)."""
        if self._entries:
            removed = self._entries.pop()
            self._save()
            return removed
        return None
    
    def __len__(self):
        return len(self._entries)