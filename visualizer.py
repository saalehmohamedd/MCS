import matplotlib.pyplot as plt
import numpy as np


def create_propagation_plot(frequency_mhz, wavelength):
    fig, ax = plt.subplots(figsize=(6, 4), dpi=100)

    fig.patch.set_facecolor('#2b2b2b')
    ax.set_facecolor('#e6f2ff')

    # Ground
    x = np.linspace(0, 100, 300)
    y_ground = -0.01 * (x - 50) ** 2 + 10
    ax.plot(x, y_ground, color='green', linewidth=3)
    ax.fill_between(x, y_ground, 0, color='green', alpha=0.4)

    # Ionosphere
    ionosphere_height = 85
    ax.axhline(
        ionosphere_height,
        linestyle='--',
        linewidth=2,
        color='blue',
        label="Ionosphere"
    )

    # Transmitter & Receiver
    tx = (10, 15)
    rx = (90, 15)
    ax.plot(tx[0], tx[1], 'ro')
    ax.plot(rx[0], rx[1], 'ro')

    # ===============================
    # PHYSICALLY CORRECT LOGIC
    # ===============================

    if frequency_mhz < 3:
        title = "LF / MF — Ground Wave Dominant"

        ax.plot(
            x[30:270],
            y_ground[30:270] + 2,
            linestyle=':',
            linewidth=4,
            color='orange',
            label="Ground Wave (Strong)"
        )

        ax.plot(
            [tx[0], 50, rx[0]],
            [tx[1], ionosphere_height, rx[1]],
            linestyle='-.',
            linewidth=1.5,
            color='purple',
            label="Sky Wave (Weak)"
        )

    elif frequency_mhz < 30:
        title = "HF (3–30 MHz) — Sky Wave Dominant"

        ax.plot(
            [tx[0], 50, rx[0]],
            [tx[1], ionosphere_height, rx[1]],
            linestyle='-.',
            linewidth=4,
            color='purple',
            label="Sky Wave (Strong)"
        )

        ax.plot(
            x[30:270],
            y_ground[30:270] + 1.5,
            linestyle=':',
            linewidth=2,
            color='orange',
            label="Ground Wave (Moderate)"
        )

        ax.plot(
            [tx[0], rx[0]],
            [tx[1], rx[1]],
            linewidth=1,
            linestyle='--',
            color='red',
            label="LOS (Weak)"
        )

    elif frequency_mhz < 300:
        title = "VHF / UHF — Line-of-Sight Dominant"

        ax.plot(
            [tx[0], rx[0]],
            [tx[1], rx[1]],
            linewidth=3,
            color='red',
            label="LOS (Strong)"
        )

    else:
        title = "Microwave — Strict LOS"

        ax.plot(
            [tx[0], rx[0]],
            [tx[1], rx[1]],
            linewidth=4,
            color='red',
            label="Strict LOS"
        )

    ax.set_title(title, fontsize=10, color="white")
    ax.legend(fontsize=8)
    ax.axis("off")

    return fig
