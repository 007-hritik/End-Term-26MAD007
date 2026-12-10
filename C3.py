
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent
gym=pd.DataFrame({
    'member':     ['Riya', 'Aman', 'Kunal', 'Sana', 'Dev', 'Isha', 'Neel', 'Tara'],
    'plan':       [' Gold', 'silver', 'GOLD', 'Silver', 'platinum', 'gold', 'Silver', 'Platinum'],
    'fee':        [3000, 1500, 3000, 1500, 5000, 3000, 1500, 5000],
    'visits':     [22, 10, np.nan, 15, 28, np.nan, 8, 25],
    'join_date':  ['2026-07-05', '2026-07-18', '2026-08-02', '2026-08-20', '2026-09-01', '2026-09-15', '2026-10-03', '2026-10-21'],
    'age':        [24, 31, 28, 22, 35, 27, 40, 30]
})

#one 2x2 figure using the cleaned DataFrame from C2(a)-(b).
fig, axes = plt.subplots(2, 2, figsize=(12, 9))
fee_by_plan = gym.groupby("plan")["fee"].sum().sort_values(ascending=False)
axes[0, 0].bar(fee_by_plan.index, fee_by_plan.values)
axes[0, 0].set_title("Total Fee per Plan")
axes[0, 0].set_xlabel("Plan")
axes[0, 0].set_ylabel("Total Fee")

sns.histplot(data=gym, x="age", ax=axes[0, 1], color="C0")
axes[0, 1].set_title("Age Distribution")
axes[0, 1].set_xlabel("Age")

sns.scatterplot(data=gym, x="age", y="visits", hue="plan", ax=axes[1, 0])
axes[1, 0].set_title("Age vs Visits by Plan")
axes[1, 0].set_xlabel("Age")
axes[1, 0].set_ylabel("Visits")

sns.boxplot(data=gym, x="plan", y="visits", ax=axes[1, 1])
axes[1, 1].set_title("Visits per Plan")
axes[1, 1].set_xlabel("Plan")
axes[1, 1].set_ylabel("Visits")

fig.tight_layout()
fig.savefig(ROOT / "gym_report.png", dpi=160)
plt.close(fig)

total_fee = gym.groupby("plan")["fee"].sum()
avg_visits = gym.groupby("plan")["visits"].mean()
print("\\n(f) — Highest total fee:", total_fee.idxmax(), int(total_fee.max()))
print("\\n — Highest average visits:", avg_visits.idxmax(), round(avg_visits.max(), 2))
print("\\nSaved gym_cleaned_C2.csv and gym_report.png")


#output
'''
(b) — Members filled and values:
member plan  filled_visits
 Kunal Gold           22.0
  Isha Gold           22.0
\n(d) — Plan summary:
          members  avg_visits  total_fee
plan                                    
Platinum        2        26.5      10000
Gold            3        22.0       9000
Silver          3        11.0       4500
\n(e) — Join month x plan member count:
plan        Gold  Platinum  Silver
join_month                        
July           1         0       1
August         1         0       1
September      1         1       0
October        0         1       1
November       0         0       0
December       0         0       0
\n(f) — Highest total fee: Platinum 10000
(f) — Highest average visits: Platinum 26.5

'''