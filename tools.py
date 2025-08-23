def mind_map_bullets(topic: str) -> list[str]:
    core = [f"{topic} — Overview", "Key Concepts", "Tools/Tech", "Projects", "Resources"]
    return core

def brainstorm_prompts(seed: str) -> list[str]:
    return [
        f"How might we use {seed} to help first-year students?",
        f"What if {seed} was fully automated—what new risks appear?",
        f"List 5 crazy ideas combining {seed} with education.",
    ]
