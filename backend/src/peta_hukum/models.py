from enum import StrEnum 
from pydantic import BaseModel 

class EvidenceStrength(StrEnum):
    STRONG = "strong"
    MODERATE = "moderate"
    INSUFFICIENT = "insufficient"

class Source(BaseModel):
    title: str 
    url: str 
    is_official: bool 

class Section(BaseModel):
    title: str 
    content: str 
    strength: EvidenceStrength 
    sources: list[Source]

class Answer(BaseModel):
    summary: str 
    sections: list[Section]
    not_found: list[str]

