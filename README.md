Stochastic Heating Volatility Simulator (SHVS) 

Optimising Building Design Margins via Monte Carlo Analysis 

📌 Project Overview 
This project addresses the "Performance Gap" in traditional RIBA Stage 2 and 4 Operational Energy Assessments. Standard assessments often rely on deterministic, "best-guess" values that lead to significant over-design (often a 50% safety margin). 

The SHVS tool uses a Monte Carlo simulation (10,000 trials) to quantify the statistical risk of heating demand fluctuations in complex buildings. By modelling weather, occupancy, and user behaviour as random variables rather than constants, the tool provides a mathematical justification for leaner, more cost-effective design margins. 

🚀 Key Features 
* Weather-Adjusted SCoP: Models Heat Pump Seasonal Coefficient of Performance (SCoP) using a Normal Distribution to account for cold-weather efficiency drops.
* Occupancy Diversity: Simulates the loss of internal heat gains based on stochastic building usage.
* Management Risk (Sensitivity Analysis): Includes a "fat-tail" risk factor for user-behaviour overrides (e.g., manual thermostat increases).
* Risk Quantification: Outputs the 95th Percentile (Value at Risk), allowing engineers to size plant equipment based on statistical probability rather than arbitrary buffers. 

🛠️ Tech Stack 
* Language: Python 3
* Libraries: NumPy (Vectorised operations), Matplotlib (Data visualisation) 

📊 Sample Analysis (Case Study: Monklands Replacement Project) 
Based on a simulation run for a 133,000 m² facility: 
* Mean Heating EUI: 27.43 kWh/m²/year
* 95th Percentile Risk: 37.14 kWh/m²/year
* Conclusion: The analysis proved that a 18% buffer covers 95% of all real-world operational risks. This provides a mathematical basis for eliminating the standard 50% Stage 3 design margin, significantly reducing upfront capital expenditure on oversized HVAC plant.
