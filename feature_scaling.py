import pandas as pd
from sklearn.preprocessing import StandardScaler

data = {
    'Age': [25, 32, 47, 51, 28],
    'Salary': [50000, 65000, 120000, 85000, 52000]
}
df = pd.DataFrame(data)

print("--- ORIGINAL DATASET (Different Scales) ---")
print(df)
print("\n")

# Initialize the StandardScaler
scaler = StandardScaler()

# Fit and Transform the data
scaled_data = scaler.fit_transform(df)

df_scaled = pd.DataFrame(scaled_data, columns=df.columns)

print("--- SCALED DATASET (Ready for AI) ---")
print(df_scaled)
print("\n")

print("Notice how both Age and Salary are now roughly between -2 and +2!")
print("The mathematical relationship between the rows is preserved, but the giant numbers are gone.")