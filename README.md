# Tech Job Market Analysis

## Overview

This project explores trends in the data science job market using Python. The goal is to analyze job listings to understand which roles are most common, what experience levels employers typically request, and which positions offer the highest average salaries.

By analyzing real-world job data, the project demonstrates key data science skills such as data cleaning, exploratory data analysis, visualization, and extracting meaningful insights.

## Objectives

* Identify the most common data science job titles.
* Analyze the distribution of experience levels required by employers.
* Determine which data science roles have the highest average salaries.

## Tools and Technologies

* Python
* Pandas
* Matplotlib
* Seaborn

## Dataset

The dataset used contains information about data science roles, including:

* Job titles
* Experience levels
* Salary information (in USD)

The data is stored in a CSV file called `jobs.csv`.

## Project Workflow

### 1. Data Loading

The dataset is loaded using Pandas for analysis.

### 2. Exploratory Data Analysis

Basic inspection of the dataset is performed to understand the structure and identify key fields such as job title, experience level, and salary.

### 3. Data Visualization

Several visualizations are created to highlight trends in the data:

* Top 10 data science job titles
* Distribution of experience levels
* Highest paying data science roles

The visualizations are generated using Matplotlib and Seaborn and saved as PNG images.

### 4. Insights

The project highlights patterns in hiring demand and salary distribution within the data science job market.

## Project Structure

```
job-market-analysis
│
├── analysis.py
├── jobs.csv
├── 01_top_job_titles.png
├── 02_experience_levels.png
├── 03_top_paying_jobs.png
└── README.md
```

## How to Run the Project

1. Install required libraries:

```
pip install pandas matplotlib seaborn
```

2. Run the analysis script:

```
python analysis.py
```

3. The script will generate visualizations and save them as PNG files in the project folder.

## Example Insights

* Certain roles such as Data Scientist and Data Engineer appear most frequently in job listings.
* Most companies look for mid-level experience in data science roles.
* Some specialized roles command significantly higher average salaries.

## Future Improvements

* Add analysis of required skills (Python, SQL, etc.)
* Create an interactive dashboard
* Build a machine learning model to predict salary ranges

## Author

Lethabo Mushi
BSc Computer Science Graduate
