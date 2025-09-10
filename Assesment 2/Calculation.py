import pandas as pd

# this is for reading csv files
df_bats = pd.read_csv("dataset1.csv")
df_rats = pd.read_csv("dataset2.csv")

df_bats['start_time'] = pd.to_datetime(df_bats['start_time'], errors='coerce', dayfirst=True)
df_rats['time'] = pd.to_datetime(df_rats['time'], errors='coerce', dayfirst=True)

# mean calculations
dataset1 = {
    "total_bat_landings": len(df_bats),
    "avg_seconds_after_rat_arrival": df_bats["seconds_after_rat_arrival"].mean(), 
    "bat_risk_rate": df_bats["risk"].mean(), 
    "bat_reward_rate": df_bats["reward"].mean()
}

dataset2 = {
    "total_periods": len(df_rats), 
    "avg_rat_arrivals": df_rats["rat_arrival_number"].mean(), 
    "avg_bat_landings_per_period": df_rats["bat_landing_number"].mean(),
    "avg_food_availability": df_rats["food_availability"].mean()
}
print(" Dataset1 Summary ")
print(f"Total bat landings observed: {dataset1['total_bat_landings']}")
print(f"On average, bats landed {dataset1['avg_seconds_after_rat_arrival']:.2f} seconds after rats arrived.")
print(f"Risk rate (proportion of risky landings): {dataset1['bat_risk_rate']:.2f}")
print(f"Reward rate (proportion of successful landings): {dataset1['bat_reward_rate']:.2f}")
print(" Dataset2 Summary ")
print(f"Total observation periods (30 minutes each): {dataset2['total_periods']}")
print(f"Average number of rat arrivals per period: {dataset2['avg_rat_arrivals']:.2f}")
print(f"Average number of bat landings per period: {dataset2['avg_bat_landings_per_period']:.2f}")
print(f"Average food availability score: {dataset2['avg_food_availability']:.2f}")