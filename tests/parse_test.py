from app.query.Parse import parse_query
from app.models.Models import Query, POSTag, SemanticGroup

def test_parse_or_pos_query():
    assert parse_query(["NOUN", "OR ADVERB"]) == [
        Query(type=POSTag.NOUN, value=None, or_clause=False),
        Query(type=POSTag.ADVERB, value=None, or_clause=True)
    ]

def test_headword_query():
    assert parse_query(["go HEADWORD"]) == [
        Query(type='lemma', value='go', or_clause=False)
    ]

def test_specific_pos_query():
    assert parse_query(["walk VERB"]) == [
        Query(type=POSTag.VERB, value='walk', or_clause=False)
    ]

def test_specific_pos_or_query():
    assert parse_query(["walk VERB", "OR run VERB"]) == [
        Query(type=POSTag.VERB, value='walk', or_clause=False),
        Query(type=POSTag.VERB, value='run', or_clause=True)
    ]

def test_semantic_or_query():
    assert parse_query(["MEDIA", "OR TECHNOLOGY"]) == [
        Query(type=SemanticGroup.MEDIA, value=None, or_clause=False),
        Query(type=SemanticGroup.TECHNOLOGY, value=None, or_clause=True)
    ]

def test_invalid_query():
    print(parse_query(["INVALID", "OR QUERY"]))
    assert parse_query(["INVALID", "OR QUERY"]) == False

def test_actual_query():
    assert parse_query(["walk", "OR run"]) == [
        Query(type='actual', value='walk', or_clause=False),
        Query(type='actual', value='run', or_clause=True)
    ]