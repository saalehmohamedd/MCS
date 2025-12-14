 # 📡 Electromagnetic Wave Propagation Visualizer

A **Python-based educational simulator** that visualizes how
**electromagnetic waves propagate** depending on frequency.\
The project combines **physics theory**, **signal propagation
concepts**, and a **modern GUI** to help students clearly understand how
different bands behave in real-world communication systems.

------------------------------------------------------------------------

## 🎯 Project Objective

The goal of this project is to: - Convert **frequency (MHz)** into
**wavelength (meters)** - Identify the **frequency band** - Determine
the **dominant propagation mode** - Display a **visual simulation** of
wave behavior

This makes the project ideal for: - Computer Architecture - Data
Communication - Wireless Communication - Physics of EM Waves - Final /
Mini academic projects

------------------------------------------------------------------------

## 🧠 Core Concepts Covered

### 1. Frequency & Wavelength

The project uses the fundamental EM equation:

\[ `\lambda `{=tex}= `\frac{c}{f}`{=tex} \]

Where: - ( c = 3 `\times 10`{=tex}\^8 ) m/s (speed of light) - ( f ) =
frequency in Hz

------------------------------------------------------------------------

### 2. Frequency Bands Classification

  Frequency Range   Band        Typical Use
  ----------------- ----------- ------------------
  \< 3 MHz          LF          Long-range radio
  3--30 MHz         HF          Shortwave radio
  30--300 MHz       VHF         FM, TV
  300--3000 MHz     UHF         Mobile, WiFi
  \> 3 GHz          Microwave   Satellite, Radar

------------------------------------------------------------------------

### 3. Propagation Modes

  Frequency     Dominant Mode
  ------------- -----------------------------------
  \< 3 MHz      Ground Wave
  3--30 MHz     Sky Wave (Ionospheric Reflection)
  30--300 MHz   Line of Sight
  \> 300 MHz    Strict LOS / Satellite

------------------------------------------------------------------------

## 🖥️ Application Features

✔ Modern GUI using **CustomTkinter**\
✔ Accurate physics-based logic\
✔ Real-time visualization\
✔ Frequency spectrum graph\
✔ Educational & exam-safe

------------------------------------------------------------------------

## 📂 Project Structure

    project/
    │
    ├── main.py              # GUI & application entry point
    ├── logic.py             # Physics calculations & band logic
    ├── visualizer.py        # Propagation simulation drawings
    ├── spectrum_plot.py     # Frequency vs wavelength graph
    └── README.md

------------------------------------------------------------------------

## 🧩 Module Explanation

### 🔹 `logic.py`

Responsible for: - Calculating wavelength - Determining frequency band -
Suggesting propagation mode

This module ensures **scientific correctness**.

------------------------------------------------------------------------

### 🔹 `visualizer.py`

Draws the **propagation behavior**: - Ground wave - Sky wave
(ionospheric reflection) - Line-of-sight transmission

The visualization changes dynamically based on frequency.

------------------------------------------------------------------------

### 🔹 `spectrum_plot.py`

Displays a **logarithmic graph**: - X-axis → Frequency (MHz) - Y-axis →
Wavelength (meters)

Helps understand inverse frequency--wavelength relation.

------------------------------------------------------------------------

### 🔹 `main.py`

-   Builds the GUI
-   Handles user input
-   Displays plots inside the window

Acts as the **controller** of the entire application.

------------------------------------------------------------------------

## 🚀 How to Run

### 1️⃣ Install Requirements

``` bash
pip install customtkinter matplotlib numpy pypandoc
```

### 2️⃣ Run the Application

``` bash
python main.py
```

------------------------------------------------------------------------

## 🧪 Example Test Values

  Frequency (MHz)   Expected Behavior
  ----------------- ----------------------
  0.5               Ground wave dominant
  10                Sky wave dominant
  100               Line of sight
  900               Strict LOS

------------------------------------------------------------------------

## 📌 Educational Value

This project: - Matches **real-world communication physics** - Suitable
for **demonstrations & viva** - Easy to extend (distance, antenna
height, noise models)

------------------------------------------------------------------------

## 🔮 Future Improvements

-   Distance-based attenuation
-   Antenna height control
-   Real ionospheric layers (D, E, F)
-   Export graphs as images

------------------------------------------------------------------------

## 👨‍🎓 Author

Developed as an **academic-focused simulation** to bridge the gap
between **theory and visualization**.

------------------------------------------------------------------------

> ⚠️ Note: This project prioritizes **conceptual correctness** over
> complex RF engineering formulas to remain student-friendly.
