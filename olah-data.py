import pandas as pd
import numpy as np
import json
import math
from config import VIOLATION_PROBABILITY

def proses_data():
    try:
        # Membaca data CSV (Hanya butuh kolom Jam dan Jumlah Kendaraan)
        df = pd.read_csv('data-antrian-per-menit.csv', sep=';', on_bad_lines='skip')
        df.columns = df.columns.str.strip().str.lower()
        
        target_col = None
        for col in df.columns:
            if 'jumlah' in col:
                target_col = col
                break
                
        if target_col is None:
            print("Error: Kolom 'jumlah' tidak ditemukan di data.csv!")
            return

        new_json = []
        chunk_size = 10
        total_rows = len(df)
        num_chunks = math.ceil(total_rows / chunk_size)
        
        for b in range(num_chunks):
            sub_df = df.iloc[b * chunk_size : (b + 1) * chunk_size]
            
            # Olah data Kedatangan Kendaraan
            arrival_data = sub_df[target_col].fillna(0).tolist()
            arrival_mean = float(np.mean(arrival_data)) if arrival_data else 0.0
            arrival_std = float(np.std(arrival_data)) if arrival_data else 0.0
            
            # Simpan ke JSON bawaan kontroler
            block_entry = {
                "time_block": b,
                "arrival_mean": round(arrival_mean, 4),
                "arrival_std": round(arrival_std, 4),
                "violation_probability": VIOLATION_PROBABILITY # Menggunakan angka konstan data lapangan
            }
            new_json.append(block_entry)
            
        with open('hasil_observation.json', 'w') as f:
            json.dump(new_json, f, indent=2)
            
        print(f"\n[SUKSES] Berhasil mengonversi CSV menjadi {len(new_json)} blok interval JSON!")
        
    except Exception as e:
        print(f"Proses pembacaan file gagal. Error: {e}")

if __name__ == "__main__":
    proses_data()