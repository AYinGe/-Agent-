from git import Repo
from config import REPO_PATH

class GitHubClient:
    def __init__(self):
        self.repo = Repo(REPO_PATH)

    def get_code_snippet(self, file_path: str, line_number: int, context=15):
        with open(f"{REPO_PATH}/{file_path}", "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
        start = max(0, line_number - context)
        end = min(len(lines), line_number + context)
        return "".join(lines[start:end])

    def create_ignore_pr(self, file_path: str, line_number: int):
        return f"Generated PR for false positive suppression at {file_path}:{line_number}"
