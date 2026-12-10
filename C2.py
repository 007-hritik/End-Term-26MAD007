import pandas as pd;
import numpy as np;
gym=pd.DataFrame({
    'member':     ['Riya', 'Aman', 'Kunal', 'Sana', 'Dev', 'Isha', 'Neel', 'Tara'],
    'plan':       [' Gold', 'silver', 'GOLD', 'Silver', 'platinum', 'gold', 'Silver', 'Platinum'],
    'fee':        [3000, 1500, 3000, 1500, 5000, 3000, 1500, 5000],
    'visits':     [22, 10, np.nan, 15, 28, np.nan, 8, 25],
    'join_date':  ['2026-07-05', '2026-07-18', '2026-08-02', '2026-08-20', '2026-09-01', '2026-09-15', '2026-10-03', '2026-10-21'],
    'age':        [24, 31, 28, 22, 35, 27, 40, 30]
})

# Work through the additional transformations using a fresh copy.
gym_e = gym.copy()
gym_e["plan"] = gym_e["plan"].str.strip().str.title()

# 1-2) Clean plans and fill missing visits with each plan's median.
missing_visits = gym_e["visits"].isna()
plan_visit_medians = gym_e.groupby("plan")["visits"].transform("median")
gym_e.loc[missing_visits, "visits"] = plan_visit_medians[missing_visits]
filled_members = gym_e.loc[missing_visits, ["member", "visits"]]
print("\n(2) Members whose visits were filled")
print(filled_members)
# Output:
#         member  visits
# 2       Kunal    22.0
# 5        Isha    22.0


# 3) Convert join dates and calculate membership month and days through Dec 1, 2026.
gym_e["join_date"] = pd.to_datetime(gym_e["join_date"])
gym_e["join_month"] = gym_e["join_date"].dt.month_name()
gym_e["days_member"] = (pd.Timestamp("2026-12-01") - gym_e["join_date"]).dt.days
print("\n(3) Join month and days as of 2026-12-01")
print(gym_e[["member", "join_month", "days_member"]].to_string(index=False))
# Output:
# member join_month  days_member
#   Riya       July          149
#   Aman       July          136
#  Kunal     August          121
#   Sana     August          103
#    Dev  September           91
#   Isha  September           77
#   Neel    October           59
#   Tara    October           41

# 4) Calculate fee per visit (division), then summarize by plan.
gym_e["fee_per_visit"] = (gym_e["fee"] / gym_e["visits"]).round(2)
print("\n(4) Fee per visit")
print(gym_e[["member", "fee_per_visit"]].to_string(index=False))
# Output:
# member  fee_per_visit
#   Riya         136.36
#   Aman         150.00
#  Kunal         136.36
#   Sana         100.00
#    Dev         178.57
#   Isha         136.36
#   Neel         187.50
#   Tara         200.00

plan_summary_e = (
    gym_e.groupby("plan")
    .agg(
        members=("member", "count"),
        avg_visits=("visits", "mean"),
        total_fee=("fee", "sum"),
    )
    .sort_values("total_fee", ascending=False)
)
print("\nPlan summary")
print(plan_summary_e)
# Output:
#           members  avg_visits  total_fee
# plan
# Platinum        2        26.5      10000
# Gold            3        22.0       9000
# Silver          3        11.0       4500



# 5) Count members by join month and plan.
member_pivot = pd.pivot_table(
    gym_e,
    index="join_month",
    columns="plan",
    values="member",
    aggfunc="count",
    fill_value=0,
)
print("\n(5) Members by join month and plan")
print(member_pivot)
# Output:
# plan        Gold  Platinum  Silver
# join_month
# August         1         0       1
# July           1         0       1
# October        0         1       1
# September      1         1       0