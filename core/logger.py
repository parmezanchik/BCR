from datetime import datetime

class Logger:
    def __init__(self, to_file: bool = False, file_path: str = "game.log"):
        self.to_file = to_file
        self.file_path = file_path

    def log(self, msg: str):
        line = f"[{datetime.now().strftime('%H:%M:%S')}] {msg}"
        print(line)
        if self.to_file:
            with open(self.file_path, "a", encoding="utf-8") as f:
                f.write(line + "\n")