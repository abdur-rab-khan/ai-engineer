# Pandas Practice Pack

Put all files in one folder and open a Jupyter notebook there.

## Files and what to practice

### 1. customers.csv (525 rows, messy)
Topics: 1, 2, 3, 4, 5, 6
- Load it, then use head, info, describe, shape
- Find missing values in age, income, city, email. Fill or drop them
- Remove the 25 duplicate rows
- Fix wrong ages (180, -5, 150) and find income outliers
- Fix city names (mumbai, DELHI, Banglore) and gender (M, F, male)
- Clean names: remove extra spaces, make Title Case
- signup_date has 3 different date formats. Convert to real dates
- Get year and month from signup_date
- Use .str to get the email domain and clean the phone numbers

### 2. products.json (20 rows)
Topics: 1, 8
- Load with read_json
- Check the "tags" column (it holds lists)
- Use it to merge with orders

### 3. orders.csv (5000 rows)
Topics: 2, 4, 6, 7, 8
- Merge with customers and products (left join, inner join)
- Find orders whose customer_id is missing in customers (60 of them)
- Add a "total_amount" column (price x quantity)
- Total sales by category, by city, by payment method
- Use pivot_table: category vs month
- Use crosstab: payment_method vs status
- Top 10 customers by money spent
- Fill missing payment_method

### 4. daily_sales.csv (731 days)
Topics: 6, 10
- Convert date, set it as index
- Fill the 15 missing sales values
- resample to weekly and monthly totals
- rolling 7-day and 30-day average
- Check correlation of sales with visitors and ad_spend
- Plot sales over time

### 5. employees.xlsx (2 sheets)
Topics: 1, 7, 8
- Read both sheets with read_excel (sheet_name)
- Average salary by department and job_level
- Merge departments sheet to see budget and head
- Find employees with more than 5 years of work (use join_date)
- Pivot table: department vs job_level with average salary

### 6. reviews.csv (1500 rows)
Topics: 5, 9, 12
- Clean text: lowercase, remove links, emails, order numbers, HTML tags (<br>)
- Remove extra spaces and empty reviews
- Check class balance in "label" (positive is about 70%)
- Make a JSONL file for LLM fine-tuning (prompt and answer)

### 7. loan_data.csv (3000 rows)
Topics: 3, 9, 10, 12
- Fill missing income and age with median, education with mode
- Handle loan_amount outliers
- One-hot encode employment_type, city, education
- Make new columns: loan_to_income, age_group
- Check correlation with "defaulted"
- Only about 10 to 15% rows are defaulted, so this is imbalanced data
- Split into train and test (use stratify)
- Scale numbers and train a simple model with scikit-learn

### 8. big_transactions.csv (300,000 rows, 18 MB)
Topics: 11
- Check memory with info(memory_usage="deep")
- Change city, category, status to "category" type and compare memory
- Read the file with chunksize=50000 and find the total amount
- Save as Parquet and compare file size and read speed
- Compare a for loop with a vectorized operation

### 9. shop.db (SQLite database)
Topics: 12
- Use sqlite3 and pd.read_sql to read the customers, products, and orders tables
- Write a SQL JOIN query and load the result in pandas
- Save a cleaned DataFrame back with to_sql

## Tip
Always keep the original file. Make a copy of the DataFrame (df.copy()) before changing it.
