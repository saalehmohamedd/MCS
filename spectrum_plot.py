import matplotlib.pyplot as plt
import numpy as np


def plot_frequency_vs_wavelength():
    c = 3e8
    freq_mhz = np.logspace(-1, 4, 200)
    freq_hz = freq_mhz * 1e6
    wavelength = c / freq_hz

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.loglog(freq_mhz, wavelength)

    ax.set_xlabel("Frequency (MHz)")
    ax.set_ylabel("Wavelength (m)")
    ax.set_title("Frequency vs Wavelength")
    ax.grid(True, which="both")

    return fig
