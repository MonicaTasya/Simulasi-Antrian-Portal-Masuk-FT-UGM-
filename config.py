# Konfigurasi Layar & Frame Rate
SCREEN_SIZE = (1200, 600)
FPS = 60

TIME_STEP = 1          
START_TIME = (8 * 3600) #start jam 8.00

# LOGIKA BARU: 3 Jalur Portal (Koordinat Vertikal)
LANE_YS = [200, 320, 440]  # Menyebar merata di layar agar tidak tumpang tindih
PORTAL_X = 850         
VEHICLE_SPEED = 4      
SAFE_DISTANCE = 15     
VEHICLE_SIZE = (15, 10) 

# Probabilitas penyerobot rata-rata dari data lapangan (5/32 = 0.156)
VIOLATION_PROBABILITY = 0.15