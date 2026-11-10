import numpy as np

class SkinLayer:
    def __init__(self, name, thickness_cm, absorption):
        self.name = name
        self.thickness = thickness_cm
        self.absorption = absorption

    def transmit(self, intensity):
        return intensity * np.exp(
            -self.absorption * self.thickness
        )

print("All thicknesses will be based on typical human skin values for each layer.")
# User inputs thicknesses in centimeters
epidermis_thickness = float(
    input("Enter epidermis thickness (cm): ")
)

dermis_thickness = float(
    input("Enter dermis thickness (cm): ")
)

hypodermis_thickness = float(
    input("Enter hypodermis thickness (cm): ")

)

#Melanin factor
melanin_factor = 1.0

# Absorption coefficients
epidermis_mu = 1.0
dermis_mu = 0.4
hypodermis_mu = 0.15

# Create layer models
epidermis = SkinLayer(
    "Epidermis",
    epidermis_thickness,
    epidermis_mu
)

dermis = SkinLayer(
    "Dermis",
    dermis_thickness,
    dermis_mu
)

hypodermis = SkinLayer(
    "Hypodermis",
    hypodermis_thickness,
    hypodermis_mu
)

# Initial light intensity
I0 = 100

# Run simulation
I1 = epidermis.transmit(I0)
I2 = dermis.transmit(I1)
I3 = hypodermis.transmit(I2)

Blocked = 100 - I3

print("\nRESULTS")
print("---------------------")
print(f"Melanin Factor: {melanin_factor:.2f}")
print(f"Initial Intensity: {I0:.2f}%")
print(f"After Epidermis: {I1:.2f}%")
print(f"After Dermis: {I2:.2f}%")
print(f"After Hypodermis: {I3:.2f}%")
print(f"FINAL UVA TRANSMISSION: {I3:.2f}%")
print(f"Blocked: {Blocked:.2f}%")
print("---------------------")


#MONTE CARLO SIM
runs = 10000
transmissions = []
for _ in range(runs):

    #Randomly vary thickness + or - 10%
    epi_t = np.random.normal(epidermis_thickness, epidermis_thickness * 0.10)
    der_t = np.random.normal(dermis_thickness, dermis_thickness * 0.10)
    hypo_t = np.random.normal(hypodermis_thickness, hypodermis_thickness * 0.10)

    #Prevent negative thicknesses
    epi_t = max(epi_t, 0)
    der_t = max(der_t, 0)
    hypo_t = max(hypo_t, 0)

    I = I0

    I *= np.exp(-epidermis_mu * epi_t)
    I *= np.exp(-dermis_mu * der_t)
    I *= np.exp(-hypodermis_mu * hypo_t)
    transmissions.append(I)

transmissions = np.array(transmissions)

print("\nMONTE CARLO RESULTS")
print("---------------------")
print(f"Number of trials: {runs}")
print(f"Mean Transmission: {np.mean(transmissions):.2f}%")
print(f"Minimum transmission: {np.min(transmissions):.2f}%")
print(f"Maximum transmission: {np.max(transmissions):.2f}%")
print(f"Standard Deviation: {np.std(transmissions):.2f}%")
print(f"95% CI: {np.percentile(transmissions, 2.5):.2f}% "
      f"to {np.percentile(transmissions, 97.5):.2f}%")
print("---------------------")



