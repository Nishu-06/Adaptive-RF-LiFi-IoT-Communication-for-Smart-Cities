import numpy as np

class ContextGenerator:
    '''
    Generates contextual parameters for simulated IoT devices in a smart city environment.
    '''
    
    def __init__(self, num_devices):
        self.num_devices = num_devices
    
    def generate_contexts(self):
        '''
        Generates random context variables for the specified number of devices.
        Returns a list of dictionaries.
        '''
        contexts = []
        for device_id in range(self.num_devices):
            context = {
                'device_id': device_id,
                'network_congestion': np.random.randint(0, 101),       # 0 to 100
                'line_of_sight': np.random.choice([True, False], p=[0.7, 0.3]), # 70% chance of LOS
                'device_energy': np.random.randint(0, 101),          # 0 to 100
                'data_priority': np.random.choice(['low', 'medium', 'high'], p=[0.5, 0.3, 0.2]) 
            }
            contexts.append(context)
        return contexts

if __name__ == '__main__':
    # Test the generator
    generator = ContextGenerator(num_devices=5)
    contexts = generator.generate_contexts()
    for ctx in contexts:
        print(ctx)
