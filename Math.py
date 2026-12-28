import numpy as np
import pandas as pd
import os


def calculate(df):
    if isinstance(df, str):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        csv_path = os.path.join(base_dir, "data_roti.csv")
        df = pd.read_csv(csv_path, skipinitialspace=True)
    df.columns = df.columns.str.strip()  


    Q = (
        df["jumlah_terjual"]
        .astype(str)
        .str.replace(r"[^\d]", "", regex=True)
        .astype(float)
        .values
    )
    P = (
        df["harga_jual"]
        .astype(str)
        .str.replace(r"[^\d]", "", regex=True)
        .astype(float)
        .values
    )

    kemiringan, titik_potong = np.polyfit(Q, P, 1)
    a = titik_potong
    b = -kemiringan

    if b <= 0:
        raise ValueError(
            "Invalid market pattern: Higher prices must correspond to lower sales volume in your CSV."
        )
    return a, b


        

def optimal(a, b, FC, VC, tax=0.0, oven_capacity=None):
    tax_rate = tax
    effective_multiplier = 1 - tax_rate
    Q_ideal = (effective_multiplier * a - VC) / (2 * effective_multiplier * b)
    

    oven_limited = False
    if oven_capacity is not None and Q_ideal > oven_capacity:
        Q_optimal = oven_capacity
        oven_limited = True
    else:
        Q_optimal = Q_ideal

    P_optimal = a - (b * Q_optimal)

    gross_revenue = P_optimal * Q_optimal
    tax_amount = gross_revenue * tax_rate
    total_cost = FC + (VC * Q_optimal) + tax_amount
    net_profit = gross_revenue - total_cost

    net_price_per_unit = P_optimal * effective_multiplier
    margin_per_unit = net_price_per_unit - VC

    if margin_per_unit > 0:
        bep_units = FC / margin_per_unit
    else:
        bep_units = 0

    return {
        "Q_ideal": round(Q_ideal),
        "Q_optimal": round(Q_optimal),
        "P_optimal": round(P_optimal),
        "gross_revenue": round(gross_revenue),
        "tax_amount": round(tax_amount),
        "total_cost": round(total_cost),
        "net_profit": round(net_profit),
        "bep_units": round(bep_units),
        "oven_limited": oven_limited,
    }
    
