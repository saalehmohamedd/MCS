def calculate_wavelength(frequency_mhz):
    """
    Input: Frequency in MHz
    Output: Wavelength in meters
    Formula: λ = c / f
    """
    try:
        c = 3e8
        f = float(frequency_mhz)

        if f <= 0:
            return None, "Frequency must be positive"

        f_hz = f * 1e6
        wavelength = c / f_hz
        return wavelength, None

    except ValueError:
        return None, "Invalid input"


def get_wave_band(frequency_mhz):
    if frequency_mhz < 3:
        return "LF (Low Frequency)"
    elif frequency_mhz < 30:
        return "HF (High Frequency)"
    elif frequency_mhz < 300:
        return "VHF (Very High Frequency)"
    elif frequency_mhz < 3000:
        return "UHF (Ultra High Frequency)"
    else:
        return "Microwave"


def suggest_propagation_mode(frequency_mhz):
    if frequency_mhz < 3:
        return "Ground Wave Dominant"
    elif frequency_mhz < 30:
        return "Sky Wave Dominant"
    elif frequency_mhz < 300:
        return "Line-of-Sight (LOS)"
    else:
        return "Strict LOS / Satellite"
