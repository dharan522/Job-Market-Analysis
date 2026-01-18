import os
from src.data_cleaning import load_and_clean
from src.skill_analysis import analyze_skills
from src.visualization import save_bar_chart

def main():
    # Ensure outputs directory exists
    os.makedirs("outputs", exist_ok=True)

    # Load and process data
    df = load_and_clean("data/job_postings.csv")

    # Analyze skills
    skill_df = analyze_skills(df)

    # Save outputs
    skill_df.to_csv("outputs/skill_frequency.csv", index=False)
    save_bar_chart(skill_df)

    with open("outputs/summary_report.txt", "w") as f:
        f.write("Top In-Demand Data Analyst Skills:\n\n")
        f.write(skill_df.head(10).to_string(index=False))

if __name__ == "__main__":
    main()
