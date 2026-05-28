import random
import numpy as np
from vehicle import Vehicle

class VehicleState:
    vehicles = []
    total_time_spend = []
    total_violators_count = []

    @classmethod
    def init(cls, num_blocks):
        cls.vehicles = []
        cls.total_time_spend = [[] for _ in range(num_blocks)]
        cls.total_violators_count = [0 for _ in range(num_blocks)]

    @classmethod
    def spawn_vehicle(cls, current_time, block_idx, obs_data):
        if block_idx >= len(obs_data):
            return
            
        cur_node = obs_data[block_idx]
        num_spawn = np.random.poisson(cur_node['arrival_mean'])
        
        for _ in range(num_spawn):
            chosen_portal = random.randint(0, 2)
            
            veh = Vehicle(current_time, cur_node, chosen_portal)
            cls.vehicles.append(veh)
            
            if veh.is_violator:
                cls.total_violators_count[block_idx] += 1

    @classmethod
    def run_all(cls, portal, block_idx): # Mengubah parameter kedua menjadi objek portal
        active_vehicles = []
        
        vehicles_by_portal = {0: [], 1: [], 2: []}
        for v in cls.vehicles:
            vehicles_by_portal[v.portal_id].append(v)
            
        for p_id in range(3):
            vehicles_by_portal[p_id].sort(key=lambda v: v.x, reverse=True)
            
            for i, veh in enumerate(vehicles_by_portal[p_id]):
                front_veh = vehicles_by_portal[p_id][i - 1] if i > 0 else None
                
                # Mengirimkan objek portal utuh ke vehicle behavior
                veh.update_behavior(front_veh, portal)
                
                if veh.state == "DONE":
                    if block_idx < len(cls.total_time_spend):
                        cls.total_time_spend[block_idx].append(veh.total_time)
                else:
                    active_vehicles.append(veh)
                    
        cls.vehicles = active_vehicles