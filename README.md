# 🥐 Smart Bakery Profit & Pricing Optimizer

An interactive web application built for **Cosmo Hacks 2026** (*Tech for Student & Community Life*) that helps local community bakeries and student-run food businesses optimize daily bread production and pricing using **Linear Regression** and **Differential Calculus**.

🔗 **Live App:** https://we8jso5ryp4pdkna8duqgn.streamlit.app/

---

## 📌 Overview
Small local bakeries often rely on guesswork to decide how many loaves to bake and how to price them. Overproduction or miscalculated fixed and variable costs leads to daily losses and food waste. This tool transforms historical sales records into exact daily production targets ($Q^*$), optimal selling prices ($P^*$), break-even points (BEP), and actionable cost-recovery plans.

## ✨ Key Features
* **Custom & Default Sales Modeling:** Upload a custom `.csv` dataset (`jumlah_terjual`, `harga_jual`) or use the built-in bakery dataset to estimate market demand via Linear Regression.
* **Calculus-Based Profit Maximization:** Automatically derives the optimal daily quantity and price where marginal revenue equals marginal cost.
* **Real-World Operational Constraints:** Supports daily oven batch capacity limits, Indonesian tax schemes (PPh Final UMKM 0.5% and PB1 10%), and monthly-to-daily fixed cost conversion.
* **Actionable Recovery Plan:** Diagnoses unprofitable cost structures and calculates the exact fixed-cost or recipe-cost reductions required to reach break-even.
* **What-If Cost Simulator:** Simulates ingredient price fluctuations (`-50%` to `+100%`) and compares profit curves interactively with Plotly.

## 🧮 Mathematical Formulation
1. **Linear Demand Function:** $P(Q) = a - bQ$
2. **Daily Net Profit Function:** $\pi(Q) = (a - bQ) \cdot Q \cdot (1 - t) - (FC + VC \cdot Q)$
3. **First Derivative Optimization ($\frac{d\pi}{dQ} = 0$):**
   $$Q_{\text{ideal}} = \frac{a(1 - t) - VC}{2b(1 - t)}$$
   If daily oven capacity $C_{\text{oven}} < Q_{\text{ideal}}$, production is capped at $Q^* = C_{\text{oven}}$ and price adjusts along the demand curve.

## 📂 Project Structure
* `app.py` — Main Streamlit dashboard and Plotly visualizations
* `Math.py` — Linear regression and differential calculus optimization engine
* `oven.py` — Daily oven batch capacity calculator
* `tax.py` — Indonesian UMKM & cafe tax calculations
* `whatif.py` — Ingredient cost sensitivity simulator
* `data_roti.csv` — Default historical bakery sales dataset
* `requirements.txt` — Python dependencies

## 🚀 How to Run Locally
1. Clone this repository:
   ```bash
   git clone https://github.com
   cd Maximum-Profit
   ```
2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the Streamlit web app:
   ```bash
   streamlit run app.py
   ```

## 🛠️ Built With & Credits
* **Language:** Python 3
* **Libraries:** Streamlit, Pandas, NumPy, Plotly
* **AI Assistance:** Google Gemini was used to verify calculus derivations, unit conversions, and documentation.

## 👨‍💻 Author
Built solo by **GoodNpc** for **Cosmo Hacks 2026**.
