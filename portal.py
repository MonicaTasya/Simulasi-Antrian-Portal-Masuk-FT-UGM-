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
        # Ambil list seluruh kendaraan yang sedang aktif dari State
        from state import VehicleState
        
        for i in range(3):
            # 1. SENSOR DETEKSI OTOMATIS:
            # Cek apakah ada kendaraan di jalur 'i' yang sudah sampai di depan palang (SERVICING)
            ada_mobil_menunggu = any(v.portal_id == i and v.state == "SERVICING" for v in VehicleState.vehicles)
            
            # Jika ada mobil yang mendesak di depan palang dan palang masih tertutup, langsung BUKA!
            if ada_mobil_menunggu and not self.is_open[i]:
                self.is_open[i] = True

            base_y = LANE_YS[i] - 30
            
            # Gambar Rumah Pos Jaga ditiap jalur (P x L: diatur di blok bawah ini)
            pygame.draw.rect(screen, color.GRAY, (self.x, base_y + 50, 10, 30))
            
            # Gambar Palang Gerbang ditiap jalur
            if self.is_open[i]:
                # Posisi palang saat tertutup (horizontal/miring) - (x1, y1), (x2, y2), ketebalan
                pygame.draw.line(screen, color.COLOR_PORTAL_BAR, (self.x + 10, base_y + 50), (self.x - 45, base_y + 20), 6)
            else:
                # Posisi palang saat terbuka (tegak lurus) - (x1, y1), (x2, y2), ketebalan
                pygame.draw.line(screen, color.COLOR_PORTAL_BAR, (self.x + 10, base_y + 50), (self.x + 10, base_y - 20), 6)