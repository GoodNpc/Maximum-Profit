import math

def daily_oven_capacity(
    bread_per_batch, baking_minutes, operating_hours
):
    """
    Menghitung batas maksimal produksi roti per hari berdasarkan:
    - bread_per_batch : jumlah roti dalam 1 kali panggang (semua loyang)
    - baking_minutes  : durasi 1 siklus panggang + jeda bongkar pasang (menit)
    - operating_hours : total jam kerja oven beroperasi dalam 1 hari (jam)
    """
    if bread_per_batch <= 0 or baking_minutes <= 0 or operating_hours <= 0:
        return None  # Dianggap tidak ada batasan / input tidak aktif

    total_operating_minutes = operating_hours * 60
    # Gunakan math.floor karena siklus panggang yang belum selesai tidak dihitung
    total_batches_per_day = math.floor(
        total_operating_minutes / baking_minutes
    )

    daily_capacity = bread_per_batch * total_batches_per_day
    return daily_capacity