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

# Absorption coefficients
epidermis_mu = 1.5
dermis_mu = 0.6
hypodermis_mu = 0.2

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

print("\nRESULTS")
print("---------------------")
print(f"Initial Intensity: {I0:.2f}%")
print(f"After Epidermis: {I1:.2f}%")
print(f"After Dermis: {I2:.2f}%")
print(f"After Hypodermis: {I3:.2f}%")


