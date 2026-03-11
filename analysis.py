import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("jobs.csv")

# Show first rows
print(df.head())

# Check job titles
top_jobs = df['job_title'].value_counts().head(10)

print("\nTop 10 Job Titles:")
print(top_jobs)

# Plot job titles
plt.figure(figsize=(10,6))
sns.barplot(x=top_jobs.values, y=top_jobs.index)
plt.title("Top 10 Data Science Job Titles")
plt.xlabel("Number of Jobs")
plt.ylabel("Job Title")

plt.savefig("01_top_job_titles.png")
plt.show()

# Experience level distribution
experience = df['experience_level'].value_counts()

print("\nExperience Levels:")
print(experience)

plt.figure(figsize=(6,4))
sns.barplot(x=experience.index, y=experience.values)

plt.title("Experience Level Distribution")
plt.xlabel("Experience Level")
plt.ylabel("Number of Jobs")

plt.savefig("02_experience_levels.png")
plt.show()

# Average salary by job title
salary = df.groupby('job_title')['salary_in_usd'].mean().sort_values(ascending=False).head(10)

print("\nTop Paying Jobs:")
print(salary)

plt.figure(figsize=(10,6))
sns.barplot(x=salary.values, y=salary.index)

plt.title("Top Paying Data Science Roles")
plt.xlabel("Average Salary (USD)")
plt.ylabel("Job Title")

plt.savefig("03_top_paying_jobs.png")
plt.show()