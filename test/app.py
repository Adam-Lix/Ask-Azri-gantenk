import os
import json
from datetime import datetime

#folder dan fail setup
folder = "data_perbelanjaan"
file_path = os.path.join(folder, "perbelanjaan.json")

if not os.path.exists(folder):
    os.makedirs(folder)

# Muat perbelanjaan sedia ada
if os.path.exists(file_path):
    with open(file_path, "r") as f:
        expenses = json.load(f)  # senarai perbelanjaan
else:
    expenses = []

print("Mari rekod perbelanjaan anda. Taip 'selesai' apabila selesai.")

#Tetapkan had perbelanjaan 
while True:
    try:
        limit = float(input("Masukkan had perbelanjaan anda dalam MYR: "))
        if limit < 0:
            print("Nombor mesti positif.")
            continue
    except ValueError:
        print("Sila masukkan nombor yang sah untuk meneruskan.")
        continue
    break

#Rekod perbelanjaan
while True:
    category = input("Masukkan kategori perbelanjaan (atau 'selesai' untuk berhenti): ").strip()
    if category.lower() == "selesai":
        break
    if not category:
        print("Kategori tidak boleh kosong.")
        continue

    try:
        amount = float(input(f"Masukkan jumlah untuk '{category}' dalam MYR: "))
        if amount <= 0:
            print("Sila masukkan nombor positif.")
            continue
    except ValueError:
        print("Input tidak sah. Sila masukkan angka sahaja.")
        continue

    # Rekod tarikh dan masa
    now = datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")

    # Simpan perbelanjaan sebagai dictionary
    expenses.append({
        "kategori": category,
        "jumlah": amount,
        "tarikh_masa": timestamp
    })

    # Simpan terus ke fail JSON
    with open(file_path, "w") as f:
        json.dump(expenses, f, indent=4)

#Papar ringkasan
print("\nRingkasan Perbelanjaan:")

# Kira jumlah per kategori
totals = {}
for entry in expenses:
    cat = entry["kategori"]
    amt = entry["jumlah"]
    totals[cat] = totals.get(cat, 0) + amt

total_spent = sum(totals.values())

# Susun kategori mengikut jumlah menurun
for cat, amt in sorted(totals.items(), key=lambda x: x[1], reverse=True):
    print(f"{cat}: {amt:.2f} MYR")

if totals:
    max_amount = max(totals.values())
    max_categories = [cat for cat, amt in totals.items() if amt == max_amount]

    print(f"\nJumlah Keseluruhan: {total_spent:.2f} MYR")
    print(f"Maklumat: Anda banyak berbelanja pada {', '.join(max_categories)} ({max_amount:.2f} MYR).")

    diff = abs(limit - total_spent)
    if total_spent <= limit:
        print(f"Anda masih dalam had perbelanjaan sebanyak {diff:.2f} MYR.")
    else:
        print(f"Anda telah melebihi had perbelanjaan sebanyak {diff:.2f} MYR.")

#Kumpul mengikut Hari, Minggu, Bulan
daily_totals = {}
weekly_totals = {}
monthly_totals = {}

for entry in expenses:
    dt = datetime.strptime(entry["tarikh_masa"], "%Y-%m-%d %H:%M:%S")
    day = dt.date()
    week = dt.isocalendar()[1]  # nombor minggu ISO
    month = dt.month

    daily_totals[day] = daily_totals.get(day, 0) + entry["jumlah"]
    weekly_totals[week] = weekly_totals.get(week, 0) + entry["jumlah"]
    monthly_totals[month] = monthly_totals.get(month, 0) + entry["jumlah"]

print("\n--- Jumlah Harian ---")
for day, amt in sorted(daily_totals.items()):
    print(f"{day}: {amt:.2f} MYR")

print("\n--- Jumlah Mingguan ---")
for week, amt in sorted(weekly_totals.items()):
    print(f"Minggu {week}: {amt:.2f} MYR")

print("\n--- Jumlah Bulanan ---")
for month, amt in sorted(monthly_totals.items()):
    print(f"Bulan {month}: {amt:.2f} MYR")
