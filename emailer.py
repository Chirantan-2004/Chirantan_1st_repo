from datetime import date

def write_email(purpose: str, to_name: str = "Hiring Manager", from_name: str = "Candidate") -> str:
    subject = f"{purpose.title()} — Application from {from_name}"
    body = f"""
Subject: {subject}

Dear {to_name},

I hope you're doing well. I'm reaching out regarding {purpose}. With relevant skills and experience, I believe I can contribute meaningfully to your team.

Could we schedule a short call to discuss this further?

Best regards,
{from_name}
{date.today().isoformat()}
"""
    return body.strip()
