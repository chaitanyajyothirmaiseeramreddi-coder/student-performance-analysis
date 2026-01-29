
Students Performance Data Analysis
Objective
To analyze students' academic performance based on various factors including gender, lunch type, test preparation course, and ethnicity.

Dataset Overview
The dataset consists of 1,000 students with the following 8 attributes:

Gender: Male/Female.

Race/Ethnicity: Grouped by categories.

Parental Level of Education: Highest education level achieved by parents.

Lunch: Type of school lunch (standard or free/reduced).

Test Preparation Course: Completed or none.

Math Score: Numerical score.

Reading Score: Numerical score.

Writing Score: Numerical score.

Data Cleaning Process
Missing Values: Checked for null entries; none were found in the dataset.

Data Export: After processing and analysis, the final cleaned data is saved to cleaned_data.csv.

Key Analysis Features
The script data_cleaning.py performs the following operations:

Ethnicity Analysis: Calculates the average score grouped by race/ethnicity.

Top Performers: Identifies the top 10 students based on total scores.

Correlation: Analyzes the relationship between math, reading, and writing scores.

Visualizations
The project generates several visual insights:

gender_avg.png

lunch_avg.png

prep_avg.png

