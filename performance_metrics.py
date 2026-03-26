import numpy as np

class PerformanceMetrics:
    '''
    Calculates simulation metrics: Latency, Throughput, and Energy Consumption.
    '''
    
    # Baseline Characteristics
    RF_BASE_LATENCY_MS = 20.0
    LIFI_BASE_LATENCY_MS = 5.0
    
    RF_BASE_THROUGHPUT_MBPS = 50.0
    LIFI_BASE_THROUGHPUT_MBPS = 500.0
    
    RF_ENERGY_PER_MB_MJ = 10.0
    LIFI_ENERGY_PER_MB_MJ = 25.0
    
    @classmethod
    def calculate_metrics(cls, mode, context, global_congestion_modifier=1.0):
        '''
        Calculates realistic metrics considering the chosen mode and context.
        '''
        congestion = context.get('network_congestion', 0)
        
        # Base modifiers based on congestion
        # Congestion severely impacts RF latency and throughput
        rf_congestion_penalty = 1 + (congestion / 100.0) * global_congestion_modifier * 2 
        # LiFi is less affected by general network congestion (smaller cells)
        lifi_congestion_penalty = 1 + (congestion / 100.0) * global_congestion_modifier * 0.5
        
        if mode == 'RF':
            latency = cls.RF_BASE_LATENCY_MS * rf_congestion_penalty + np.random.normal(0, 2)
            throughput = cls.RF_BASE_THROUGHPUT_MBPS / rf_congestion_penalty + np.random.normal(0, 5)
            energy = cls.RF_ENERGY_PER_MB_MJ
        else: # LiFi
            latency = cls.LIFI_BASE_LATENCY_MS * lifi_congestion_penalty + np.random.normal(0, 0.5)
            throughput = cls.LIFI_BASE_THROUGHPUT_MBPS / lifi_congestion_penalty + np.random.normal(0, 20)
            energy = cls.LIFI_ENERGY_PER_MB_MJ
            
        # Ensure values are strictly positive
        latency = max(1.0, latency)
        throughput = max(1.0, throughput)
        
        return {
            'latency_ms': round(latency, 2),
            'throughput_mbps': round(throughput, 2),
            'energy_mj_per_mb': round(energy, 2)
        }
