import pandas as pd
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(df.head()) # top 5 rows

# EXERCISE 1: Q1 Revenue by region
import matplotlib.pyplot as plt
by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
by_region = by_region.sort_values("revenue", ascending=False)
plt.figure(figsize=(10,5))
plt.bar(by_region["region"], by_region["revenue"], color= "#fbbf24")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()
top = by_region.iloc[0]
print(f"{top['region']} was the top region with ${top['revenue']:,.2f} in revenue.")
# South was the top region with $600,986.69 in revenue.

# EXERCISE 2: Q2 Monthly revenue trend
df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum().reset_index()
plt.figure(figsize=(10,5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="#fbbf24")
plt.xticks(range(1, 13), ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()
peak = monthly.loc[monthly["revenue"].idxmax()]
pct_above = (peak["revenue"] / monthly["revenue"].mean() - 1) * 100
print(f"Month {int(peak['month'])} was the peak at ${peak['revenue']:,.2f}, {pct_above:.1f}% above the monthly average.")
# Month 12 was the peak at $200,429.03, 25.9% above the monthly average.

# EXERCISE 3: Q3 Order size distribution
plt.figure(figsize=(10,5))
plt.hist(df["revenue"], bins=20, color="#fbbf24", edgecolor="black")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()
print("Median:", df["revenue"].median(), "Mean:", df["revenue"].mean())
# The distribution is right-skewed because the mean ($412.69) is much higher than the median ($144.48),
# so a few large orders pull the mean up. An analyst should use the median to describe a typical order.

# EXERCISE 4: Q4 Your own business question
cat = df.groupby("product_category")["revenue"].sum().sort_values().reset_index()
plt.figure(figsize=(10,5))
plt.barh(cat["product_category"], cat["revenue"], color="#fbbf24")
plt.title("Total Revenue by Product Category")
plt.xlabel("Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()
# Chart choice: horizontal bar chart, since categories are discrete and sorting them makes the ranking easy to read.

# EXERCISE 5: Seaborn version of Q1
import seaborn as sns
plt.figure(figsize=(10,5))
sns.barplot(data=by_region, x="region", y="revenue", color="#fbbf24")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q5_seaborn.png", dpi=150)
plt.show()
# Difference: Seaborn needed less code (it takes the DataFrame and column names directly) and looked cleaner by default.

# EXERCISE 6: Multiple aggregations
# "count" counts non-blank values
by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index() 
by_region["aov"] = by_region["revenue"] / by_region["order_id"] 
print(by_region.sort_values("aov", ascending=False))
# South has the most orders (1439). North has the highest average order value ($457.37).

# Self-assessment questions
# 1. Q1, Q3, and Q4 are easy to read in 10 seconds because the titles and labels state what is shown and the bars are
#    sorted. Q2 is slightly harder since the peak is only obvious from the line, so I would add a label on the peak
#    month. I would also format the y-axes with dollar signs and commas instead of raw numbers like 600000.
# 2. Q1: South drove $600,986.69 in revenue, which is 28.2% above the average region ($468,613.55).
#    Q2: December drove $200,429.03 in revenue, which is 25.9% above the average month.
#    Q3: The median order was $144.48 while the mean was $412.69, which is 185.7% above the median because
#    the distribution is right-skewed.
# 3. The hardest parts were Q2 (using dt.month instead of month_name so the months plot in order) and keeping
#    by_region as a DataFrame instead of overwriting it with a groupby object. Installing matplotlib and seaborn
#    was also a hurdle. For the capstone I need to plan the order of the code so variables are not overwritten.