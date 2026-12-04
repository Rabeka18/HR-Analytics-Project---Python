import pandas as pd #importing the pandas library and giving it an alias 'pd' for easier reference in the code.
#Pandas is a Python library used to work with structured data—especially data arranged in rows 
# and columns, like Excel spreadsheets.
#------------------------------------------------------------------------------------------------------------------------------------
# Create a DataFrame
#A DataFrame is a two-dimensional table with rows and columns. It is similar to an Excel worksheet.
df= pd.read_excel('HR_Pandas_Practice_50_Employees.xlsx') #Reads the Excel file and creates a DataFrame named 'df'
#df = pd.read_excel("HR_Pandas_Practice_50_Employees.xlsx", sheet_name="Sheet1")
print(df.head()) #Prints the first 5 rows of the DataFrame to give a quick overview of the data.
print(df.tail()) #Prints the last 5 rows of the DataFrame to give a quick overview of the data.
print(df.head(10)) #Prints the first 10 rows of the DataFrame to give a quick overview of the data.
print(df.shape) #Prints the shape of the DataFrame, which is a tuple representing the number of rows and columns (50, 7)
print(df.columns) #Prints the column names of the DataFrame, which are 'Employee_ID', 'Name', 'Department', 'Salary', 'Joining_Date', 'Performance_Score', and 'Training_Hours'
print(df.info()) #Prints a concise summary of the DataFrame, including the data types of each column and the number of non-null values.

#------------------------------------------------------------------------------------------------------------------------------------
#Series vs DataFrame
#A Series is a one-dimensional array-like object that can hold any data type. It is similar to a single column in a DataFrame.
#A DataFrame is a two-dimensional table with rows and columns. It is similar to an Excel worksheet.
department = df['Department']#Creates a Series named 'department' by selecting the 'Department' column from the DataFrame 'df'
print(department) #Prints the 'Department' Series, which contains the department names of all employees.
print(type(department)) #Prints the data type of the 'Department' Series, which contains the department names of all employees.
#Creating a DataFrame
#One pair of square brackets: df["Department"] → Series.
#Two pairs of square brackets: df[["Department"]] → DataFrame.
department=df[['Department']] #Creates a DataFrame named 'department' by selecting the 'Department' column from the DataFrame 'df'
print(department) #Prints the 'Department' DataFrame, which contains the department names of all employees.
print(type(department)) #Prints the data type of the 'Department' DataFrame, which contains the department names of all employees.

#------------------------------------------------------------------------------------------------------------------------------------
#Selecting multiple columns
HR_data = df[['Employee_Name', 'Department', 'Salary_USD']] #Creates a DataFrame named 'HR_data' by selecting the 'Employee_Name', 'Department', and 'Salary_USD' columns from the DataFrame 'df'
print(HR_data.head()) #Prints the first 5 rows of the 'HR_data' DataFrame, which contains the selected columns

#------------------------------------------------------------------------------------------------------------------------------------
##Selecting Rows and Columns
# selecting single column
print(df['Employee_Name']) #Prints the 'Employee_Name' Series, which contains the names of all employees.
#selecting multiple columns
print(df[['Employee_Name', 'Department']]) #Prints the 'Employee_Name' and 'Department' columns from the DataFrame 'df', which contains the names and departments of all employees
#selecting rows using iloc
print(df.iloc[0]) #Prints the first row of the DataFrame 'df', which contains the data for the first employee
print(df.iloc[0:5]) #Prints the first 5 rows of the DataFrame 'df', which contains the data for the first 5 employees
#print specific rowa and columns using iloc
print(df.iloc[0:5, 0:3]) #Prints the first 5 rows and first 3 columns of the DataFrame 'df', which contains the data for the first 5 employees and their names, departments, and salaries
print(df.iloc[0:5, [0, 2, 4]]) #Prints the first 5 rows and the 1st, 3rd, and 5th columns of the DataFrame 'df', which contains the data for the first 5 employees and their names, salaries, and joining dates
# selecting rows using loc
print(df.loc[0]) #Prints the first row of the DataFrame 'df', which contains the data for the first employee
print(df.loc[0:5]) #Prints the first 5 rows of the DataFrame 'df', which contains the data for the first 5 employees
print(df.loc[:, ['Employee_Name', 'Department']]) #Prints all rows and the 'Employee_Name' and 'Department' columns of the DataFrame 'df', which contains the names and departments of all employees

#------------------------------------------------------------------------------------------------------------------------------------
#Filtering data using conditions also (and & OR)
#dentify all employees earning more than $80,000 & are active
print(df[(df['Salary_USD'] >= 80000) & (df['Employment_Status'] == 'Active')]) #Prints the rows of the DataFrame 'df' where the 'Salary_USD' column is greater than 80000 and the 'status' column is 'Active', which contains the data for employees earning more than $80,000 and are active
Result = df[(df['Department']=='Sales') | (df['Department']=='Marketing')] #Prints the rows of the DataFrame 'df' where the 'Department' column is either 'Sales' or 'Marketing', which contains the data for employees in the Sales or Marketing departments
print(Result)

#------------------------------------------------------------------------------------------------------------------------------------
#using isin()
departments = ["HR", "Finance", "Sales"]
result = df[df["Department"].isin(departments)]
print(result.head()) #Prints the first 5 rows of the DataFrame 'result', which contains the data for employees in the HR, Finance, or Sales departments

#------------------------------------------------------------------------------------------------------------------------------------
#Combining filtering with column selection
#Filtering employee records.
#Selecting only the columns we need.
result = df[
    (df["Employment_Status"] == "Active") &
    (df["Salary_USD"] > 75000)][["Employee_Name", "Department", "Salary_USD"]]
print(result)

#------------------------------------------------------------------------------------------------------------------------------------
#sorting data
#Sorting the DataFrame by Salary in ascending order.
df_sorted_ASC = df.sort_values(by='Salary_USD')
print(df_sorted_ASC.loc[:, ['Employee_ID', 'Employee_Name', 'Salary_USD']]) #Prints the rows of the DataFrame 'df_sorted_ASC', which contains the data for employees sorted by salary in ascending order
df_sorted_DESC = df.sort_values(by='Salary_USD', ascending=False)
print (df_sorted_DESC.loc[:, ['Employee_ID', 'Employee_Name', 'Salary_USD']]) #Prints the rows of the DataFrame 'df_sorted_DESC', which contains the data for

#------------------------------------------------------------------------------------------------------------------------------------
#sorting by multiple columns
df_sorted_multiple = df.sort_values(by='Department', ascending=True).sort_values(by='Salary_USD', ascending=False)
print(df_sorted_multiple.loc[:, ['Employee_ID', 'Employee_Name', 'Salary_USD']])

#------------------------------------------------------------------------------------------------------------------------------------
#sorting by performance rating
top_performer=df.sort_values(by='Performance_Rating', ascending = False).head(3) #Sorts the DataFrame 'df' by the 'Performance_Rating' column in descending order and selects the top 3 rows
print(top_performer.loc[:, ['Employee_ID','Employee_Name','Performance_Rating','Salary_USD']]) #Prints the rows of the DataFrame 'top_performer', which contains the data for the top 3 performers

#------------------------------------------------------------------------------------------------------------------------------------
#understanding sort_index()
#The sort_index() method is used to sort a DataFrame by its index (row labels). It can be useful when you want to reorder the rows of a DataFrame based on their index
sorted=df.sort_index(ascending=True) #Sorts the DataFrame 'df' by its index in ascending order
print(sorted)

#------------------------------------------------------------------------------------------------------------------------------------
#Handling missing values
#isnull() and notnull()
#isna() and notna()
#dropna() — remove missing records
#fillna() — fill missing values
# 1. identifying missing values
print(df.isnull()) #Prints a DataFrame of the same shape as 'df', where each cell contains a boolean value indicating whether the corresponding cell in 'df' is null (True) or not (False)
print(df.isnull().sum()) #Prints a Series containing the count of null values in each column of the DataFrame 'df'

# Identifying missing values using notnull()
print(df.notnull()) #Prints a DataFrame of the same shape as 'df', where each cell contains a boolean value indicating whether the corresponding cell in 'df' is not null (True) or null (False)
print(df.notnull().sum()) #Prints a Series containing the count of non-null values in each column of the DataFrame 'df'

#Finding employees with missing engagement scores
employees_with_missing_scores = df[df['Engagement_Score'].isnull()]
print(employees_with_missing_scores)
#Now display only the information you need:
print(employees_with_missing_scores[['Employee_ID', 'Employee_Name', 'Engagement_Score','Performance_Rating']])

#Removing missing values using dropna()
#Suppose you're calculating average engagement scores and want to exclude employees whose engagement score is missing.
Cleaned_Scores = df.dropna(subset = ['Engagement_Score'])
print(Cleaned_Scores)
# dropna() removes rows containing missing values.
# subset specifies which column to check.e
# Only rows missing Engagement_Score are removed

#Different ways to use dropna():
#1. remove rows if any columns have missing values
df_cleaned_any = df.dropna()
#2. Romve rows if all columns have missing values
df_cleaned_all = df.dropna(how='all')
#3. remove rows if specific columns have missing values
df_cleaned_subset = df.dropna(subset=['Engagement_Score', 'Performance_Rating'])

#Filling missing values using fillna()
Fill_Null_Engagement_Score = df['Engagement_Score'].fillna (0) #Fills missing values in the 'Engagement_Score' column with 0
# But should you do this in HR analytics?
# Usually, no.
# Why? If an employee didn't complete the engagement survey, assigning a score of zero incorrectly makes it look like the employee has extremely low engagement.

#Example 2: Replace missing values with the average
df['Engagement_Score']= df['Engagement_Score'].fillna(df['Engagement_Score'].mean()) #Fills missing values in the 'Engagement_Score' column with the mean of the column

#Example 3: Replace missing values with the median
df["Engagement_Score"] = df["Engagement_Score"].fillna(df["Engagement_Score"].median())
#The median is often more robust to extreme values than the mean, but it does not automatically make imputation appropriate.
#My HR recommendation: Keep the original missing values unless you have a clear reason and documented methodology for replacing them.

#7. Calculating missing-data percentages
# Imagine your HR manager asks:
# "What percentage of our employee records are incomplete in each column?"
missing_percentage = (df.isnull().sum() / len(df)) * 100
print(missing_percentage)
# df.isnull().sum() counts missing values.
# len(df) gives the total number of rows.
# Multiply by 100 to calculate the percentage.

#You can create a more polished report:
missing_report = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),
    "Missing_Percentage": (df.isnull().sum() / len(df)) * 100
})
print(missing_report)
#------------------------------------------------------------------------------------------------------------------------------------
#identifying and Removing duplicates
#Identifying duplicate rows using duplicated()
print(df.duplicated()) #Prints a Series of boolean values indicating whether each row in the DataFrame 'df' is a duplicate (True) or not (False)

#Count duplicate rows
print({'Duplicate_values': df.duplicated().sum()}) #Prints the count of duplicate rows in the DataFrame 'df'

#Displaying duplicate records
duplicates= df[df.duplicated()]
print(duplicates) #Prints the rows of the DataFrame 'df' that are duplicates

#Identifying duplicate Employee IDs (in one column)
duplicate_Ids=df[df.duplicated(subset=['Employee_ID'])]
print({'duplicate':duplicate_Ids}) #Prints the rows of the DataFrame 'df' that have duplicate values in the 'Employee_ID' column  

#Display all records with duplicate Employee IDs
duplicate_Ids_all = df[df.duplicated(subset = ['Employee_ID'], keep=False)]
print({'duplicate_all':duplicate_Ids_all}) #Prints the rows of the DataFrame 'df' that have duplicate values in the 'Employee_ID' column, including all occurrences of the duplicates

#Removing duplicates using drop_duplicates()
df_drop_duplicates = df.drop_duplicates()
print(df_drop_duplicates) #Prints the DataFrame 'df_drop_duplicates', which is the DataFrame 'df' with duplicate rows removed

#Removing duplicates based on Employee ID
df_drop_duplicates_id = df.drop_duplicates(subset = ['Employee_ID'])
print(df_drop_duplicates_id) #Prints the DataFrame 'df_drop_duplicates_id', which is the DataFrame 'df' with duplicate rows removed based on the 'Employee_ID' column

#Counting unique employees
print({'Unique_Employees': df['Employee_ID'].nunique()}) #Prints the count of unique values in the 'Employee_ID' column of the DataFrame 'df'
print(df["Department"].unique()) #display unique values
print(df["Department"].nunique()) #count unique values

#Checking duplicate records before and after cleaning
print("Original rows:", len(df)) # Prints the number of rows in the original DataFrame
clean_df = df.drop_duplicates()
print("Rows after removing duplicates:", len(clean_df)) # Prints the number of rows in the cleaned DataFrame
print("Duplicates removed:", len(df) - len(clean_df)) #to check how many duplicates were removed
#-------------------------------------------------------------------------------------------------------------------------------------

# Creating and modifying columns
#1. Creating new columns
df['Salary_categoty'] = 'Not_Classified'
print(df[['Employee_ID','Employee_Name','Salary_USD','Salary_categoty']].head()) #Prints the first 5 rows of the DataFrame 'df', which contains the 'Employee_ID', 'Employee_Name', 'Salary_USD', and 'Salary_categoty' columns

#Creating a column using calculations
df['Salary_after_10%_Increase'] =df['Salary_USD']*1.10
print(df[['Salary_after_10%_Increase']].head())

# Creating categories using np.where()
import numpy as np
df['Training_Status'] = np.where(df['Training_Completion_Pct']>=80,'Completed','Yet to complete')
print(df[['Employee_ID','Employee_Name','Training_Completion_Pct','Training_Status']].head())

#Creating salary categories using multiple conditions by using np.select()
Conditions = [
    df['Salary_USD']<65000,
    (df['Salary_USD']>=65000) &  (df['Salary_USD']<80000),
     df['Salary_USD']>=80000
]              
Band = [
    'Entry Level',
    'Mid Level',
    'Senior Level'
]
df['Salary_Band']= np.select(
    Conditions,
    Band,
    default='No classified'
    )
print(df[['Employee_ID','Salary_USD','Salary_Band']].head(10))

# Creating an employee tenure column
today = pd.Timestamp.today()
df['Tenure']=((today-df['Hire_Date']).dt.days/365.25).round(1)
print(df[["Employee_Name", "Hire_Date", "Tenure"]].head(10))      

#Creating tenure categories
conditions_2= [
    df['Tenure']<1,
    (df['Tenure']>=1) &  (df['Tenure']<2),
    (df['Tenure']>=2) &  (df['Tenure']<5),
    df['Tenure']>=5
]
Bands= [
    'Less than 1 year',
    '1-2 years',
    '2-5 years',
    '5+ years'
]
df['Tenure_Bands']= np.select(conditions_2,Bands,default='unknown')
print(df[['Employee_Name','Tenure','Tenure_Bands']].head(5))

# Modifying an existing column using loc
df.loc[df['Engagement_Score']<60, 'Engagement_Band']='Low Engagement'

#Let's assign categories to all employees while preserving missing scores:
df["Engagement_Category"] = np.select(
    [
        df["Engagement_Score"].isna(),
        df["Engagement_Score"] < 60,
        df["Engagement_Score"] >= 60
    ],
    [
        "Not Available",
        "Low Engagement",
        "60 or Above"
    ],
    default="Not Classified"
)
print(df[[
    "Employee_Name",
    "Engagement_Score",
    "Engagement_Category"
]].head(10))

#Checking all your newly created columns
print(df[[
    "Employee_Name",
    "Salary_USD",
    "Salary_Band",
    "Tenure_Bands",
    "Training_Status",
    "Engagement_Category"
]].head(10))
#------------------------------------------------------------------------------------------------------------------------------------
#Lesson 8 GroupBy and Aggregation
# Group by
# Imagine your HR manager asks:
# "What is the average salary in each department?"
# You have 50 employees across different departments. Instead of calculating each department separately, Pandas can group employees automatically.
#Counting employees by department
#How many employees are in each department?
department_count=df.groupby('Department')['Employee_ID'].count()
print(department_count)
print(df.groupby("Department").size()) #we can also use this

#Calculating average salary by department
Avg_Salary = df.groupby('Department')['Salary_USD'].mean().round(1)
print(Avg_Salary)

#Want to see the highest average salary first
avg_salary = df.groupby("Department")["Salary_USD"].mean()
print(avg_salary.sort_values(ascending=False))

#Calculating total salary expenditure
total_salary = df.groupby('Department')['Salary_USD'].sum()
print(total_salary.sort_values(ascending=False))

#Calculating average engagement by department
Avg_Eng=df.groupby('Department')['Engagement_Score'].mean().round(1)
print(Avg_Eng)

#Using multiple aggregation functions with agg()
# Imagine your HR manager wants one report containing:
# - Employee count
# - Average salary
# - Highest salary
# - Lowest salary
# - Average performance rating
# Instead of writing separate commands, use agg()
department_report = df.groupby('Department').agg({
    'Employee_ID':'count',
    'Salary_USD':['mean','max','min'],
    'Performance_Rating':'mean'})
print(department_report.round(1))

#Creating a professional HR report using named aggregation
department_report = df.groupby("Department").agg(
    Employee_Count=("Employee_ID", "count"),
    Average_Salary=("Salary_USD", "mean"),
    Median_Salary=("Salary_USD", "median"),
    Maximum_Salary=("Salary_USD", "max"),
    Minimum_Salary=("Salary_USD", "min"),
    Average_Engagement=("Engagement_Score", "mean"),
    Average_Performance=("Performance_Rating", "mean")
)
print(department_report)

#Grouping by two columns
status_report = df.groupby(['Department','Employment_Status']).size()
print(status_report)

#You can also create a table using unstack()
status_report = df.groupby(['Department','Employment_Status']).size().unstack(fill_value=0)
print(status_report)
#------------------------------------------------------------------------------------------------------------------------------------

#Lesson 10: Merging DataFrames
#We'll learn how to combine different HR datasets.
# Employee master data + salary data.
# Employee records + performance review data.
# Employee records + training completion data.
# Employee IDs as matching keys.
# merge() and different join types: inner, left, right, and outer.

#Create a second DataFrame
import pandas as pd
df=pd.read_excel("HR_Pandas_Practice_50_Employees.xlsx")
performance_df = pd.DataFrame({
    "Employee_ID": ["EMP001", "EMP002", "EMP003", "EMP004", "EMP051"],
    "Training_Status": ["Completed", "Pending", "Completed", "Completed", "Pending"],
    "Bonus_USD": [2000, 1500, 2500, 3000, 1000]
}) #Notice that EMP051 does not exist in your original employee dataset. We'll use it to understand how different merge types work.
print(performance_df)

# Inner join: Matching records only
merged_df=pd.merge(df,performance_df, on='Employee_ID', how='inner')
print(merged_df)
# Only employees whose Employee_ID exists in both datasets are included.

#Left Join — keep all employees from left dataframe
merged_df=pd.merge(df,performance_df, on='Employee_ID', how='left')
print(merged_df)
# - All 50 employees from your original df remain.
# - Matching training and bonus information is added.
# - Employees without a matching record get NaN in the new columns.

# Right Join — keep all records from the second(Right) DataFrame
merged_df=pd.merge(df,performance_df, on='Employee_ID', how='right')
print(merged_df)
# All records from performance_df are retained, even if an employee isn't found in your main employee dataset.
# For example, EMP051 will appear, but their employee name and department will be missing.
# HR use case: You want to check whether a payroll or bonus file contains employee IDs that are not in your employee master file.

#Outer Join — keep everything from both datasets
merged_df=pd.merge(df,performance_df, on='Employee_ID', how='outer')
print(merged_df)
# - All employees from df are included.
# - All records from performance_df are included.
# - Matching information is combined.
# - Nonmatching information appears as NaN.

#What if the column names are different in diffrent dataframes?
# For example:
# - Main dataset: Employee_ID
# - Payroll dataset: Emp_ID
# we can merge them using left_on and right_on
payroll_df = pd.DataFrame({
    "Emp_ID": ["EMP001", "EMP002", "EMP003"],
    "Monthly_Pay": [5500, 6200, 5800]
})
merged_df = pd.merge(
    df,
    payroll_df,
    left_on="Employee_ID",
    right_on="Emp_ID",
    how="left"
)
print(merged_df)

#Important: Check for duplicate IDs before merging
print(performance_df["Employee_ID"].duplicated().sum())
#You can also validate the expected relationship:
merged_df = pd.merge(
    df,
    performance_df,
    on="Employee_ID",
    how="left",
    validate="one_to_one"
) #validate="one_to_one" checks that each ID occurs only once in both datasets. Pandas raises an error if that expectation is violated.
#My recommendation: Spend time practicing merge() because combining HRIS, payroll, recruitment, and training datasets is a very common People Analytics task.
#------------------------------------------------------------------------------------------------------------------------------------

#Lesson 11: Working with Dates in Pandas
# This is especially important in People Analytics because HR professionals regularly calculate:
# - Employee tenure and years of service.
# - Monthly and yearly hiring trends.
# - Employee attrition by month.
# - Time taken to fill vacancies.
# - Employee anniversary dates.
# - Recruitment and onboarding timelines.

#Understand the date column
print(df["Hire_Date"].head())
print(df["Hire_Date"].dtype)

#Convert a column into a date format
df['Hire_Date']=pd.to_datetime(df['Hire_Date'])
print(df['Hire_Date'].dtype)

#If some date values are invalid, use:
df['Hire_Date']=pd.to_datetime(df['Hire_Date'],errors='coerce')
print(df['Hire_Date'].dtype)

#Extract the year, month, and day
#Pandas uses .dt to access parts of a date column.

#Extract year
df['Hire_Year']=df['Hire_Date'].dt.year
print(df[['Employee_Name','Hire_Date','Hire_Year']].head(3))

#Extract month
df['Hire_Month']=df['Hire_Date'].dt.month
print(df[['Employee_ID','Hire_Date','Hire_Month']].head())

#Extract month name:
df['Hire_Month_Name']=df['Hire_Date'].dt.month_name()
print(df[['Employee_ID','Employee_Name','Hire_Date', 'Hire_Month_Name']].head())

#Extract day:
df['Hire_Day']=df['Hire_Date'].dt.day
print(df[['Employee_ID','Hire_Date','Hire_Day']].head())

#Calculate employee tenure
#Tenure = Current Date − Hire Date
# calculate tenure in days:
today=pd.Timestamp.today().normalize()
df['Tenure_Days'] = (today - df['Hire_Date']).dt.days
print(df[['Employee_ID','Hire_Date','Tenure_Days']].head())

# Now calculate tenure in years:
df['Tenure_Years'] = df['Tenure_Days']/365.25
print(df[['Employee_ID','Tenure_Years']].head().round(1))

#Categorize employees based on tenure
Tenure_conditions = [
    df['Tenure_Years']<1,
    df['Tenure_Years'].between(1,3,inclusive='left'),
    df['Tenure_Years'].between(3,5,inclusive='left'),
    df['Tenure_Years']>=5
]
Tenure_Bands=[
    'New Hire',
    'Early Career',
    'Experienced',
    'Long Tenured']
df['Tenure_Band'] = np.select(Tenure_conditions,Tenure_Bands,default='unknown')
print(df[['Employee_ID','Tenure_Years','Tenure_Band']].head(3).round(1))

#Filter employees based on hire date
hired_2023=df[df['Hire_Date'].dt.year==2023]
print(hired_2023[['Employee_Name','Department', 'Hire_Date']])

#if you want employees hired between January and June 2023
hired_first_half = df[
    (df["Hire_Date"] >= "2023-01-01")
    & (df["Hire_Date"] < "2023-07-01")
]
print(hired_first_half)

# Analyse monthly hiring trends
monthly_Hiring_Trend = df.groupby(df['Hire_Date'].dt.month_name())['Employee_ID'].count()
print(monthly_Hiring_Trend)

# A better approach is to group by the month number:
monthly_hires = df.groupby(
    df["Hire_Date"].dt.month
)["Employee_ID"].count().sort_index()
print(monthly_hires)

#group by year and month together:
df["Hire_Year_Month"] = df["Hire_Date"].dt.to_period("M")
monthly_trend = df.groupby(
    "Hire_Year_Month"
)["Employee_ID"].count()
print(monthly_trend)

# Calculate time between two dates
# Imagine you have a recruitment dataset with:
# - Application_Date
# - Offer_Date
# You can calculate how many days it took to make an offer.
recruitment_df = pd.DataFrame({
    "Candidate": ["A", "B", "C"],
    "Application_Date": ["2026-01-01", "2026-01-05", "2026-01-10"],
    "Offer_Date": ["2026-01-15", "2026-01-20", "2026-01-25"]
})

recruitment_df["Application_Date"] = pd.to_datetime(
    recruitment_df["Application_Date"]
)

recruitment_df["Offer_Date"] = pd.to_datetime(
    recruitment_df["Offer_Date"]
)

recruitment_df["Days_to_Offer"] = (
    recruitment_df["Offer_Date"]
    - recruitment_df["Application_Date"]
).dt.days

print(recruitment_df)

#Important date functions to remember
# Function	                   Purpose
# pd.to_datetime()	           Convert values into dates
# .dt.year	                   Extract year
# .dt.month	                   Extract month number
# .dt.month_name()	           Extract month name
# .dt.day	                   Extract day
# .dt.day_name()	           Extract weekday
# .dt.days	                   Get difference in days
# .dt.to_period("M")	       Convert dates into monthly periods
# pd.Timestamp.today()	       Get today's date and time

#------------------------------------------------------------------------------------------------------------------------------------

#Lesson 12: Exporting Data from Pandas
#we'll learn how to take the data you've cleaned, analyzed, and transformed in Python and export it into Excel or CSV files.

# Export your DataFrame to Excel
# df.to_excel('HR_Pandas_Modified_Report.xlsx', index=False) #Method 1

df.to_excel('/Users/rabeka/Desktop/Python-Baara/HR_Pandas_Modified_Report.xlsx', index=False) #Method 2

#Export only selected columns
# Salary_df = df[['Employee_ID','Employee_Name','Salary_USD']]
# Salary_df.to_excel('/Users/rabeka/Desktop/Python-Baara/Salary_USD.xlsx',index=False)

#Export to CSV
df.to_csv('/Users/rabeka/Desktop/Python-Baara/HR_Pandas_Modified_Report.csv', index=False)
# The difference:
# Excel	                                 CSV
# .xlsx	                                .csv
# Supports multiple worksheets	         Usually one table per file
# Can preserve formatting and formulas	 Stores plain tabular values
# # Larger file size generally	         Often smaller and simpler

#Export multiple sheets into one Excel workbook

# Important functions to remember
# Function	Purpose
# df.to_excel()	Export to Excel
# df.to_csv()	Export to CSV
# pd.ExcelWriter()	Create multi-sheet Excel workbook
# index=False	Exclude row index
# sheet_name=	Set worksheet name
# os.getcwd()	Check current working directory

#Imagine you want one Excel file containing:
# 1. Employee Details
# 2. Department Summary
# 3. Performance Summary
employee_details = df[["Employee_ID", "Employee_Name", "Department", "Salary_USD"]]

Department_Summary = df.groupby('Department').agg(Employee_Count=('Employee_ID','count'),
                                                  Average_Performance=('Performance_Rating', 'mean'),
                                                  Average_Salary=('Salary_USD','mean')).reset_index()
Performance_Summary = df.groupby('Performance_Rating').agg(Employee_count=('Employee_ID','count'),
                                                           Average_Salary=('Salary_USD','mean')).reset_index()

#Now export all three DataFrames into one Excel workbook:
with pd.ExcelWriter("HR_Analytics_Pandas_Report.xlsx") as writer:

    df.to_excel(
        writer,
        sheet_name="Employee Details",
        index=False
    )

    Department_Summary.to_excel(
        writer,
        sheet_name="Department Summary",
        index=False
    )

    Performance_Summary.to_excel(
        writer,
        sheet_name="Performance Summary",
        index=False
    )
    
# Exercise 1
Employee_Master_data=df[['Employee_ID','Employee_Name','Department']]

Department_Data = df.groupby('Department').agg(employee_count=('Employee_ID', 'count'),
                                               average_Perfor=('Performance_Rating','mean'),
                                               average_salary= ('Salary_USD','mean')).round(2).reset_index()
#put them into excel workdook
with pd.ExcelWriter('/Users/rabeka/Desktop/Python-Baara/Pandas_export_multiple_sheets_in_OneWorkbook.xlsx', engine='openpyxl') as writer:
    Employee_Master_data.to_excel(writer, sheet_name='Employees', index=False)
    Department_Data.to_excel(writer, sheet_name='Department Summary', index=False)
    
#------------------------------------------------------------------------------------------------------------------------------------
# Lesson 13: Practical HR Data Analysis Project
import pandas as pd
import numpy as np

df = pd.read_excel("HR_Pandas_Practice_50_Employees.xlsx")

# Total number of employees
total_employees = df["Employee_ID"].nunique()

# Active employees
active_employees = (df["Employment_Status"] == "Active").sum()

# Resigned employees
resigned_employees = (df["Employment_Status"] == "Resigned").sum()

print("Total Employees:", total_employees)
print("Active Employees:", active_employees)
print("Resigned Employees:", resigned_employees)

# Your first exercise
# Add these three metrics to the same code:
# 1. Calculate the total number of departments.
# 2. Calculate the average employee salary.
# # 3. Calculate the average engagement score.
df = pd.read_excel("HR_Pandas_Practice_50_Employees.xlsx")
total_Dep=df['Department'].nunique()
avg_sal=df['Salary_USD'].mean()
avg_eng_Score=df['Engagement_Score'].mean()
print('Total Departments:', total_Dep)
print('Average Salary:', avg_sal)
print('Average engagement score:', avg_eng_Score)

# Part 2: Compensation Analysis
# In this section, we'll analyze employee salaries and identify compensation patterns across departments.
# Business question: Are employees being compensated differently across departments, and where are the highest and lowest salaries?
# 1. Calculate overall salary metrics
# Average salary
average_salary = df["Salary_USD"].mean()

# Highest salary
highest_salary = df["Salary_USD"].max()

# Lowest salary
lowest_salary = df["Salary_USD"].min()

# Median salary
median_salary = df["Salary_USD"].median()

print("Average Salary:", round(average_salary, 2))
print("Highest Salary:", highest_salary)
print("Lowest Salary:", lowest_salary)
print("Median Salary:", median_salary)

# 2. Average salary by department
department_Salary = df.groupby('Department')['Salary_USD'].mean().round(2).sort_values(ascending=False)
print('Department avg Salary:', department_Salary)

# 3. Multiple salary metrics by department
Salary_Report = df.groupby('Department').agg(
    Employees_Count=('Employee_ID', 'count'),
    average_salary=('Salary_USD', 'mean'),
    median_salary=('Salary_USD', 'median'),
    Highest_Salary=('Salary_USD', 'max'),
    lowest_salary=('Salary_USD', 'min')
)
print(Salary_Report.round(2))

# 4. Identify employees earning above the company average
company_average = df["Salary_USD"].mean()
high_salary_employees = df[df["Salary_USD"] > company_average]
print(high_salary_employees[["Employee_Name", "Department", "Job_Title", "Salary_USD"]])

# Create salary midpoint values to calculate compa ratio
salary_midpoints = {
    "People Analyst": 85000,
    "HR Generalist": 80000,
    "HR Coordinator": 65000,
    "Operations Manager": 95000,
    "Recruiter": 75000,
    "Sales Manager": 90000,
    "Financial Analyst": 85000,
    "Sales Development Representative": 60000,
    "Content Strategist": 75000,
    "Account Executive": 85000,
    "Engineering Manager": 140000,
    "Operations Analyst": 75000,
    "IT Support Analyst": 70000,
    "Marketing Manager": 100000,
    "Operations Coordinator": 65000,
    "Accountant": 80000,
    "Marketing Specialist": 70000
}
# Create the new column
df["Salary_Midpoint"] = df["Job_Title"].map(salary_midpoints)
print(df[["Job_Title", "Salary_USD", "Salary_Midpoint"]])
# Check for missing midpoint values
print(df[df["Salary_Midpoint"].isnull()]["Job_Title"].unique())
# Calculate Compa-Ratio
df["Compa_Ratio"] = ((df["Salary_USD"] / df["Salary_Midpoint"]) * 100).round()
print(df[['Employee_ID','Employee_Name','Compa_Ratio']])

# Part 3: Attrition Analysis
resigned_employees = df[df["Employment_Status"] == "Resigned"]
print("Total Resigned Employees:", len(resigned_employees))

# Calculate the attrition rate
total_employees = df["Employee_ID"].nunique()
resigned_count = (df["Employment_Status"] == "Resigned").sum()
attrition_rate = (resigned_count / total_employees) * 100
print("Attrition Rate:", round(attrition_rate, 2), "%")

# Calculate department-wise attrition
department_attrition = df.groupby("Department").agg(
    Total_Employees=("Employee_ID", "nunique"),
    Resigned_Employees=("Employment_Status",
                        lambda x: (x == "Resigned").sum())
)
department_attrition["Attrition_Rate"] = (
    department_attrition["Resigned_Employees"] /
    department_attrition["Total_Employees"]
) * 100

department_attrition["Attrition_Rate"] = (
    department_attrition["Attrition_Rate"].round(2)
)
print(department_attrition)
# The reason we used lambda is we need to perform a condition-based count within each department.
# Step 1: Geoupby - Group employees by department #df.groupby("Department").This separates employees into HR, Sales, Operations, etc.
# Step 2: Lambda -  Count resigned employees within each department 
# lambda x: (x == "Resigned").sum()
# x represents the Employment_Status values for one department.
# x == "Resigned" checks which employees resigned.
# .sum() counts the True values.
# We use lambda because ordinary .count() would count both Active and Resigned employees. We specifically need to count only Resigned employees.

# Identify departments with the highest attrition
department_attrition = department_attrition.sort_values(by="Attrition_Rate",ascending=False)
print(department_attrition)
#------------------------------------------------------------------------------------------------------------------------------------
# Practice attrition with historical data (Calculate attrition for specific period)
# load the new Excel workbook
# Step 1: Import Pandas and load the new dataset
attrition_df = pd.read_excel("HR_Historical_Attrition_Practice.xlsx",
    sheet_name="Practice_Input")
# Checking dataframe
print(attrition_df.head())

# Step 2: Calculate average headcount
attrition_df["Average_Headcount"] = (
    attrition_df["Beginning_Headcount"] +
    attrition_df["Ending_Headcount"]
) / 2

# Step 3: Calculate attrition rate
attrition_df["Attrition_Rate"] = (
    attrition_df["Employees_Left"] /
    attrition_df["Average_Headcount"]
) * 100

attrition_df["Attrition_Rate"] = attrition_df["Attrition_Rate"].round(2)
print(attrition_df.head(12))

#--------------------------------------------------------------------------------------------------------------------------------------
#Department wise attrition if you have unique attrition dataframe or excel workbook.
# Step 1: Group by Department
department_attrition = attrition_df.groupby("Department").agg(
    Total_Employees_Left=("Employees_Left", "sum"),
    Average_Headcount=("Average_Headcount", "mean")
    )
# Step 2: Calculate annual attrition rate
department_attrition["Annual_Attrition_Rate"] = (
    department_attrition["Total_Employees_Left"] /
    department_attrition["Average_Headcount"]
) * 100
# Step 3: Round the result
department_attrition["Annual_Attrition_Rate"] = (
    department_attrition["Annual_Attrition_Rate"].round(2)
)
print(department_attrition)

# Lesson 13 – Part 4: Training & Performance Analysis.
average_training = df["Training_Completion_Pct"].mean()
print("Average Training Completion:", average_training)
# df["Training_Completion_Pct"] selects the training completion column.
# .mean() calculates the average.
# # average_training stores the result.

# Part 2: Department-wise training completion
department_training = df.groupby("Department")["Training_Completion_Pct"].mean().sort_values(ascending=False)

# groupby("Department") groups employees by department.
# .mean() calculates each department's average.
# sort_values(ascending=False) displays the highest average first.

# Part 3: Identify employees with low training completion
low_training = df[df["Training_Completion_Pct"] < 70]
print(low_training[["Employee_ID", "Employee_Name", "Department", "Training_Completion_Pct"]])

# Your practice exercise
# Try these three questions yourself:
# 1. Calculate the overall average performance rating.
# 2. Calculate department-wise average performance rating.
# 3. Identify employees whose performance rating is below 3.

Average_Performance_Rating = df['Performance_Rating'].mean().round(2)
Dept_wise_Performance_Rating = df.groupby('Department')['Performance_Rating'].mean().round(2)
print('Average_Performance_Rating:', Average_Performance_Rating)
print('Dept_wise_Performance_Rating:',Dept_wise_Performance_Rating)
# 3. Identify employees whose performance rating is below 3.
low_Performance_Rating = df[df['Performance_Rating']<3]
print(low_Performance_Rating[['Employee_ID','Employee_Name','Department','Performance_Rating']])

#------------------------------------------------------------------------------------------------------------------------------------
# Part 5: Final HR Report & Export.
# Step 1: Create an employee overview report

Employee_Overview_Report = pd.DataFrame({'Metrics':['Total_Employees',
                                                    'Active_Employees',
                                                    'Resigned_Employees',
                                                    'Average_Salary',
                                                    'Average_Engagement_Score'],
                                         'Values': [df['Employee_ID'].nunique(),
                                                    (df['Employment_Status']=='Active').sum(),
                                                    (df['Employment_Status']=='Resigned').sum(),
                                                    round(df["Salary_USD"].mean(), 2),
                                                    round(df["Engagement_Score"].mean(), 2)]})
print(Employee_Overview_Report)

# Step 2: Create a department-wise compensation report
compensation_report = df.groupby("Department").agg(
    Employee_Count=("Employee_ID", "nunique"),
    Average_Salary=("Salary_USD", "mean"),
    Median_Salary=("Salary_USD", "median"),
    Highest_Salary=("Salary_USD", "max"),
    Lowest_Salary=("Salary_USD", "min")
)

compensation_report = compensation_report.round(2)

print(compensation_report)

# Step 3: Create a historical attrition report
department_attrition_report = attrition_df.groupby("Department").agg(
    Total_Employees_Left=("Employees_Left", "sum"),
    Average_Headcount=("Average_Headcount", "mean")
)
department_attrition_report["Annual_Attrition_Rate"] = (
    department_attrition_report["Total_Employees_Left"] /
    department_attrition_report["Average_Headcount"]
) * 100
department_attrition_report = department_attrition_report.round(2)
print(department_attrition_report)
# This gives you an annual attrition summary for each department.

#-------------------------------------------------------------------------------------------------------------------------------------
# Step 4: Export everything into one Excel workbook
with pd.ExcelWriter("Final_HR_Analytics_Report.xlsx",
                    engine="openpyxl") as writer:

    Employee_Overview_Report.to_excel(writer, sheet_name="Employee_Overview", index=False)

    compensation_report.to_excel(writer, sheet_name="Compensation")

    department_attrition_report.to_excel(writer, sheet_name="Attrition")

    attrition_df.to_excel(writer, sheet_name="Monthly_Attrition", index=False)