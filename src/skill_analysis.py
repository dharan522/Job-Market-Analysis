import pandas as pd
from collections import Counter

def analyze_skills(df):
    skills_series = df['Skills'].str.lower().str.split(',')
    skill_list = [skill.strip() for sublist in skills_series for skill in sublist]
    skill_counts = Counter(skill_list)
    return pd.DataFrame(skill_counts.items(), columns=['Skill', 'Demand']).sort_values(by='Demand', ascending=False)
