# Task 2: Unemployment Analysis with Python

## Description
In this project, I set out to understand how unemployment in India changed over time, how much Covid-19 affected it, and what the data can tell us about policy. I worked with two datasets. The first contains state-wise monthly unemployment figures from May 2019 to June 2020, split into rural and urban areas. The second contains state-wise monthly figures from January to October 2020, grouped into five regions: North, South, East, West and Northeast.

I began by loading both files into Python with pandas and examining their structure. The data needed cleaning: the column names and text values had extra spaces, the dates were stored as text, and the first file contained 28 completely empty rows. I removed the empty rows, trimmed the spaces, converted the dates to proper date values, renamed the long column names, and checked for duplicates. After cleaning, the first file had 740 records and the second had 267, with no missing values, and I saved both cleaned versions as separate CSV files.

For the exploration, I created a distribution chart of the unemployment rate, a ranking of states by average unemployment, and a comparison of rural and urban areas. I then plotted the average unemployment rate month by month and marked the start of the national lockdown on 25 March 2020. The average rate stayed close to 9 to 10 percent for most of 2019 and early 2020, then jumped to about 23.6 percent in April 2020 and about 24.9 percent in May 2020 before falling back to about 11.9 percent in June 2020.

To measure the impact of Covid-19, I compared the months before the pandemic with the months after it began. The average rate was about 9.5 percent before Covid-19 and about 17.8 percent from March to June 2020. Urban areas were hit harder than rural areas at the peak, with about 28.4 percent in May 2020 against about 21.2 percent in rural areas. Puducherry, Bihar, Jharkhand and Tamil Nadu had the highest rates in April 2020. Using the second dataset, I also looked at the recovery, and by October 2020 the average rate had fallen to about 8.0 percent. A region and month heatmap showed that the East and South were hit hardest during the lockdown months, while the West was the least affected overall.

Based on these findings, I suggested that governments set up unemployment support that can be switched on quickly during a shock, especially for urban workers in informal jobs, give extra help to the hardest hit states, expand skill training and employment programs in regions with persistently high unemployment, and keep collecting monthly data over several years so that real seasonal patterns can be identified. I also kept the limitations in mind: the data covers only about 14 months, so no reliable seasonal pattern can be claimed, state figures are simple averages that are not weighted by population, and the results show patterns in the data and not proof of cause and effect.

## Files
- `2_Unemployment in India..csv`: original dataset 1 (May 2019 to June 2020)
- `3_Unemployment_Rate_upto_11_2020.csv`: original dataset 2 (January to October 2020)
- `4_cleaned_unemployment_india.csv`: cleaned dataset 1
- `5_cleaned_unemployment_2020.csv`: cleaned dataset 2
- `README.md`: project description
- `requirements.txt.txt`: Python libraries used
- `1_unemployment_analysis.py`: analysis script

## How to Run
1. Install the libraries: `pip install -r requirements.txt.txt`
2. Keep the script and the two original CSV files (2 and 3) in the same folder
3. Run `python 1_unemployment_analysis.py`

## Tools Used
Python, pandas, NumPy, matplotlib, seaborn
