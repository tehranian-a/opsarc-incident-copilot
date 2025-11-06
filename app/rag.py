from pathlib import Path
from typing import List, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class RunbookIndex:
    def __init__(self, runbooks_dir: str = "data/runbooks"):
        self.dir = Path(runbooks_dir)
        self.paths: List[Path] = []
        self.docs: List[str] = []
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = None

    def load(self) -> int:
        self.paths, self.docs = [], []
        for p in sorted(self.dir.glob("**/*")):
            if p.suffix.lower() in {".md", ".txt", ".yaml", ".yml"} and p.is_file():
                self.paths.append(p)
                self.docs.append(p.read_text(encoding="utf-8", errors="ignore"))
        if not self.docs:
            self.matrix = None
            return 0
        self.matrix = self.vectorizer.fit_transform(self.docs)
        return len(self.docs)

    def search(self, query: str, k: int = 3) -> List[Tuple[Path, float, str]]:
        if not self.docs:
            return []
        q_vec = self.vectorizer.transform([query])
        sims = cosine_similarity(q_vec, self.matrix).flatten()
        top_idx = sims.argsort()[::-1][:k]
        results = []
        for i in top_idx:
            results.append((self.paths[i], float(sims[i]), self.docs[i]))
        return results


def extract_action_plan(text: str, max_steps: int = 8) -> List[str]:
    """Very simple heuristic: pull lines that look like steps."""
    plan: List[str] = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        if s[:2].isdigit() or s.startswith(('-', '*')) or s.lower().startswith("step "):
            s = s.lstrip("-*# ").strip()
            plan.append(s)
        if len(plan) >= max_steps:
            break
    if not plan:
        head = text.splitlines()[:max_steps]
        plan = [h.strip() for h in head if h.strip()]
    return plan
