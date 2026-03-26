import pandas as pd
from context_generator import ContextGenerator
from decision_engine import DecisionEngine
from performance_metrics import PerformanceMetrics

class DeviceSimulator:
    '''
    Orchestrates the simulation across multiple IoT devices.
    '''
    
    def __init__(self, num_devices):
        self.num_devices = num_devices
        self.context_generator = ContextGenerator(num_devices)
    
    def run_simulation(self, custom_contexts=None, progress_callback=None):
        '''
        Runs the simulation using three strategies:
        1. Adaptive (uses engine)
        2. RF Only
        3. LiFi Only
        '''
        if custom_contexts is None:
            contexts = self.context_generator.generate_contexts()
        else:
            contexts = custom_contexts
            
        results = []
        total_devices = len(contexts)
        
        for i, ctx in enumerate(contexts):
            # 1. Adaptive Strategy
            adaptive_mode = DecisionEngine.select_mode(ctx)
            adaptive_metrics = PerformanceMetrics.calculate_metrics(adaptive_mode, ctx)
            
            # 2. RF Only Strategy
            rf_metrics = PerformanceMetrics.calculate_metrics('RF', ctx)
            
            # 3. LiFi Only Strategy (Assume LiFi fails or degrades severely if no LOS)
            if not ctx.get('line_of_sight', False):
                # Fake heavy penalty for LiFi without LOS
                lifi_metrics = {
                    'latency_ms': 500.0, # High latency
                    'throughput_mbps': 0.1, # Basically zero
                    'energy_mj_per_mb': 50.0
                }
            else:
                lifi_metrics = PerformanceMetrics.calculate_metrics('LiFi', ctx)
            
            # Combine
            result = {
                'Device ID': ctx['device_id'],
                'Congestion': ctx['network_congestion'],
                'LOS': ctx['line_of_sight'],
                'Energy': ctx['device_energy'],
                'Priority': ctx['data_priority'],
                'Adaptive_Mode': adaptive_mode,
                
                'Adaptive_Latency': adaptive_metrics['latency_ms'],
                'Adaptive_Throughput': adaptive_metrics['throughput_mbps'],
                'Adaptive_Energy': adaptive_metrics['energy_mj_per_mb'],
                
                'RF_Latency': rf_metrics['latency_ms'],
                'RF_Throughput': rf_metrics['throughput_mbps'],
                'RF_Energy': rf_metrics['energy_mj_per_mb'],
                
                'LiFi_Latency': lifi_metrics['latency_ms'],
                'LiFi_Throughput': lifi_metrics['throughput_mbps'],
                'LiFi_Energy': lifi_metrics['energy_mj_per_mb'],
            }
            if progress_callback:
                progress_callback(i + 1, total_devices, result)
            results.append(result)
            
        return pd.DataFrame(results)

if __name__ == '__main__':
    sim = DeviceSimulator(num_devices=10)
    df = sim.run_simulation()
    print(df.head())
