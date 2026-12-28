from Math import calculate, optimal
from oven import daily_oven_capacity
import streamlit as st
from whatif import run_what_if
import numpy as np
import plotly.graph_objects as go
import pandas as pd

def format_idr(angka):
    return f"{round(angka):,}".replace(",", ".")


with st.expander(
    "📂 Upload Your Own Bakery Sales Data (CSV) — Optional", expanded=False
):
    st.markdown(
        "Upload a `.csv` file with two columns: **`jumlah_terjual`** and **`harga_jual`**."
    )
    uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

# 2. BARU periksa isinya di bawahnya:
if uploaded_file is not None:
    try:
        uploaded_file.seek(0)
        user_df = pd.read_csv(
            uploaded_file, sep=None, engine="python", skipinitialspace=True
        )
        user_df.columns = user_df.columns.str.strip()  
        a, b = calculate(user_df)
        st.success(
            f"✅ Custom dataset loaded! ({len(user_df.dropna())} records | Market Ceiling a = IDR {format_idr(a)})"
        )
    except Exception as e:
        st.error(
            f"⚠️ Could not use uploaded CSV: {e}. Reverting to default dataset."
        )
        a, b = calculate("data_roti.csv")
else:
    a, b = calculate("data_roti.csv")





# 1. Konfigurasi Halaman Web
st.set_page_config(page_title="Bakery Profit Optimizer", layout="wide")
st.title("🥐 Smart Bakery Profit & Pricing Optimizer")
st.markdown(
    "Optimize daily bread production and pricing using **Linear Regression & Differential Calculus**."
)
st.markdown(f"**Market Price Ceiling (a)**: IDR {format_idr(a)} | **Slope (b)**: {b:.4f}")
st.divider()

# 2. Area Input Utama (3 Kolom Sejajar di Halaman Utama)
st.subheader("⚙️ Bakery Operational & Tax Configuration")
in_col1, in_col2, in_col3 = st.columns(3, gap="large")

with in_col1:
    st.markdown("**1. Operational Costs**")
    monthly_fc = st.number_input(
        "Monthly Fixed Costs (IDR)", min_value=0, value=0, step=100000,
    )
    FC = monthly_fc / 30
    st.caption(f"Converted Daily Fixed Cost: **IDR {FC:,.0f} / day**")

    VC = st.number_input(
        "Unit Variable Cost per Bread (IDR)",
        min_value=100,
        value=100,
        step=500,
    )

with in_col2:
    st.markdown("**2. Oven Capacity**")
    oven_input = st.number_input(
        "Daily Oven Capacity (0 = Unlimited)", min_value=0, value=0, step=10
    )

    with st.expander("Need help calculating daily oven capacity?"):
        b_batch = st.number_input("Breads per batch", min_value=1, value=1)
        b_min = st.number_input("Minutes per batch", min_value=1, value=1)
        b_hours = st.number_input("Operating hours", min_value=1, value=1)
        calc_cap = daily_oven_capacity(b_batch, b_min, b_hours)
        st.info(f"Calculated Capacity: **{calc_cap} units/day**")

    oven_capacity = None if oven_input == 0 else oven_input

with in_col3:
    st.markdown("**3. Indonesian Tax Schemes**")
    tax_pph = st.checkbox("PPh Final UMKM (0.5%)")
    tax_pb1 = st.checkbox("PB1 Bakery Cafe Tax (10%)")
    total_tax = (0.005 if tax_pph else 0.0) + (0.10 if tax_pb1 else 0.0)
    st.caption(f"Total Applied Tax Rate: **{total_tax * 100:.1f}%**")

with st.expander("Need help calculating unit variable cost (VC)?"):
        dough_cost = st.number_input(
            "Dough & ingredients per bread (IDR)",
            min_value=0,
            value=6000,
            step=500,
        )
        filling_cost = st.number_input(
            "Filling / topping per bread (IDR)",
            min_value=0,
            value=2500,
            step=500,
        )
        packaging_cost = st.number_input(
            "Packaging per bread (IDR)", min_value=0, value=1500, step=100
        )
        st.info(
            f"Total Unit Cost (VC): **IDR {format_idr(dough_cost + filling_cost + packaging_cost)} / bread**"
        )

st.divider()


if VC >= a:
    st.error(
        f"⚠️ Unit cost (IDR {VC:,.0f}) exceeds the market price ceiling (IDR {a:,.0f}). Production is unprofitable!"
    )
    res = optimal(a, b, FC, VC, tax=total_tax, oven_capacity=oven_capacity)
else:
    res = optimal(a, b, FC, VC, tax=total_tax, oven_capacity=oven_capacity)

    st.subheader("📊 Optimal Production & Pricing Results")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Target Production", f"{res['Q_optimal']} units/day")
    col2.metric("Optimal Price", f"IDR {res['P_optimal']:,}")
    col3.metric("Break-Even (BEP)", f"{res['bep_units']} units")
    col4.metric("Max Net Profit", f"IDR {res['net_profit']:,}/day")

    if res["oven_limited"]:
        st.warning(
            f"⚠️ Production is capped at {oven_capacity} units due to your daily oven limit (Ideal mathematical target: {res['Q_ideal']} units)."
        )

st.divider()
st.caption(
    "**Disclaimer:** All projections are calculated on a **daily operational scale** derived from historical sales regression. "
    "Results represent theoretical mathematical optima assuming linear price elasticity and do not account for unsold perishable waste or sudden market shifts."
)

if res["net_profit"] < 0:
        loss_daily = abs(res["net_profit"])
        # Hitung berapa FC bulanan atau VC per roti yang harus dikurangi agar impas (Profit = 0)
        target_monthly_fc = max(0, (FC - loss_daily) * 30)
        vc_reduction_needed = (
            loss_daily / res["Q_optimal"] if res["Q_optimal"] > 0 else 0
        )
        target_vc = max(0, VC - vc_reduction_needed)

        st.error(
            f"🚨 **Actionable Recovery Plan (Current Loss: IDR {format_idr(loss_daily)} / day)**\n\n"
            f"Your current cost structure cannot reach break-even under existing market demand. To reach **Break-Even (IDR 0)**, choose one of these adjustments:\n"
            f"- **Option 1 (Cut Fixed Costs):** Reduce monthly fixed costs from **IDR {format_idr(monthly_fc)}** down to **IDR {format_idr(target_monthly_fc)} / month** (save IDR {format_idr(loss_daily)}/day).\n"
            f"- **Option 2 (Optimize Recipe / Supplier):** Reduce unit variable cost (`VC`) from **IDR {format_idr(VC)}** down to **IDR {format_idr(target_vc)} / bread** (save IDR {format_idr(vc_reduction_needed)}/unit).\n"
            f"- **Option 3 (Check Oven Limit):** If your production is capped by a small oven, increasing oven capacity can spread fixed costs across more units."
        )

st.divider()

    # 4. Bagian Simulasi What-If (Slider Kenaikan/Penurunan Bahan Baku)
st.subheader("🔮 What-If Cost Simulator")
st.markdown(
        "Simulate how total ingredient price fluctuations affect your optimal production and profit."
    )

vc_change_pct = st.slider(
        "Ingredient Cost (VC) Change (%)",
        min_value=-50,
        max_value=100,
        value=0,
        step=5,
        help="Slide left (-) for cheaper supplier prices, slide right (+) for ingredient inflation.",
    )

wf = run_what_if(
        a,
        b,
        FC,
        VC,
        base_tax=total_tax,
        base_oven=oven_capacity,
        vc_change_pct=vc_change_pct,
    )

if not wf["viable"]:
        st.error(f"⚠️ Unprofitable Scenario: {wf['reason']}")
else:
        wf_col1, wf_col2, wf_col3, wf_col4 = st.columns(4)
        wf_col1.metric(
            "Simulated Unit Cost",
            f"IDR {format_idr(wf['sim_VC'])}",
            delta=f"{vc_change_pct:+d}%",
            delta_color="inverse",
        )
        wf_col2.metric(
            "Adjusted Production",
            f"{wf['simulated']['Q_optimal']} units/day",
            delta=f"{wf['qty_diff']:+d} units",
        )
        wf_col3.metric(
            "Adjusted Price",
            f"IDR {format_idr(wf['simulated']['P_optimal'])}",
            delta=f"IDR {format_idr(wf['price_diff'])}",
            delta_color="off",
        )
        wf_col4.metric(
            "Simulated Net Profit",
            f"IDR {format_idr(wf['simulated']['net_profit'])}/day",
            delta=f"IDR {format_idr(wf['profit_diff'])}",
        )

st.divider()

st.subheader("📈 Profit Curve Visualization")
st.markdown(
        "Hover over the curve to inspect exact daily profit at any production quantity."
    )

max_q = int(a / b)
q_range = np.linspace(0, max_q, 200)
p_base = a - (b * q_range)
profit_base = (p_base * q_range * (1 - total_tax)) - (FC + VC * q_range)

fig = go.Figure()

    # Kurva Profit Utama (Baseline)
fig.add_trace(
        go.Scatter(
            x=q_range,
            y=profit_base,
            mode="lines",
            name="Baseline Profit Curve",
            line=dict(color="#2E86C1", width=3),
            hovertemplate="Production: %{x:.0f} units<br>Net Profit: IDR %{y:,.0f}<extra></extra>",
        )
    )

    # Penanda Titik Puncak Optimal
fig.add_trace(
        go.Scatter(
            x=[res["Q_optimal"]],
            y=[res["net_profit"]],
            mode="markers+text",
            name="Optimal Target",
            marker=dict(color="#1B4F72", size=12, symbol="star"),
            text=[
                f"Optimal: {res['Q_optimal']} units (IDR {format_idr(res['net_profit'])})"
            ],
            textposition="top center",
            hovertemplate="Optimal Production: %{x:.0f} units<br>Max Profit: IDR %{y:,.0f}<extra></extra>",
        )
    )

    # Kurva Pembanding What-If (Muncul otomatis jika slider digeser != 0)
if vc_change_pct != 0 and wf["viable"]:
        sim_vc_val = wf["sim_VC"]
        profit_sim = (p_base * q_range * (1 - total_tax)) - (
            FC + sim_vc_val * q_range
        )
        fig.add_trace(
            go.Scatter(
                x=q_range,
                y=profit_sim,
                mode="lines",
                name=f"What-If Curve (VC {vc_change_pct:+d}%)",
                line=dict(color="#E67E22", width=2.5, dash="dash"),
                hovertemplate="Production: %{x:.0f} units<br>Simulated Profit: IDR %{y:,.0f}<extra></extra>",
            )
        )
        fig.add_trace(
            go.Scatter(
                x=[wf["simulated"]["Q_optimal"]],
                y=[wf["simulated"]["net_profit"]],
                mode="markers",
                name="Simulated Optimal",
                marker=dict(color="#BA4A00", size=10),
                hovertemplate="Simulated Target: %{x:.0f} units<br>Simulated Profit: IDR %{y:,.0f}<extra></extra>",
            )
        )

    # Garis Titik Impas (IDR 0) & Batas Kapasitas Oven
fig.add_hline(
        y=0,
        line_dash="dot",
        line_color="gray",
        annotation_text="Break-Even Line (IDR 0)",
    )
if oven_capacity is not None and oven_capacity < max_q:
        fig.add_vline(
            x=oven_capacity,
            line_dash="dashdot",
            line_color="#E74C3C",
            annotation_text=f"Oven Limit ({oven_capacity} units)",
        )

    # Membuat latar belakang grafik transparan agar menyatu mulus dengan latar web
fig.update_layout(
        xaxis_title="Daily Production Quantity (units / day)",
        yaxis_title="Daily Net Profit (IDR)",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        hovermode="x unified",
        legend=dict(
            orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1
        ),
        margin=dict(l=20, r=20, t=40, b=20),
    )

st.plotly_chart(fig, use_container_width=True)