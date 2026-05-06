import json

nb_path = r'd:\semester6\Spatial Data Science\Lectures\variography.ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

# Create the code cell
code = """
import numpy as np
import gstools as gs
import matplotlib.pyplot as plt

# Retrieve coordinates and values (assuming previously defined in notebook)
x = mydata['X'].values
y = mydata['Y'].values
coords = np.vstack([x, y])
values = mydata['NPorosity'].values

# Define bin edges
max_dist = 3000
n_bins = 24
bin_edges = np.linspace(0, max_dist, n_bins + 1)

# Fit for Azimuth 0
az_0_rad = np.deg2rad(0)
lags_0, gamma_0 = gs.vario_estimate(
    coords, values, bin_edges=bin_edges, angles=az_0_rad, angles_tol=np.deg2rad(22.5), return_counts=False
)
model_0 = gs.Spherical(dim=2)
model_0.fit_variogram(lags_0, gamma_0, nugget=True)

# Fit for Azimuth 90
az_90_rad = np.deg2rad(90)
lags_90, gamma_90 = gs.vario_estimate(
    coords, values, bin_edges=bin_edges, angles=az_90_rad, angles_tol=np.deg2rad(22.5), return_counts=False
)
model_90 = gs.Spherical(dim=2)
model_90.fit_variogram(lags_90, gamma_90, nugget=True)

# Plotting the results
fig, axes = plt.subplots(1, 2, figsize=(15, 6))

axes[0].scatter(lags_0, gamma_0, label='Empirical Variogram (0°)')
model_0.plot(axes=axes[0])
axes[0].set_title(f'Azimuth 0° Spherical Fit\\nRange: {model_0.len_scale:.1f}, Sill: {model_0.var:.3f}')
axes[0].set_ylim(0, 1.5)

axes[1].scatter(lags_90, gamma_90, label='Empirical Variogram (90°)', color='orange')
model_90.plot(axes=axes[1])
axes[1].set_title(f'Azimuth 90° Spherical Fit\\nRange: {model_90.len_scale:.1f}, Sill: {model_90.var:.3f}')
axes[1].set_ylim(0, 1.5)

plt.tight_layout()
plt.show()

print("Isotropy assumption comment:")
print("By looking at the ranges for Azimuth 0 and Azimuth 90, we can evaluate geometric anisotropy.")
print(f"Azimuth 0 range: {model_0.len_scale:.1f}")
print(f"Azimuth 90 range: {model_90.len_scale:.1f}")
print("If these ranges differ significantly (e.g. by more than 20-30%), geometric anisotropy is present, and isotropy would not be a suitable assumption.")
"""

code_cell = {
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [line + "\n" for line in code.strip().split("\n")]
}
code_cell["source"][-1] = code_cell["source"][-1].rstrip("\n")

md_cell = {
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "**Answer:**\n",
        "\n",
        "**What does the nugget in the fitted model represent?**\n",
        "The nugget effect represents micro-scale variability or measurement error at distances smaller than the smallest sampling interval. It's the y-intercept of the variogram model.\n",
        "\n",
        "**Comment on isotropy:**\n",
        "As calculated in the cell above, if the ranges along azimuth 0 and 90 are substantially different, then spatial continuity varies by direction (geometric anisotropy), making an isotropic assumption unsuitable. If they are relatively close, an isotropic model could be sufficient."
    ]
}

nb['cells'].append(code_cell)
nb['cells'].append(md_cell)

with open(nb_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
