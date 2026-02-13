"""
RoleColor NLP Prototype
-----------------------
This script:
1. Reads resume text from a .txt file
2. Scores it across 4 RoleColors
3. Outputs normalized distribution
4. Rewrites summary aligned to dominant RoleColor
5. Saves output to 'output.txt'
"""

import re

# -------------------------------------------------
# Part 1: RoleColor Keyword Framework
# -------------------------------------------------

ROLECOLOR_KEYWORDS = {

    "Builder": [
        "design", "architecture", "architect", "build", "system",
        "framework", "pipeline", "scalable", "deployment",
        "end-to-end", "transformer", "model", "solution",
        "roadmap", "innovation", "research", "strategy"
    ],

    "Thriver": [
        "improved", "optimized", "performance", "efficiency",
        "reduced", "increased", "achieved",
        "metrics", "accuracy", "throughput",
        "scaled", "deployed", "delivered",
        "production", "impact"
    ],

    "Enabler": [
        "collaboration", "team", "stakeholder",
        "mentored", "mentorship", "led",
        "cross-functional", "coordination",
        "guidelines", "documentation",
        "review", "communication"
    ],

    "Supportee": [
        "maintenance", "reliability", "stability",
        "testing", "monitoring", "quality",
        "validation", "compliance",
        "data cleaning", "preprocessing",
        "pipeline stability"
    ]
}


# -------------------------------------------------
# Part 2: Scoring Logic
# -------------------------------------------------

def clean_text(text):
    return re.sub(r"\s+", " ", text.lower())

def score_resume(text):
    text = clean_text(text)
    scores = {}
    for role, keywords in ROLECOLOR_KEYWORDS.items():
        count = 0
        for keyword in keywords:
            count += text.count(keyword)
        scores[role] = count

    total = sum(scores.values())
    if total == 0:
        return {role: 0.0 for role in scores}

    return {role: round(score / total, 2) for role, score in scores.items()}


# -------------------------------------------------
# Part 3: Rewrite Logic
# -------------------------------------------------

def rewrite_summary(dominant_role):
    templates = {
        "Builder": (
            "Strategic professional focused on designing scalable systems "
            "and driving long-term innovation. Experienced in architecting "
            "solutions that enable sustainable growth and forward-thinking development."
        ),
        "Enabler": (
            "Collaborative professional skilled at aligning cross-functional teams "
            "and strengthening stakeholder relationships. Known for facilitating "
            "communication and enabling shared success across diverse groups."
        ),
        "Thriver": (
            "Results-driven professional who thrives in fast-paced environments. "
            "Proven ability to execute efficiently, meet deadlines, and deliver "
            "measurable impact through ownership and performance."
        ),
        "Supportee": (
            "Detail-oriented professional committed to operational excellence "
            "and system reliability. Experienced in maintaining quality standards, "
            "ensuring stability, and supporting long-term consistency."
        )
    }
    return templates.get(dominant_role, "")


# -------------------------------------------------
# Main Execution
# -------------------------------------------------

if __name__ == "__main__":

    # Read resume text
    with open("sample_resume.txt", "r", encoding="utf-8") as file:
        resume_text = file.read()

    # Score resume
    scores = score_resume(resume_text)

    # Determine dominant role
    dominant_role = max(scores, key=scores.get)

    # Rewrite summary
    rewritten_summary = rewrite_summary(dominant_role)

    # Prepare output text
    output_lines = ["RoleColor Distribution:"]
    for role, value in scores.items():
        output_lines.append(f"{role}: {value}")
    output_lines.append(f"\nDominant RoleColor: {dominant_role}\n")
    output_lines.append("Rewritten Resume Summary:")
    output_lines.append(rewritten_summary)

    output_text = "\n".join(output_lines)

    # Print to console
    print(output_text)

    # Write to output.txt
    with open("output.txt", "w", encoding="utf-8") as f:
        f.write(output_text)

    print("\n✅ Output saved to 'output.txt'")
