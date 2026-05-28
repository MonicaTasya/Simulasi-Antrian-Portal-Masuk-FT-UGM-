import pygame
import random
from config import *
import color

class Vehicle:
    def __init__(self, ctime, obs_node, portal_id):
        self.size = VEHICLE_SIZE
        self.x = -self.size[0]  
        
        # Penempatan berdasarkan lintasan portal (0, 1, atau 2)
        self.portal_id = portal_id
        self.y = LANE_YS[portal_id] + random.randint(-5, 5) 
        
        # Durasi pelayanan diacak langsung 3-5 detik sesuai hasil sampling
        self.service_time = random.randint(3, 5) 
        
        # Logika Stokastik Penyerobot dari data lapangan
        self.is_violator = random.random() < obs_node['violation_probability']
        self.color = color.COLOR_VIOLATOR if self.is_violator else color.COLOR_NORMAL
        
        self.state = "DRIVING" 
        self.total_time = 0
        self.current_spent = 0

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.size[0], self.size[1]))
        lamp_y = self.y + (self.size[1] // 2) - 2
        pygame.draw.rect(screen, color.YELLOW, (self.x + self.size[0] - 4, lamp_y, 4, 4))

    def update_behavior(self, front_vehicle, portal_obj):
        self.total_time += TIME_STEP
        p_id = self.portal_id
        
        if self.state == "DRIVING":
            # 1. SENSOR ANTREAN: Jika ada kendaraan di depan pada jalur yang sama dan jaraknya terlalu dekat
            if front_vehicle:
                if front_vehicle.state in ["SERVICING"] or (front_vehicle.x - (self.x + self.size[0])) < SAFE_DISTANCE:
                    return # Berhenti mengantre, jangan maju!
                
            # 2. SENSOR PORTAL: Cek apakah kendaraan sudah menyentuh batas garis palang portal
            if (self.x + self.size[0]) >= (PORTAL_X - 10):
                self.state = "SERVICING"
                self.current_spent = 0
                return
                
            # Jika aman, baru boleh maju
            self.x += VEHICLE_SPEED

        elif self.state == "SERVICING":
            # LOGIKA PENYEROBOT: Langsung menerobos tanpa peduli portal buka/tutup
            if self.is_violator:
                self.state = "LEAVING"
                return
                
            # LOGIKA KENDARAAN NORMAL: WAJIB menunggu portal terbuka (True)
            if portal_obj.is_open[p_id]:
                self.current_spent += TIME_STEP
                # Harus menyelesaikan waktu tap kartu (3-5 detik)
                if self.current_spent >= self.service_time:
                    self.state = "LEAVING"
                    # KETENTUAN BARU: Setelah 1 mobil lolos, portal langsung menutup kembali!
                    portal_obj.is_open[p_id] = False 
            else:
                # Jika portal menutup saat dia sedang servis, waktu spent tidak bertambah
                # dan dia TETAP diam di tempat (tidak boleh berubah ke LEAVING)
                pass

        elif self.state == "LEAVING":
            self.x += VEHICLE_SPEED
            if self.x > SCREEN_SIZE[0] + 50:
                self.state = "DONE"