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
# Summarize by cleaned plan.
gym_c = gym.copy()
gym_c["plan"] = gym_c["plan"].str.strip().str.title()
plan_summary_c = (
    gym_c.groupby("plan")
    .agg(
        members=("member", "count"),
        avg_age=("age", lambda values: round(values.mean(), 1)),
        total_fee=("fee", "sum"),
    )
    .sort_values("total_fee", ascending=False)
)
print("\nc) Plan summary")
print(plan_summary_c)
# Output:
#           members  avg_age  total_fee
# plan
# Platinum        2     32.5      10000
# Gold            3     26.3       9000
# Silver          3     31.0       4500