import numpy as np
import pandas as pd
import os

# 1
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, "data_roti.csv")
df = pd.read_csv(csv_path, skipinitialspace=True)

Q = df["jumlah_terjual"].values
P = df["harga_jual"].values


# 2
kemiringan, titik_potong = np.polyfit(Q, P, 1)
a = titik_potong
b = -kemiringan
print(f"Info: The maximum price a buyer is willing to pay is Rp {a:,.0f}\n")
print(f"Price Function: P(Q) = {a:.0f} - {b:.2f}Q")

while True:
    try:
        FC = float(input("Enter daily fixed costs (e.g., rent, utilities, wages) in IDR:  "))  
        VC = float(input("Enter variable production cost per 1 bread unit in IDR:  "))  

        if VC <= 0:
            print("[ERROR] The material cost cannot be zero or negative. Please try again!")
        elif VC >= a:
            print(f"[WARNING] Material cost (Rp {VC:,.0f}) is too high! It must be lower than the maximum market price (Rp {a:,.0f}).")
        elif FC < 0:
            print("[ERROR] Fixed costs cannot be negative. Please try again!")
        else:
            break
    except ValueError:
        print("[ERROR] Invalid input. Please enter numeric values for costs.")
        

# 3
Q_optimal = (a - VC) / (2 * b) # Quantity Equation
P_optimal = a - (b * Q_optimal) # Profit Equation
profit_maksimal = (P_optimal * Q_optimal) - (FC + VC * Q_optimal) # Maximize Profit Equation

print("\n--- DERIVATIVE OPTIMIZATION RESULTS ---")
print(f"Optimal Production Target  : {round(Q_optimal)} bread / day")
print(f"Optimal Selling Price      : Rp {round(P_optimal):,}")
print(f"Maximum Profit Estimate    : Rp {round(profit_maksimal):,} / day")