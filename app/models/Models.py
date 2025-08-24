from pydantic import BaseModel
from typing import Literal
from enum import Enum

# Supported semantic groups
class SemanticGroup(Enum):
    PEOPLE = 'people'
    MALE = 'male'
    FEMALE = 'female'
    SUPERNATURAL = 'supernatural'
    EMOTION = 'emotion'
    TIME = 'time'
    PLANET = 'planet'
    COLOUR = 'colour'
    BODY = 'body'
    TECHNOLOGY = 'technology'
    MEDIA = 'media'

# Supported POS tags
class POSTag(Enum):
    NOUN = 'noun'
    VERB = 'verb'
    ADJECTIVE = 'adjective'
    ADVERB = 'adverb'

# Queries will parse to a list of Query objects
class Query(BaseModel):
    type: POSTag | SemanticGroup | Literal['actual', 'lemma'] # Type of search to conduct determines the index that will be chosen
    value: str | None # Value to search for or in other words what will be accessed in the chosen index
    or_clause: bool # Indicates if this query is part of an OR clause

class Filter(BaseModel):
    field: str
    value: str