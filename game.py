import pygame
import sys
import os
import numpy as np
import matplotlib.pyplot as plt
import color
import map
import utils

from datetime import datetime
from config import *
from state import VehicleState
from portal import Portal

pygame.init()
screen = pygame.display.set_mode(SCREEN_SIZE)
pygame.display.set_caption("Simulasi Sistem Portal Masuk Otomatis FT UGM - Aspek Stokastik")
clock = pygame.time.Clock()

# Ambil basis data observasi JSON
try:
    hasil_observation = utils.load_json('hasil_observation.json')
except Exception:
    print("Error: File 'hasil_observation.json' belum ada! Jalankan 'python olah-data.py' terlebih dahulu.")
    sys.exit()

# Inisialisasi Objek Utama Komponen
portal = Portal(len(hasil_observation))
VehicleState.init(len(hasil_observation))
ctime = START_TIME

def exit_game():
    pygame.quit()
    sys.exit()

def run():
    global ctime
    while True:
        # Menghitung durasi berjalan sejak simulasi dimulai (dalam hitungan menit simulasi)
        # ctime dikurangi START_TIME agar index pembagian datanya dimulai dari 0 kembali
        elapsed_seconds = ctime - START_TIME
        current_block = elapsed_seconds // 600  # 1 blok = 600 detik (10 menit)
        
        # Kondisi Berhenti: Jika data di JSON habis dan mobil di layar sudah kosong
        if current_block >= len(hasil_observation) and len(VehicleState.vehicles) == 0:
            print("Simulasi selesai. Menampilkan grafik hasil pengamatan...")
            show_results()
            break
            
        # Handle event keluar program
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game()
                
            # --- LOGIKA KEYBOARD INPUT DI SINI ---
            elif event.type == pygame.KEYDOWN:
                # --- Logika Maintenance (Tombol 1, 2, 3) ---
                if event.key == pygame.K_1:
                    portal.is_maintenance[0] = not portal.is_maintenance[0]
                    if portal.is_maintenance[0]: 
                        portal.is_open[0] = False
                        portal.is_emergency[0] = False # Matikan emergency jika maintenance dinyalakan
                elif event.key == pygame.K_2:
                    portal.is_maintenance[1] = not portal.is_maintenance[1]
                    if portal.is_maintenance[1]: 
                        portal.is_open[1] = False
                        portal.is_emergency[1] = False
                elif event.key == pygame.K_3:
                    portal.is_maintenance[2] = not portal.is_maintenance[2]
                    if portal.is_maintenance[2]: 
                        portal.is_open[2] = False
                        portal.is_emergency[2] = False

                # --- LOGIKA EMERGENCY (Tombol 4, 5, 6) ---
                elif event.key == pygame.K_4:
                    portal.is_emergency[0] = not portal.is_emergency[0]
                    if portal.is_emergency[0]:
                        portal.is_maintenance[0] = False # Matikan maintenance jika emergency dinyalakan
                elif event.key == pygame.K_5:
                    portal.is_emergency[1] = not portal.is_emergency[1]
                    if portal.is_emergency[1]:
                        portal.is_maintenance[1] = False
                elif event.key == pygame.K_6:
                    portal.is_emergency[2] = not portal.is_emergency[2]
                    if portal.is_emergency[2]:
                        portal.is_maintenance[2] = False
                
        # Gambar map jalan raya
        screen.fill(color.ROAD_DARK)
        map.create_road(screen)
        
        # Munculkan kendaraan baru secara acak SETIAP 1 DETIK REAL-TIME (60 Frame)
        if elapsed_seconds % 60 == 0 and current_block < len(hasil_observation):
            VehicleState.spawn_vehicle(ctime, current_block, hasil_observation)
            
        # Jalankan logika pergerakan mobil
        VehicleState.run_all(portal, current_block)
        
        # Gambar objek visual portal dan mobil ke layar
        portal.draw(screen)
        for veh in VehicleState.vehicles:
            veh.draw(screen)
            
       # --- UPDATE BAGIAN TEXT DI LAYAR ---
        font = pygame.font.SysFont('Arial', 24)
        time_text = font.render(f"Waktu Pengamatan: {utils.time_string(ctime)}", True, color.WHITE)
        screen.blit(time_text, (20, 20))

        # --- UPDATE TEKS PETUNJUK INTERAKTIF ---
        font_hint = pygame.font.SysFont('Arial', 14)
        hint_maint = font_hint.render("Tekan [1], [2], [3] Paksa Tutup Portal", True, color.YELLOW)
        hint_emer = font_hint.render("Tekan [4], [5], [6] Paksa Buka Portal", True, (0, 255, 255)) # Cyan
        
        screen.blit(hint_maint, (20, 50))
        screen.blit(hint_emer, (20, 70))
        
        # Analisis antrean real-time
        portal.process_queue_analytics(VehicleState.vehicles, current_block)
        
        # Jika waktu sudah melompat ke blok 10 menit berikutnya, reset counter antrean lokal
        if elapsed_seconds > 0 and elapsed_seconds % 600 == 0:
            portal.reset_block_counter()
            
        ctime += TIME_STEP
        pygame.display.flip()
        clock.tick(FPS)

def draw_hud_dashboard(q_size, block_idx):
    font = pygame.font.Font(None, 28)
    
    # Hitung waktu dinamis jam digital
    current_seconds = START_TIME + ctime
    text_time = font.render(f"Waktu Sistem: {utils.time_string(current_seconds)}", True, color.WHITE)
    screen.blit(text_time, (25, 20))
    
    text_q = font.render(f"Antrian Portal: {q_size} Kendaraan", True, color.YELLOW)
    screen.blit(text_q, (25, 50))
    
    if block_idx < len(hasil_observation):
        p_serobot = hasil_observation[block_idx]['violation_probability'] * 100
        text_p = font.render(f"Probabilitas Serobot: {p_serobot:.1f}%", True, color.COLOR_VIOLATOR)
        screen.blit(text_p, (25, 80))

def show_results():
    # Tarik statistik akhir dari siklus State Agen
    max_queues = portal.max_queue_size
    avg_time_spend = [np.mean(t) if t else 0 for t in VehicleState.total_time_spend]
    violators_data = VehicleState.total_violators_count
    
    x_indices = range(len(hasil_observation))
    
    # Tentukan penanda sumbu X grafik (Ditampilkan per 1 jam: 08:00, 09:00, dst supaya rapi)
    tick_positions = [i for i in range(len(hasil_observation)) if (i * 10) % 60 == 0]
    tick_labels = [f"{8 + (i * 10) // 60:02d}:00" for i in tick_positions]
    
    plt.figure(figsize=(16, 5))
    
    # Grafik Kiri: Deteksi Panjang Antrian Maksimal (Mencari letak Peak Hour)
    plt.subplot(1, 3, 1)
    plt.bar(x_indices, max_queues, color='salmon', width=0.6)
    plt.xlabel('Waktu Pengamatan')
    plt.ylabel('Jumlah Kendaraan (Unit)')
    plt.title('Panjang Antrian Maksimum\n(Identifikasi Peak Hour)')
    plt.xticks(tick_positions, tick_labels, rotation=45)
    
    # Grafik Tengah: Rata-rata Lama Waktu Tunggu per blok waktu
    plt.subplot(1, 3, 2)
    plt.plot(x_indices, avg_time_spend, color='skyblue', marker='o', linewidth=2)
    plt.xlabel('Waktu Pengamatan')
    plt.ylabel('Waktu Tunggu (Detik)')
    plt.title('Rata-rata Lama Waktu\nTunggu Kendaraan')
    plt.xticks(tick_positions, tick_labels, rotation=45)
    
    # Grafik Kanan: Frekuensi kemunculan kasus kendaraan menyerobot portal pintu
    plt.subplot(1, 3, 3)
    plt.bar(x_indices, violators_data, color='crimson', width=0.6)
    plt.xlabel('Waktu Pengamatan')
    plt.ylabel('Frekuensi Kasus Pelanggaran')
    plt.title('Total Kasus Penyerobotan\nPortal Masuk')
    plt.xticks(tick_positions, tick_labels, rotation=45)

    plt.tight_layout()
    
    if not os.path.exists('./results'):
        os.makedirs('./results')
        
    stamp = datetime.now().strftime("%H-%M-%d-%m-%Y")
    path_save = f"./results/Analisis_Portal_{stamp}.png"
    plt.savefig(path_save)
    print(f"Hasil visualisasi riset sukses diekspor ke: {path_save}")
    plt.show()