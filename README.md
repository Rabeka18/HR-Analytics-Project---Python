# HR Analytics Project — Python (Pandas)

## About This Project
This project demonstrates end-to-end HR data analysis using Python (Pandas) on a 50-employee HR dataset. It covers the complete People Analytics workflow — from loading and cleaning raw HR data to producing department-wise compensation, attrition, training, and performance reports exported as a multi-sheet Excel workbook.

## Dataset
- **HR_Pandas_Practice_50_Employees.xlsx** — 50 employee records with Employee ID, Name, Department, Job Title, Salary (USD), Hire Date, Performance Rating, Engagement Score, Training Completion %, and Employment Status
- **HR_Historical_Attrition_Practice.xlsx** — monthly headcount and attrition data by department

## Skills & Techniques Covered
- **Data exploration:** `head()`, `tail()`, `shape`, `info()`, `describe()`
- **Selection:** Series vs DataFrame, `loc` / `iloc`, multi-column selection
- **Filtering:** Boolean conditions (`&`, `|`), `isin()`, combined filter + column selection
- **Sorting:** Single & multi-column `sort_values()`, top performers
- **Data cleaning:** Missing values (`isnull`, `dropna`, `fillna` — with HR methodology notes on why imputation can mislead), duplicate detection (`duplicated`, `drop_duplicates`), missing-data percentage report
- **Feature engineering:** Salary bands, tenure calculation & tenure bands, training status, engagement categories (`np.where`, `np.select`)
- **GroupBy & aggregation:** Department headcount, average/median salary, engagement & performance by department, named aggregation reports
- **Merging:** Inner / left / right / outer joins on Employee_ID, `left_on`/`right_on`, join validation (`validate="one_to_one"`)
- **Dates:** `pd.to_datetime()`, `.dt` accessors, tenure in years, hiring trends by month, time-to-offer calculation
- **Export:** `to_excel()`, `to_csv()`, multi-sheet workbooks with `pd.ExcelWriter()`

## HR Business Questions Answered
1. What is the overall headcount — total, active, and resigned employees?
2. How does compensation vary across departments (average, median, highest, lowest)?
3. Which employees earn above the company average, and what is each employee's compa-ratio vs. salary midpoint?
4. What is the company attrition rate, and which departments have the highest attrition?
5. What are the historical monthly and annual attrition trends by department?
6. Which departments lead/lag in training completion, and which employees are below 70%?
7. What is the average performance rating overall and by department, and who is below 3?

## Final Output
**Final_HR_Analytics_Report.xlsx** with four sheets:
- Employee Overview (key workforce metrics)
- Compensation (department-wise salary report)
- Attrition (annual department attrition rates)
- Monthly Attrition (historical trend data)

## Tools Used
- Python 3
- Pandas
- NumPy
- openpyxl (Excel export)

## How to Run
1. Install dependencies: `pip install pandas numpy openpyxl`
2. Place the dataset files in the same folder as the script
3. Run: `python Python_Project_-_HR_Analytics_using_Panda.py`

## Author
**Rabeka Philomin Raj** — HR Business Partner | People Analytics
LinkedIn: linkedin.com/in/rabeka18
