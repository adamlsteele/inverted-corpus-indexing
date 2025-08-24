from app.core.Indexing import Indexing
import pytest

indexing = Indexing(file_path='data/test.csv')

def test_building_index():
    try:
        indexing.build_index()
    except Exception as e:
        pytest.fail(f"Indexing failed: {e}")

    assert indexing is not None
    assert isinstance(indexing, Indexing)

def test_get_actual_word_index():
    result:list[tuple[int, str]] = indexing.get('actual', 'the')
    assert result is not None
    assert isinstance(result, list)
    assert isinstance(result[0][0], int) # Checks that it matches the given type
    assert isinstance(result[0][1], str)
    assert len(result) == 18 # Test CSV contains 18 hits

def test_get_semantic_group():
    result:list[tuple[int, str]] = indexing.get('NOUN', None)
    assert result is not None
    print(result)
    assert isinstance(result, list)
    assert isinstance(result[0][0], int) # Checks that it matches the given type
    assert isinstance(result[0][1], str)
    assert len(result) == 83 # Test CSV contains 83 hits

def test_get_specific_pos():
    result:list[tuple[int, str]] = indexing.get('NOUN', 'electron')
    assert result is not None
    assert isinstance(result, list)
    assert isinstance(result[0][0], int) # Checks that it matches the given type
    assert isinstance(result[0][1], str)
    assert len(result) == 2 # Test CSV contains 2 hits

def test_get_group():
    result:list[tuple[int, str]] = indexing.get('TECHNOLOGY', None)
    assert result is not None
    assert isinstance(result, list)
    assert isinstance(result[0][0], int) # Checks that it matches the given type
    assert isinstance(result[0][1], str)
    assert len(result) == 6 # Test CSV contains 6 hits