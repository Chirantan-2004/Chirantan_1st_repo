import random
QUESTION_BANK = {
    "general": [
        "Tell me about yourself.",
        "Describe a challenging project and how you handled it.",
        "What are your strengths and weaknesses?",
    ],
    "python": [
        "Explain list vs tuple in Python.",
        "What is a virtual environment and why use it?",
        "How does list comprehension work?",
    ],
    "ml": [
        "Bias vs variance — explain with examples.",
        "How do you handle class imbalance?",
        "What is cross-validation and why is it used?",
    ],
}

def next_question(topic: str) -> str:
    topic = topic if topic in QUESTION_BANK else "general"
    return random.choice(QUESTION_BANK[topic])

def evaluate_answer(answer: str) -> str:
    if len(answer.split()) < 30:
        return "Your answer is concise; try adding structure: Context → Action → Result, and examples."
    return "Good depth. Consider quantifying impact and mentioning tools/metrics."
