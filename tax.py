def get_tax_rate(tax_choice):
    """
    Mengembalikan tarif pajak (desimal) dan nama skema pajaknya
    berdasarkan pilihan pengguna di Indonesia.
    """
    tax_schemes = {
        "1": {"name": "Non-Taxable / UMKM Below 500M IDR (0%)", "rate": 0.0},
        "2": {"name": "PPh Final UMKM (0.5% of Gross Revenue)", "rate": 0.005},
        "3": {"name": "PB1 Bakery Cafe / Restaurant Tax (10%)", "rate": 0.10},
    }
    return tax_schemes.get(tax_choice, tax_schemes["1"])