import matplotlib.pyplot as plt
import os

def save_bar_chart(skill_df):
    os.makedirs("outputs", exist_ok=True)
    top_skills = skill_df.head(10)
    plt.bar(top_skills['Skill'], top_skills['Demand'])
    plt.xticks(rotation=45)
    plt.title("Top 10 In-Demand Data Analyst Skills")
    plt.tight_layout()
    plt.savefig("outputs/top_skills.png")
    plt.close()
