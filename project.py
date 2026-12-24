from Math import calculate, optimal
from tax import get_tax_rate
from oven import daily_oven_capacity

def run_backend_cli():
    # 1. Muat pola pasar (a dan b) dari Math.py
    a, b = calculate("data_roti.csv")

    print("=====================================================")
    print("   BAKERY PROFIT OPTIMIZATION SYSTEM (BACKEND CLI)   ")
    print("=====================================================")
    print(f"Market Price Ceiling (a) : IDR {a:,.0f}\n")

    while True:
     try:
        monthly_FC = float(input("Enter monthly fixed costs (e.g., rent, utilities, wages) in IDR: "))  
        FC = monthly_FC / 30  
        print(f"-> Converted to Daily Fixed Cost: IDR {FC:,.0f} / day")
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


    print("\nDaily Oven Capacity Calculator (enter 0 to skip / unlimited):")
    while True:
        try:
            bread_per_batch = int(
                input("  How many breads fit in 1 baking batch? ")
            )
            if bread_per_batch == 0:
                oven_capacity = None
                break

            baking_minutes = float(
                input(
                    "  How many minutes per batch (baking + prep time)? "
                )
            )
            operating_hours = float(
                input("  How many hours does the oven operate per day? ")
            )

            if (
                bread_per_batch < 0
                or baking_minutes <= 0
                or operating_hours <= 0
            ):
                print(
                    "[ERROR] Values must be greater than zero (or enter 0 on the first question to skip).\n"
                )
                continue

            oven_capacity = daily_oven_capacity(
                bread_per_batch, baking_minutes, operating_hours
            )
            print(
                f"-> Max Daily Oven Capacity: {oven_capacity} units / day"
            )
            break
        except ValueError:
            print("[ERROR] Invalid input. Please enter numeric values only.\n")

    print("\nSelect Applicable Indonesian Tax Scheme:")
    print("  [1] No Tax / UMKM Omzet < 500 Juta (0%)")
    print("  [2] PPh Final UMKM (0.5%)")
    print("  [3] PB1 Bakery Cafe / Dine-in Tax (10%)")
    valid_inputs = {"0", "1", "2", "3"}

    while True:
        print("Choose one of those tax(don't choose one same tax twice)")
        tax_choice1 = input("Enter choice (1/2/3), and if none enter 0: ").strip()
        tax_choice2 = input("Enter choice (1/2/3), and if none enter 0: ").strip()
        choices = [tax_choice1, tax_choice2,]

        if not all(c in valid_inputs for c in choices):
            print("[ERROR] Invalid choice. Please enter only 0, 1, 2, or 3.")
            continue
        active_choices = [c for c in choices if c != "0"]

        if len(active_choices) != len(set(active_choices)):
            print(
                "[ERROR] Duplicate tax selected! Please do not choose the same tax twice."
            )
            continue
        if not active_choices or "1" in active_choices:
            total_tax = 0.0
            applied_tax_names = "No Tax (0%)"
        else:
            total_tax = 0.0
            tax_names_list = []
            for c in active_choices:
                info = get_tax_rate(c)
                total_tax += info["rate"]
                tax_names_list.append(info["name"])
            applied_tax_names = " + ".join(tax_names_list)

        break

        

    result = optimal(a, b, FC, VC, tax=total_tax,oven_capacity=oven_capacity)

    print("\n=====================================================")
    print("         OPTIMAL PRODUCTION & PRICING REPORT         ")
    print("=====================================================")
    print(f"Applied Tax Scheme        : {applied_tax_names}")
    print(f"Total Tax Rate            : {total_tax * 100:.1f}%")
    print(f"Mathematical Ideal Target : {result['Q_ideal']} units / day")
    print(f"Final Production Target   : {result['Q_optimal']} units / day")
    if result["oven_limited"]:
        print(
            "  [NOTE] Production is capped by your daily oven capacity!"
        )
    print(f"Optimal Selling Price     : IDR {result['P_optimal']:,}")
    print(f"Break-Even Point (BEP)    : {result['bep_units']} units / day")
    print("-----------------------------------------------------")
    print(f"Projected Gross Revenue   : IDR {result['gross_revenue']:,}")
    print(f"Estimated Daily Tax       : IDR {result['tax_amount']:,}")
    print(f"Total Daily Cost (incl.Tax): IDR {result['total_cost']:,}")
    print(f"Maximum Net Profit        : IDR {result['net_profit']:,} / day")
    print("=====================================================")

    if result["net_profit"] < 0:
        print(
            "\n[!] FINANCIAL WARNING: Negative net profit indicates that current"
        )
        print(
            "    unit costs (VC), taxes, or daily fixed costs (FC) are too high"
        )
        print(
            "    to break even under current market demand. Consider lowering costs."
        )

    print("\n--- DISCLAIMER ---")
    print(
        "* All calculations are based on a DAILY operational scale matching the historical dataset."
    )
    print(
        "* Results represent theoretical mathematical optima assuming linear price elasticity."
    )
    print(
        "* Actual profits may vary due to unsold perishable waste, oven capacity, and market shifts."
    )

if __name__ == "__main__":
    run_backend_cli()


