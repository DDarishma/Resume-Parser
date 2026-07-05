import pandas as pd


def save_to_csv(data):

    df = pd.DataFrame([data])

    df.to_csv("output/parsed_resume.csv", index=False)

    return "output/parsed_resume.csv"
def calculate_score(data):

    score = 0

    if data["Email"] != "Not Found":
        score += 20

    if data["Phone"] != "Not Found":
        score += 20

    if data["Education"] != "Not Found":
        score += 20

    if data["Experience"] != "Not Mentioned":
        score += 20

    if data["Skills"] != "":
        score += 20

    return score