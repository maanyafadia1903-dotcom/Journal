from dataclasses import dataclass, field
from datetime import datetime
from typing import List

@dataclass
class Entry:
    id : int
    text : str
    mood : str
    tags : List[str]
    timestamp : str = field(default_factory = lambda : datetime.now().strftime("%Y-%m-%d %H:%M:%S")) # lambda allows the function to run later so that timestamp is created when the object is created so each object has a seperate timestamp and not the timestamp of the class creation time
    word_count : int = field(init = False) # so this field will not be passed during object creation but will be calculated later in post init method

    def __post_init__(self): # we make this as the wordcount has to be determined from text
        self.word_count = len(self.text.split()) # so it counts the number of words in the text by splitting the text into words jya jya space aave tyare split and store in list and calc its length

    def to_dict(self) -> dict:
        return {
            "id" : self.id,
            "text" : self.text,
            "mood" : self.mood,
            "tags" : self.tags,
            "timestamp" : self.timestamp,
            "word_count" : self.word_count
        }
    @classmethod
    def from_dict(cls,data: dict) -> "Entry": # cls refer to the class(Entry) and we put this arrow and dict or entry to say that this goes to that we can skip the arrow part
        entry = cls(
            id = data["id"],
            text = data["text"],
            mood = data["mood"],
            tags = data["tags"],
            timestamp = data["timestamp"]
           )
        entry.word_count = data.get("word_count", len(data["text"].split()))  # so if word count is not present in the data then it will calculate it from the text
        return entry
    
    def __str__(self):
        tags_str = ','.join(self.tags) if self.tags else "none"
        return f"[#{self.id}] {self.timestamp}\n  Mood: {self.mood} | Tags: {tags_str} | Words: {self.word_count}\n  {self.text}\n"