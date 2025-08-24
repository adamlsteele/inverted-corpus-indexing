foo = 0

class WordsLoader:
    """
    Class to load words from a specified file and keep in a 2D list.
    """

    def __init__(self):
        self.count = 0

    def load(self, file_path: str) -> list[list[str]]:
        words = []

        print(f"[WordsLoader] Loading words from {file_path}")
        with open(file_path, 'r', encoding='utf-8') as file:
            word = file.readline().strip()
            while word:
                self.count += 1
                words.append(word.split('|'))
                word = file.readline().strip()
                if self.count % 1000000 == 0:
                    print(f"[WordsLoader] Loaded {self.count} words")
        print(f"[WordsLoader] Finished loading {self.count} words")
        return words