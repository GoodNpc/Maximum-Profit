from Math import optimal

def run_what_if(
    a,
    b,
    base_FC,
    base_VC,
    base_tax=0.0,
    base_oven=None,
    vc_change_pct=0.0,
    fc_change_pct=0.0,
    new_tax=None,
    new_oven=None,
):
    """
    Membandingkan Kondisi Normal (Baseline) vs Kondisi Simulasi (What-If)
    dengan memanggil ulang fungsi optimal() dari Math.py.
    """
    # 1. Hitung Kondisi Normal (Baseline)
    baseline = optimal(
        a, b, base_FC, base_VC, tax=base_tax, oven_capacity=base_oven
    )

    # 2. Hitung Angka Baru Berdasarkan Perubahan Skenario
    sim_VC = base_VC * (1 + (vc_change_pct / 100.0))
    sim_FC = base_FC * (1 + (fc_change_pct / 100.0))
    sim_tax = base_tax if new_tax is None else new_tax
    sim_oven = base_oven if new_oven is None else new_oven

    # Cek pengaman jika kenaikan VC membuat modal >= batas harga pasar (a)
    if sim_VC >= a:
        return {
            "viable": False,
            "reason": f"Simulated unit cost (IDR {sim_VC:,.0f}) exceeds market price ceiling (IDR {a:,.0f}).",
            "baseline": baseline,
        }

    # 3. Hitung Kondisi Simulasi menggunakan mesin yang sama di Math.py
    simulated = optimal(
        a, b, sim_FC, sim_VC, tax=sim_tax, oven_capacity=sim_oven
    )

    # 4. Hitung Selisih (Delta) antara Simulasi dan Kondisi Normal
    profit_diff = simulated["net_profit"] - baseline["net_profit"]
    qty_diff = simulated["Q_optimal"] - baseline["Q_optimal"]
    price_diff = simulated["P_optimal"] - baseline["P_optimal"]

    return {
        "viable": True,
        "baseline": baseline,
        "simulated": simulated,
        "sim_VC": round(sim_VC),
        "sim_FC": round(sim_FC),
        "profit_diff": profit_diff,
        "qty_diff": qty_diff,
        "price_diff": price_diff,
    }

if __name__ == "__main__":
    from Math import calculate

    a, b = calculate("data_roti.csv")
    hasil = run_what_if(
        a, b, base_FC=166667, base_VC=10000, base_tax=0.005, vc_change_pct=20
    )
    print("Normal Profit   :", hasil["baseline"]["net_profit"])
    print(
        "Simulated Profit:",
        hasil["simulated"]["net_profit"],
        f"({hasil['profit_diff']:+,})",
    )