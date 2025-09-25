from .WordsLoader import WordsLoader
from app.models.Models import SemanticGroup, POSTag

class Indexing:
    def __init__(self, file_path):
        self.file_path = file_path
        self.actual_word_index = {}
        self.lemma_word_index = {}
        self.part_of_speech_index = {}
        self.part_of_speech_all = {}
        self.semantic_group_index = {}
        self.count = 0
        self.words = {}

    def build_index(self):
        self.words = WordsLoader().load(self.file_path)
        for i, word_entry in enumerate(self.words):
            if not word_entry or len(word_entry) < 6:
                continue

            actualWord = word_entry[4].lower()      
            lemmaWord = word_entry[3].lower()
            partOfSpeech = word_entry[1].lower()
            semanticGroup = word_entry[0].lower()

            text = word_entry[5]

            if actualWord not in self.actual_word_index:
                self.actual_word_index[actualWord] = []
            self.actual_word_index[actualWord].append([i, text])

            if lemmaWord not in self.lemma_word_index:
                self.lemma_word_index[lemmaWord] = []
            self.lemma_word_index[lemmaWord].append([i, text])

            if partOfSpeech not in self.part_of_speech_index:
                self.part_of_speech_index[partOfSpeech] = {}
                self.part_of_speech_all[partOfSpeech] = []
            if actualWord not in self.part_of_speech_index[partOfSpeech]:
                self.part_of_speech_index[partOfSpeech][actualWord] = []
            self.part_of_speech_index[partOfSpeech][actualWord].append([i, text])
            self.part_of_speech_all[partOfSpeech].append([i, text])

            if semanticGroup not in self.semantic_group_index:
                self.semantic_group_index[semanticGroup] = []
            self.semantic_group_index[semanticGroup].append([i, text])

            if i % 1000000 == 0:
                print(f"[Indexing] Processed {i} words")

        self.count = i

    # Returns the matches for a given index and search term
    def get(self, index_name:str, search_term: str) -> list[tuple[int, str]]:
        index = None

        if hasattr(index_name, 'value'):
            index_key = index_name.value.lower()
        else:
            index_key = index_name.lower()

        if index_name == 'actual':
            index = self.actual_word_index
        elif index_name == 'lemma':
            index = self.lemma_word_index
        elif index_key in self.part_of_speech_index:
            if search_term == None:
                index = self.part_of_speech_all[index_key]
            else:
                index = self.part_of_speech_index[index_key]
        elif index_key in self.semantic_group_index:
            index = self.semantic_group_index[index_key]

        if index is None:
            return []

        # User may only search for a generic category like PEOPLE
        if search_term is not None:
            return index.get(search_term, [])
        else:
            return index
        
    def get_total_words(self) -> int:
        return self.count
