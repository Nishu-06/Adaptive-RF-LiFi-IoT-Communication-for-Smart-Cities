class DecisionEngine:
    '''
    Context-aware decision engine to select between RF and LiFi modes.
    '''
    
    @staticmethod
    def select_mode(context):
        '''
        Determines the communication mode (RF or LiFi) given the device context.
        
        Rules:
        - Use RF when line_of_sight is not available.
        - Use RF when device energy is critically low (< 15%).
        - Use LiFi when line_of_sight is available AND congestion is high (> 70).
        - Prefer LiFi for high-priority or sensitive data (given LOS).
        - Default to RF otherwise.
        '''
        los = context.get('line_of_sight', False)
        congestion = context.get('network_congestion', 0)
        energy = context.get('device_energy', 100)
        priority = context.get('data_priority', 'low')
        
        # Rule 1 & 2: Hard constraints for RF
        if not los:
            return 'RF'
        if energy < 15:
            return 'RF'
            
        # Rule 3: High congestion relief (requires LOS, which is checked above)
        if congestion > 70:
            return 'LiFi'
            
        # Rule 4: Prefer LiFi for high priority data
        if priority == 'high' or priority == 'medium':
            return 'LiFi'
            
        # Default fallback
        return 'RF'

if __name__ == '__main__':
    # Test the decision engine
    test_contexts = [
        {'line_of_sight': False, 'network_congestion': 80, 'device_energy': 50, 'data_priority': 'high'}, # expected RF
        {'line_of_sight': True, 'network_congestion': 80, 'device_energy': 50, 'data_priority': 'low'},   # expected LiFi
        {'line_of_sight': True, 'network_congestion': 40, 'device_energy': 10, 'data_priority': 'high'},  # expected RF
        {'line_of_sight': True, 'network_congestion': 40, 'device_energy': 50, 'data_priority': 'high'},  # expected LiFi
        {'line_of_sight': True, 'network_congestion': 40, 'device_energy': 50, 'data_priority': 'low'},   # expected RF
    ]
    
    engine = DecisionEngine()
    for ctx in test_contexts:
        print(f"Context: {ctx} -> Mode: {engine.select_mode(ctx)}")
