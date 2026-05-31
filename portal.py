import pygame
import random  
from config import *
import color

class Portal:
    def __init__(self, num_blocks):
        self.x = PORTAL_X
        # Status buka-tutup untuk 3 portal terpisah
        self.is_open = [False, False, False]
        self.cycle_timers = [0, 0, 0]
        
        self.max_queue_size = [0 for _ in range(num_blocks)]
        self.cur_max_queue = 0
        
        # Status maintenance untuk jalur 0, 1, 2 (True = Sedang Rusak/Ditutup)
        self.is_maintenance = [False, False, False]
        # Status emergency/free-flow (True = Palang Dipaksa Terbuka Terus)
        self.is_emergency = [False, False, False]

    def process_queue_analytics(self, vehicles, block_idx):
        # Menghitung akumulasi antrean aktif di SEMUA portal
        q_count = sum(1 for v in vehicles if v.x < self.x and v.state in ["DRIVING", "SERVICING"])
        
        if q_count > self.cur_max_queue:
            self.cur_max_queue = q_count
            
        if block_idx < len(self.max_queue_size):
            if self.cur_max_queue > self.max_queue_size[block_idx]:
                self.max_queue_size[block_idx] = self.cur_max_queue
                
        return q_count

    def reset_block_counter(self):
        self.cur_max_queue = 0

    def draw(self, screen):
        from state import VehicleState
        
        for i in range(3):
            # Cek apakah ada kendaraan di jalur 'i' yang siap servis
            ada_mobil_menunggu = any(v.portal_id == i and v.state == "SERVICING" for v in VehicleState.vehicles)
            
            # --- MODIFIKASI LOGIKA DI SINI ---
            if self.is_emergency[i]:
                self.is_open[i] = True # Paksa terbuka terus jika mode Emergency aktif
            elif ada_mobil_menunggu and not self.is_open[i] and not self.is_maintenance[i]:
                self.is_open[i] = True # Logika normal otomatis

            base_y = LANE_YS[i] - 30
            
            # Gambar Rumah Pos Jaga ditiap jalur
            pygame.draw.rect(screen, color.GRAY, (self.x, base_y + 20, 20, 50))
            
            # Gambar Palang Gerbang ditiap jalur
            if self.is_open[i]:
                pygame.draw.line(screen, color.COLOR_PORTAL_BAR, (self.x + 10, base_y + 50), (self.x - 45, base_y + 20), 6)
            else:
                pygame.draw.line(screen, color.COLOR_PORTAL_BAR, (self.x + 10, base_y + 50), (self.x + 10, base_y - 20), 6)
                
            # --- VISUAL TEKS INDIKATOR ---
            if self.is_maintenance[i]:
                font = pygame.font.SysFont("Arial", 12, bold=True)
                text_surface = font.render("MAINTENANCE", True, (255, 0, 0)) # Merah
                screen.blit(text_surface, (self.x + 90, base_y + 35))
            # --- TAMBAHKAN TEKS EMERGENCY DI SINI ---
            elif self.is_emergency[i]:
                font = pygame.font.SysFont("Arial", 12, bold=True)
                text_surface = font.render("FREE FLOW", True, (0, 255, 0)) # Hijau
                screen.blit(text_surface, (self.x + 75, base_y + 35))

        def __init__(self, num_blocks):
            self.x = PORTAL_X
            self.is_open = [False, False, False]
            self.cycle_timers = [0, 0, 0]
            
            self.max_queue_size = [0 for _ in range(num_blocks)]
            self.cur_max_queue = 0
            
            # --- TAMBAHKAN BARIS INI ---
            # Status maintenance untuk jalur 0, 1, 2 (True = Sedang Rusak/Ditutup)
            self.is_maintenance = [False, False, False]