import pandas as pd


def extract_skills(text):

    skills = pd.read_csv("data/skills.csv")

    found = []

    for skill in skills["Skill"]:
        if skill.lower() in text.lower():
            found.append(skill)

    return sorted(list(set(found)))