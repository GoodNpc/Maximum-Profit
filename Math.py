import numpy as np
import pandas as pd
import os


def calculate(csv_filename="data_roti.csv"):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "data_roti.csv")
    df = pd.read_csv(csv_path, skipinitialspace=True)
    Q = df["jumlah_terjual"].values
    P = df["harga_jual"].values

    kemiringan, titik_potong = np.polyfit(Q, P, 1)
    a = titik_potong
    b = -kemiringan
    return a, b

        

def optimal(a, b, FC, VC, tax=0.0):
    tax_rate = tax
    effective_multiplier = 1 - tax_rate
    Q_optimal = (effective_multiplier * a - VC) / (2 * effective_multiplier * b)
    P_optimal = a - (b * Q_optimal)

    gross_revenue = P_optimal * Q_optimal
    tax_amount = gross_revenue * tax_rate
    total_cost = FC + (VC * Q_optimal) + tax_amount
    net_profit = gross_revenue - total_cost

    return {
        "Q_optimal": round(Q_optimal),
        "P_optimal": round(P_optimal),
        "gross_revenue": round(gross_revenue),
        "tax_amount": round(tax_amount),
        "total_cost": round(total_cost),
        "net_profit": round(net_profit),
    }
    
