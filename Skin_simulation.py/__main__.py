import numpy as np
import tkinter as tk

class SkinLayer:
    def __init__(self, name, thickness_cm, absorption):
        self.name = name
        self.thickness = thickness_cm
        self.absorption = absorption

    def transmit(self, intensity):
        return intensity * np.exp(
            -self.absorption * self.thickness
        )

def run_simulation():
        try:
            epidermis_thickness = float(epidermis_entry.get())
            dermis_thickness = float(dermis_entry.get())
            hypodermis_thickness = float(hypodermis_entry.get())

            #absorption coefficients
            epidermis_mu = 1.0
            dermis_mu = 0.4
            hypodermis_mu = 0.15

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

            #simulate light transmission through the skin layers
            I0 = 100.0

            I1 = epidermis.transmit(I0)
            I2 = dermis.transmit(I1)
            I3 = hypodermis.transmit(I2)

            blocked = 100 - I3

            #Monte Carlo sim
            runs = 10000
            transmissions = []

            for _ in range(runs):
                   epi_t = np.random.normal(epidermis_thickness, epidermis_thickness * 0.10)
                   derm_t = np.random.normal(dermis_thickness, dermis_thickness * 0.10)
                   hypo_t = np.random.normal(hypodermis_thickness, hypodermis_thickness * 0.10)

                   epi_t = max(epi_t, 0)
                   derm_t = max(derm_t, 0)
                   hypo_t = max(hypo_t, 0)

                   I = I0

                   I *= np.exp(-epidermis_mu * epi_t)
                   I *= np.exp(-dermis_mu * derm_t)
                   I *= np.exp(-hypodermis_mu * hypo_t)

                   transmissions.append(I)
            transmissions = np.array(transmissions)


            results = f"""
SKIN LIGHT ATTENUATION RESULTS
==================================================

Initial Intensity : {I0:.2f}%

After Epidermis: {I1:.2f}%
After Dermis: {I2:.2f}%
After Hypodermis: {I3:.2f}%

FINAL UVA TRANSMISSION: {I3:.2f}%
Blocked: {blocked:.2f}%

====================================================
MONTE CARLO RESULTS
====================================================

Trials: {runs}

Mean Transmission: {transmissions.mean():.2f}%
Standard Deviation: {transmissions.std():.2f}%
Minimum Transmission: {transmissions.min():.2f}%
Maximum Transmission: {transmissions.max():.2f}%
95% Simulation range: {np.percentile(transmissions, 2.5):.2f}% 
to 
{np.percentile(transmissions, 97.5):.2f}%
"""
            output_text.delete("1.0", tk.END)
            output_text.insert(tk.END, results)

        except ValueError:
            output_text.delete("1.0", tk.END)
            output_text.insert(tk.END, "Please enter valid numerical values for all skin layer thicknesses."
            )

#GUI WINDOW

root = tk.Tk()
root.title("Computational Skin UVA Light Attenuation Simulator")
root.geometry("850x750")

title = tk.Label(
       root,
       text="Computational Skin UVA Light Attenuation Simulator"
)
title.pack(pady=10)

instructions = tk.Label(
       root,
       text="Enter the thickness of each skin layer in centimeters.",
       font=("Arial", 12)
)
instructions.pack(pady=15)

#epidermis
tk.Label(
       root,
       text="Epidermis thickness (cm)"
).pack()

epidermis_entry = tk.Entry(root, width=20)
epidermis_entry.pack()
epidermis_entry.insert(0, "0.1")

#dermis
tk.Label(
       root,
       text="Dermis thickness (cm)"
).pack()

dermis_entry = tk.Entry(root, width=20)
dermis_entry.pack()
dermis_entry.insert(0, "0.2")

#Hypodermis
tk.Label(
       root,
       text="Hypodermis thickness (cm)"
).pack()

hypodermis_entry = tk.Entry(root, width=20)
hypodermis_entry.pack()
hypodermis_entry.insert(0, "0.5")

#button
run_button = tk.Button(
       root,
       text="Run Simulation",
       command=run_simulation,
       bg="lightblue",
       font=("Arial", 12, "bold")
)

run_button.pack(pady=15)

#Results box
output_text = tk.Text(
       root,
       width=90,
       height=27,
       font=("Consolas", 10)
)
output_text.pack(pady=10)

root.mainloop()