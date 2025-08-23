from typing import Dict, List, Tuple
import re

ROLE_SKILLS = {
    "data_analyst": {"python", "sql", "excel", "tableau", "pandas", "statistics"},
    "ml_engineer": {"python", "pytorch", "tensorflow", "ml", "numpy", "scikit-learn", "mle"},
    "backend_engineer": {"python", "django", "flask", "fastapi", "postgresql", "redis", "docker"},
    "frontend_engineer": {"javascript", "react", "css", "html", "typescript", "vite"},
}

def extract_keywords(text: str) -> List[str]:
    tokens = re.findall(r"[A-Za-z+#.]+", text.lower())
    return [t for t in tokens if len(t) > 2]

def score_resume(text: str) -> Dict[str, float]:
    tokens = set(extract_keywords(text))
    scores = {}
    for role, skills in ROLE_SKILLS.items():
        overlap = len(tokens & skills)
        scores[role] = round(100 * overlap / max(1, len(skills)), 1)
    return dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))

def gap_for_role(text: str, role: str) -> Tuple[List[str], List[str]]:
    tokens = set(extract_keywords(text))
    target = ROLE_SKILLS.get(role, set())
    have = sorted(tokens & target)
    need = sorted(target - tokens)
    return have, need
