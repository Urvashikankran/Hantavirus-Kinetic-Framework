import numpy as np
import matplotlib.pyplot as plt

# 1. Define Time Array (Observational window: 0 to 100 units)
t = np.linspace(0, 100, 1000)
dt = t[1] - t[0]

# 2. Constants and System Parameters
Ea = 45.0      # Conceptual Ecological Activation Barrier (kJ/mol)
R = 8.314      # Universal Gas Constant (J/mol*K)
T = 298.15     # Baseline Ecological Temperature (Kelvin, ~25°C)

# 3. Base Frequency Factor (A) representing baseline host population density
A_baseline = 1.5e8

# Initialize arrays to track Viral Load [V] and changing Rate Constant (k) over time
V = np.zeros_like(t)
k_profile = np.zeros_like(t)

# Set initial epidemic viral load concentration at t = 0
V[0] = 100.0

# 4. Run Deterministic Numerical Simulation (Euler's Method)
for i in range(len(t) - 1):
    current_t = t[i]

    # Simulate Climatic Catastrophes / Environmental Catalysis
    # Shock 1: Monsoon spike at t = 35 to 45
    if 35 <= current_t <= 45:
        A_dynamic = A_baseline * 4.5  # Rodent density spikes by 450%
    # Shock 2: Secondary seasonal resource boom at t = 70 to 75
    elif 70 <= current_t <= 75:
        A_dynamic = A_baseline * 3.0  # Rodent density spikes by 300%
    else:
        A_dynamic = A_baseline        # Normal baseline conditions

    # Calculate operational transmission rate constant (k) using Arrhenius law
    k = A_dynamic * np.exp(-Ea * 1000 / (R * T))
    k_profile[i] = k

    # First-Order Differential Equation step: dV/dt = -k * V
    # For environmental spikes, we inject an influx rate to simulate host-led propagation
    if 35 <= current_t <= 45 or 70 <= current_t <= 75:
        dV_dt = (k * 1.8) - (k * V[i]) # Accelerated propagation overrides decay
    else:
        dV_dt = -k * V[i]              # Pure natural first-order decay

    V[i+1] = V[i] + dV_dt * dt
    # Keep baseline lower bound to represent persistent viral reservoir
    if V[i+1] < 0.1:
        V[i+1] = 0.1

# Ensure the final element of k_profile is filled for plotting
k_profile[-1] = k_profile[-2]

# 5. Plotting the Results for Publication
plt.figure(figsize=(10, 6))
plt.plot(t, V, color='#1f77b4', linewidth=2.5, label='Pathogen Density $[V_t]$')

# Styling the plot to look like a professional peer-reviewed journal figure
plt.title('Deterministic Simulation of Zoonotic Pathogen Persistence & Recurrence', fontsize=12, fontweight='bold', pad=15)
plt.xlabel('Time (Arbitrary Units)', fontsize=11)
plt.ylabel('Relative Environmental Viral Load $[V]$', fontsize=11)
plt.grid(True, linestyle='--', alpha=0.5)

# Highlight environmental trigger zones
plt.axvspan(35, 45, color='green', alpha=0.15, label='Monsoon/Resource Catalyst Peak (A Spikes)')
plt.axvspan(70, 75, color='orange', alpha=0.15, label='Secondary Climatic Shift')

# Annotations for Manuscript Clarity
plt.text(15, 45, 'Asymptotic Decay Baseline\n$[V]_t = [V]_0 e^{-kt}$', fontsize=9, color='#555555', bbox=dict(facecolor='white', alpha=0.8, edgecolor='none'))
plt.text(47, 85, 'Recurrent Epidemic\nWave 1', fontsize=9, color='darkgreen', weight='bold')
plt.text(77, 50, 'Recurrent\nWave 2', fontsize=9, color='darkorange', weight='bold')
plt.text(85, 5, 'Asymptotic Persistence\n$[V]_t \\to 0$ ($t \\ll \\infty$)', fontsize=9, color='red')

plt.xlim(0, 100)
plt.ylim(0, 110)
plt.legend(loc='upper right', frameon=True, shadow=False, facecolor='white', edgecolor='#e0e0e0')
plt.tight_layout()

# Save image as a high-resolution file ready for manuscript submission
plt.savefig('kinetic_epidemiology_simulation.png', dpi=300)
plt.show()
