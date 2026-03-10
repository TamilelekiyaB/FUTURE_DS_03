import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1. Load Dataset
# -----------------------------
df = pd.read_csv("marketing_funnel_data.csv")

print("\nDataset Preview:")
print(df.head())

# -----------------------------
# 2. Funnel Stage Counts
# -----------------------------
stage_counts = df['Stage'].value_counts().sort_index()

print("\nFunnel Stage Counts:")
print(stage_counts)

# -----------------------------
# 3. Conversion Rate Calculation
# -----------------------------
stages = ['Visit', 'Lead', 'Opportunity', 'Customer']
conversion_rates = {}

for i in range(len(stages)-1):
    current_stage = len(df[df['Stage'] == stages[i]])
    next_stage = len(df[df['Stage'] == stages[i+1]])
    
    if current_stage > 0:
        conversion = (next_stage / current_stage) * 100
    else:
        conversion = 0
        
    conversion_rates[f"{stages[i]} → {stages[i+1]}"] = conversion

print("\nConversion Rates:")
for k, v in conversion_rates.items():
    print(f"{k}: {v:.2f}%")

# -----------------------------
# 4. Drop-off Analysis
# -----------------------------
drop_off = {}

for i in range(len(stages)-1):
    current_stage = len(df[df['Stage'] == stages[i]])
    next_stage = len(df[df['Stage'] == stages[i+1]])
    
    drop = current_stage - next_stage
    drop_off[f"{stages[i]} → {stages[i+1]}"] = drop

print("\nDrop-off Counts:")
for k, v in drop_off.items():
    print(f"{k}: {v}")

# -----------------------------
# 5. Channel Performance
# -----------------------------
channel_conversion = df[df['Stage'] == 'Customer'].groupby('Channel').size()

print("\nCustomers by Marketing Channel:")
print(channel_conversion)

# -----------------------------
# 6. Funnel Visualization
# -----------------------------
plt.figure()

stage_counts.plot(kind='bar')

plt.title("Marketing Funnel Stages")
plt.xlabel("Funnel Stage")
plt.ylabel("Number of Users")

plt.show()

# -----------------------------
# 7. Channel Performance Chart
# -----------------------------
plt.figure()

channel_conversion.plot(kind='bar')

plt.title("Customer Conversion by Channel")
plt.xlabel("Marketing Channel")
plt.ylabel("Number of Customers")

plt.show()

print("\nFunnel Analysis Completed Successfully")