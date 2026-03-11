import numpy as np

def run_heating_volatility_sim(trials=10000):
    results = []
    # Baseline Heating Demand (3,383,049 kWh / 133,000 m2)
    base_heating_eui = 25.44 

    for _ in range(trials):
        # 1. Weather Factor: Impacts SCoP (Normal distribution)
        # Cold year = Lower SCoP = Higher energy
        scop_multiplier = np.random.normal(1.0, 0.10) 
        
        # 2. Occupancy Factor: Loss of internal gain (Scenario 2)
        # If diversity drops, heating must work harder.
        occ_impact = np.random.uniform(0.97, 1.05) # 3% - 5% swing seen in report
        
        # 3. User Behavior: Set-point management (Sensitivity 1)
        # Small probability (5%) of high-temp 'Sensitivity 1' scenario
        if np.random.random() < 0.05:
            behavior_impact = 2.16 # 216% increase from Sensitivity 1
        else:
            behavior_impact = 1.0
            
        final_eui = (base_heating_eui * behavior_impact * occ_impact) / scop_multiplier
        results.append(final_eui)
        
    return results

# Execute the simulation and store results
heating_results = run_heating_volatility_sim(trials=10000)

# Print the final analysis
print(f"--- Heating Volatility Analysis ---")
print(f"Mean Heating EUI: {np.mean(heating_results):.2f} kWh/m²/year")
print(f"95th Percentile (Risk): {np.percentile(heating_results, 95):.2f} kWh/m²/year")
print(f"Volatility Range: {np.min(heating_results):.2f} - {np.max(heating_results):.2f}")
