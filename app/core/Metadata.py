class Metadata:
    def __init__(self):
        self.count = 0
        self.texts = {}

    def load(self, file_path: str):
        print("[Metadata] Loading metadata from file    ")
        with open(file_path, "r") as f:
            for line in f:
                split = line.strip().split('\t')
                self.texts[split[0]] = split[1:]
        print(f"[Metadata] Loaded metadata for {len(self.texts)} texts")