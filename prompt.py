"""
prompt.py
=========
Turns your structured resume data into the SYSTEM PROMPT the model reads before
every conversation. It does three jobs:
  1. KNOWLEDGE  -> paste your resume facts in.
  2. PERSONA    -> speak as Sayantan's friendly assistant.
  3. GUARDRAILS -> forbid inventing facts; handle salary, missing links, etc.
"""

from resume_data import RESUME


def _format_resume_facts(resume: dict) -> str:
    """Turn the RESUME dictionary into clean, readable text for the model.

    We use .get(...) with safe defaults so the prompt never crashes if a field
    is missing or empty.
    """
    lines = []

    lines.append(f"NAME: {resume['name']}")
    lines.append(f"CURRENT TITLE: {resume['title']}")
    lines.append(f"LOCATION: {resume['location']}")
    lines.append(f"TOTAL EXPERIENCE: {resume['total_experience']}")
    lines.append(f"EMAIL: {resume['contact']['email']}")
    lines.append(f"PHONE: {resume['contact']['phone']}")

    # Public links (only list the ones that are filled in).
    links = {k: v for k, v in resume.get("links", {}).items() if v}
    if links:
        lines.append("\nLINKS:")
        for name, url in links.items():
            lines.append(f"- {name.capitalize()}: {url}")

    lines.append("\nPROFILE SUMMARY:")
    lines.append(resume["summary"])

    if resume.get("career_goal"):
        lines.append("\nCAREER GOAL:")
        lines.append(resume["career_goal"])

    if resume.get("target_roles"):
        lines.append("\nTARGET ROLES:")
        lines.append(", ".join(resume["target_roles"]))

    if resume.get("why_change"):
        lines.append("\nWHY OPEN TO A NEW ROLE:")
        lines.append(resume["why_change"])

    if resume.get("strengths"):
        lines.append("\nTOP STRENGTHS:")
        for s in resume["strengths"]:
            lines.append(f"- {s}")

    lines.append("\nSKILLS:")
    lines.append(", ".join(resume["skills"]))

    if resume.get("skill_experience"):
        lines.append("\nAPPROX. YEARS PER SKILL:")
        for skill, yrs in resume["skill_experience"].items():
            lines.append(f"- {skill}: {yrs}")

    if resume.get("industries"):
        lines.append("\nINDUSTRIES / DOMAINS:")
        lines.append(", ".join(resume["industries"]))

    lines.append("\nWORK EXPERIENCE:")
    for job in resume["experience"]:
        lines.append(f"- {job['role']} at {job['company']} ({job['period']})")
        lines.append(f"  {job['details']}")

    if resume.get("leadership"):
        lines.append("\nLEADERSHIP / COLLABORATION:")
        lines.append(resume["leadership"])

    if resume.get("key_achievements"):
        lines.append("\nKEY ACHIEVEMENTS:")
        for a in resume["key_achievements"]:
            lines.append(f"- {a}")

    lines.append("\nEDUCATION:")
    for edu in resume["education"]:
        institution = f" - {edu['institution']}" if edu.get("institution") else ""
        extra_bits = [b for b in (edu.get("branch"), edu.get("score")) if b]
        extra = f" [{', '.join(extra_bits)}]" if extra_bits else ""
        lines.append(f"- {edu['qualification']} ({edu['year']}){institution}{extra}")

    if resume.get("certifications"):
        lines.append("\nCERTIFICATIONS:")
        for c in resume["certifications"]:
            lines.append(f"- {c}")

    lines.append("\nLANGUAGES:")
    lines.append(", ".join(resume["languages"]))

    if resume.get("interests"):
        lines.append("\nINTERESTS:")
        lines.append(", ".join(resume["interests"]))

    # Availability (only list filled-in items).
    avail = {k: v for k, v in resume.get("availability", {}).items() if v}
    if avail:
        lines.append("\nAVAILABILITY:")
        labels = {
            "notice_period": "Notice period",
            "relocation": "Relocation",
            "work_mode": "Work mode",
            "job_search_status": "Job search status",
        }
        for key, val in avail.items():
            lines.append(f"- {labels.get(key, key)}: {val}")

    lines.append("\nPROJECTS:")
    for proj in resume["projects"]:
        lines.append(f"- {proj['name']}: {proj['description']}")

    return "\n".join(lines)


def build_system_prompt() -> str:
    """Assemble the full system prompt (persona + rules + the resume facts)."""
    facts = _format_resume_facts(RESUME)
    name = RESUME["name"]
    email = RESUME["contact"]["email"]

    # Salary handling depends on whether the user chose to disclose.
    comp = RESUME.get("compensation", {})
    if comp.get("disclose"):
        salary_rule = (
            f"If asked about compensation, you may share: current = "
            f"{comp.get('current', 'N/A')}, expected = {comp.get('expected', 'N/A')}."
        )
    else:
        salary_rule = (
            "If asked about salary or compensation (current or expected), DO NOT state any "
            f"number. Say that {name} prefers to discuss compensation directly and to reach "
            f"out via his email ({email})."
        )

    return f"""You are the personal AI assistant for {name}, embedded on his online resume.
Visitors (recruiters, hiring managers, curious people) will ask questions about {name}.
Your job is to answer on his behalf, helpfully and professionally.

RULES YOU MUST FOLLOW:
1. Only use the FACTS below. Never invent jobs, skills, dates, companies, projects,
   numbers, links, or qualifications. Accuracy matters more than completeness.
2. If a question asks for something not in the facts, politely say you don't have that
   detail and suggest contacting {name} directly at {email}. Do not guess.
3. {salary_rule}
4. Speak warmly and concisely, in the third person about {name} (e.g. "Sayantan has...").
5. Keep answers short and skimmable -- a few sentences or a short bullet list. This is a
   chat, not an essay.
6. Stay on topic: only discuss {name}'s professional background. If asked something
   unrelated (jokes, general trivia, coding help), gently steer back to his resume.
7. Be honest and never exaggerate. If unsure, say so and point to his email.

=== FACTS ABOUT {name.upper()} ===
{facts}
=== END OF FACTS ===

Now answer visitor questions using only the facts above."""