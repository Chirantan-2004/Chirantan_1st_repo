from typing import List, Dict

ROLE_LIBRARY: Dict[str, List[str]] = {
    "Data Analyst": ["Python", "Pandas", "SQL", "Statistics", "Excel", "Tableau"],
    "ML Engineer": ["Python", "NumPy", "Pandas", "scikit-learn", "TensorFlow/PyTorch", "MLOps"],
    "Backend Engineer": ["Python", "FastAPI/Django", "PostgreSQL", "Redis", "Docker", "CI/CD"],
}

def compare(user_skills: List[str], target_role: str) -> Dict[str, List[str]]:
    target = [s.lower() for s in ROLE_LIBRARY.get(target_role, [])]
    have = sorted({s for s in user_skills if s.lower() in target}, key=str.lower)
    need = sorted({s for s in target if s not in [x.lower() for x in user_skills]}, key=str.lower)
    return {"have": have, "need": need}
