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


# a) Clean plan names and count members by plan.
gym_a = gym.copy()
gym_a["plan"] = gym_a["plan"].str.strip().str.title()
plan_counts = gym_a["plan"].value_counts()
print("\na) Member count by plan")
print(plan_counts)
# Output:
# Gold        3
# Silver      3
# Platinum    2

# b) Fill missing visits with the overall median.
gym_b = gym.copy()
visits_median = gym_b["visits"].median()
gym_b["visits"] = gym_b["visits"].fillna(visits_median)
visits_mean_after_fill = gym_b["visits"].mean()
print("\nb) Overall median visits:", visits_median)
print("   Mean visits after filling:", visits_mean_after_fill)
# Output:
# Overall median visits: 18.5
# Mean visits after filling: 18.125
