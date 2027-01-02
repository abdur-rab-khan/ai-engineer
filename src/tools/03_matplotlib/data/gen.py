import json
import random
import sqlite3

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
random.seed(42)

cities = [
    "Mumbai",
    "Delhi",
    "Bangalore",
    "Pune",
    "Hyderabad",
    "Chennai",
    "Kolkata",
    "Ahmedabad",
]
# ---------- 1. customers.csv (messy) ----------
n = 500
first = [
    "Aarav",
    "Vivaan",
    "Aditya",
    "Ishaan",
    "Rohan",
    "Saanvi",
    "Ananya",
    "Diya",
    "Priya",
    "Kavya",
    "Arjun",
    "Neha",
    "Riya",
    "Karan",
    "Meera",
    "Sahil",
    "Pooja",
    "Rahul",
    "Sneha",
    "Amit",
]
last = [
    "Sharma",
    "Khan",
    "Patel",
    "Singh",
    "Verma",
    "Gupta",
    "Joshi",
    "Iyer",
    "Reddy",
    "Das",
]
names = [f"{random.choice(first)} {random.choice(last)}" for _ in range(n)]
messy = []
for nm in names:
    r = rng.random()
    if r < 0.15:
        nm = nm.upper()
    elif r < 0.30:
        nm = nm.lower()
    elif r < 0.45:
        nm = "  " + nm + "  "
    messy.append(nm)
signup = pd.to_datetime("2022-01-01") + pd.to_timedelta(
    rng.integers(0, 1000, n), unit="D"
)
fmt = rng.choice(["%Y-%m-%d", "%d/%m/%Y", "%d-%b-%Y"], n)
signup_txt = [d.strftime(f) for d, f in zip(signup, fmt)]
cust = pd.DataFrame(
    {
        "customer_id": np.arange(1001, 1001 + n),
        "name": messy,
        "email": [
            f"{nm.strip().lower().replace(' ', '.')}{i}@{random.choice(['gmail.com', 'yahoo.com', 'outlook.com'])}"
            for i, nm in enumerate(names)
        ],
        "age": rng.integers(18, 70, n).astype(float),
        "city": rng.choice(cities + ["mumbai", "DELHI", "Banglore"], n),
        "gender": rng.choice(["Male", "Female", "male", "F", "M"], n),
        "signup_date": signup_txt,
        "monthly_income": rng.normal(55000, 18000, n).round(0),
        "phone": [f"+91-{rng.integers(7000000000, 9999999999)}" for _ in range(n)],
    }
)
cust.loc[rng.choice(n, 40, replace=False), "age"] = np.nan
cust.loc[rng.choice(n, 30, replace=False), "monthly_income"] = np.nan
cust.loc[rng.choice(n, 25, replace=False), "city"] = np.nan
cust.loc[rng.choice(n, 20, replace=False), "email"] = np.nan
cust.loc[[5, 90, 250], "age"] = [180, -5, 150]  # wrong ages
cust.loc[[10, 300, 410], "monthly_income"] = [950000, 1200000, 870000]  # outliers
cust = pd.concat(
    [cust, cust.sample(25, random_state=1)], ignore_index=True
)  # duplicates
cust = cust.sample(frac=1, random_state=3).reset_index(drop=True)
cust.to_csv("customers.csv", index=False)

# ---------- 2. products.json ----------
cats = {
    "Electronics": [
        "Headphones",
        "Smartwatch",
        "Power Bank",
        "Bluetooth Speaker",
        "Webcam",
    ],
    "Clothing": ["T-Shirt", "Jeans", "Jacket", "Sneakers", "Cap"],
    "Home": ["Mixer Grinder", "Table Lamp", "Bedsheet", "Water Bottle", "Wall Clock"],
    "Books": ["Python Guide", "Data Science Book", "Novel", "Notebook", "Comic"],
}
prods = []
pid = 1
for c, items in cats.items():
    for it in items:
        prods.append(
            {
                "product_id": 200 + pid,
                "product_name": it,
                "category": c,
                "price": int(rng.integers(150, 6000)),
                "rating": round(float(rng.uniform(3, 5)), 1),
                "in_stock": bool(rng.random() > 0.2),
                "tags": random.sample(["new", "sale", "popular", "premium", "eco"], 2),
            }
        )
        pid += 1
json.dump(prods, open("products.json", "w"), indent=2)
pdf = pd.DataFrame(prods)

# ---------- 3. orders.csv ----------
m = 5000
od = pd.to_datetime("2023-01-01") + pd.to_timedelta(rng.integers(0, 730, m), unit="D")
pids = rng.choice(pdf.product_id, m)
orders = pd.DataFrame(
    {
        "order_id": np.arange(50001, 50001 + m),
        "customer_id": rng.choice(cust.customer_id.unique(), m),
        "product_id": pids,
        "order_date": od.strftime("%Y-%m-%d"),
        "quantity": rng.integers(1, 6, m),
        "payment_method": rng.choice(
            ["UPI", "Card", "COD", "NetBanking"], m, p=[0.45, 0.25, 0.2, 0.1]
        ),
        "status": rng.choice(
            ["Delivered", "Returned", "Cancelled"], m, p=[0.85, 0.08, 0.07]
        ),
    }
)
orders.loc[rng.choice(m, 60, replace=False), "customer_id"] = rng.integers(
    9000, 9100, 60
)  # no match in customers
orders.loc[rng.choice(m, 50, replace=False), "payment_method"] = np.nan
orders.to_csv("orders.csv", index=False)

# ---------- 4. daily_sales.csv (time series) ----------
d = pd.date_range("2023-01-01", "2024-12-31", freq="D")
t = np.arange(len(d))
sales = (
    20000
    + t * 15
    + 4000 * np.sin(2 * np.pi * t / 365)
    + np.where(d.dayofweek >= 5, 5000, 0)
    + rng.normal(0, 1500, len(d))
)
ds = pd.DataFrame(
    {
        "date": d.strftime("%Y-%m-%d"),
        "sales": sales.round(2),
        "visitors": (sales / 40 + rng.normal(0, 40, len(d))).astype(int),
        "ad_spend": rng.normal(3000, 600, len(d)).round(2),
    }
)
ds.loc[rng.choice(len(ds), 15, replace=False), "sales"] = np.nan
ds.to_csv("daily_sales.csv", index=False)

# ---------- 5. employees.xlsx (2 sheets) ----------
e = 200
depts = ["Engineering", "Sales", "HR", "Marketing", "Finance", "Support"]
emp = pd.DataFrame(
    {
        "emp_id": np.arange(1, e + 1),
        "name": [f"{random.choice(first)} {random.choice(last)}" for _ in range(e)],
        "department": rng.choice(depts, e),
        "job_level": rng.choice(
            ["Junior", "Mid", "Senior", "Lead"], e, p=[0.35, 0.35, 0.2, 0.1]
        ),
        "salary": rng.normal(60000, 20000, e).clip(20000).round(-2),
        "join_date": (
            pd.to_datetime("2015-01-01")
            + pd.to_timedelta(rng.integers(0, 3500, e), unit="D")
        ).strftime("%Y-%m-%d"),
        "city": rng.choice(cities, e),
        "performance_score": rng.choice(
            [1, 2, 3, 4, 5], e, p=[0.05, 0.15, 0.4, 0.3, 0.1]
        ),
    }
)
dep = pd.DataFrame(
    {
        "department": depts,
        "head": ["Rajesh", "Sunita", "Anil", "Meena", "Vikram", "Pooja"],
        "budget_lakhs": [500, 300, 80, 150, 120, 100],
    }
)
with pd.ExcelWriter("employees.xlsx") as w:
    emp.to_excel(w, sheet_name="employees", index=False)
    dep.to_excel(w, sheet_name="departments", index=False)

# ---------- 6. reviews.csv (text + imbalanced) ----------
pos = [
    "Great product, loved it!",
    "Excellent quality and fast delivery",
    "Worth every rupee :)",
    "Amazing! Highly recommended",
    "Very good, will buy again",
]
neg = [
    "Bad quality, waste of money!!",
    "Not working after 2 days",
    "Very slow delivery... disappointed",
    "Worst product ever <br>",
    "Terrible. Don't buy",
]
neu = ["It is okay, nothing special", "Average product", "Fine for the price"]
rows = []
for i in range(1500):
    r = rng.random()
    if r < 0.70:
        txt, lab = random.choice(pos), "positive"
    elif r < 0.90:
        txt, lab = random.choice(neg), "negative"
    else:
        txt, lab = random.choice(neu), "neutral"
    extra = random.choice(
        [
            "",
            " http://shop.com/p/12",
            " Contact: abc@mail.com",
            " Order #" + str(rng.integers(10000, 99999)),
            "   ",
        ]
    )
    txt = txt + extra
    if rng.random() < 0.3:
        txt = txt.upper()
    rows.append(
        {
            "review_id": i + 1,
            "product_id": int(rng.choice(pdf.product_id)),
            "review_text": txt,
            "stars": {"positive": 5, "negative": 1, "neutral": 3}[lab],
            "label": lab,
        }
    )
rev = pd.DataFrame(rows)
rev.loc[rng.choice(len(rev), 30, replace=False), "review_text"] = np.nan
rev.to_csv("reviews.csv", index=False)

# ---------- 7. loan_data.csv (ML-ready practice) ----------
L = 3000
age = rng.integers(21, 65, L)
income = rng.normal(50000, 20000, L).clip(10000).round(0)
credit = rng.normal(680, 70, L).clip(300, 850).round(0)
loan_amt = (income * rng.uniform(0.5, 5, L)).round(0)
emp_type = rng.choice(
    ["Salaried", "Self-Employed", "Business", "Student"], L, p=[0.55, 0.2, 0.2, 0.05]
)
edu = rng.choice(["High School", "Graduate", "Postgraduate"], L, p=[0.2, 0.55, 0.25])
score = (credit - 650) / 100 - loan_amt / income / 6 + rng.normal(0, 0.5, L)
default = (score < -1.2).astype(int)
loan = pd.DataFrame(
    {
        "loan_id": np.arange(1, L + 1),
        "age": age.astype(float),
        "income": income,
        "credit_score": credit,
        "loan_amount": loan_amt,
        "employment_type": emp_type,
        "education": edu,
        "city": rng.choice(cities, L),
        "has_property": rng.choice(["Yes", "No"], L),
        "defaulted": default,
    }
)
loan.loc[rng.choice(L, 150, replace=False), "income"] = np.nan
loan.loc[rng.choice(L, 100, replace=False), "age"] = np.nan
loan.loc[rng.choice(L, 80, replace=False), "education"] = np.nan
loan.loc[rng.choice(L, 10, replace=False), "loan_amount"] = (
    loan.loan_amount.max() * 5
)  # outliers
loan.to_csv("loan_data.csv", index=False)

# ---------- 8. big_transactions.csv (speed / memory) ----------
N = 300_000
big = pd.DataFrame(
    {
        "txn_id": np.arange(N),
        "user_id": rng.integers(1, 5000, N),
        "amount": rng.exponential(800, N).round(2),
        "category": rng.choice(
            ["Food", "Travel", "Shopping", "Bills", "Fuel", "Health"], N
        ),
        "city": rng.choice(cities, N),
        "status": rng.choice(["success", "failed"], N, p=[0.97, 0.03]),
        "timestamp": (
            pd.to_datetime("2024-01-01")
            + pd.to_timedelta(rng.integers(0, 365 * 24 * 3600, N), unit="s")
        ).strftime("%Y-%m-%d %H:%M:%S"),
    }
)
big.to_csv("big_transactions.csv", index=False)

# ---------- 9. shop.db (SQL) ----------
con = sqlite3.connect("shop.db")
cust.drop_duplicates("customer_id").to_sql(
    "customers", con, index=False, if_exists="replace"
)
pdf.drop(columns="tags").to_sql("products", con, index=False, if_exists="replace")
orders.to_sql("orders", con, index=False, if_exists="replace")
con.close()
print("done")
