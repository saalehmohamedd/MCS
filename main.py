import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

import logic
import visualizer
import spectrum_plot

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("EM Wave Propagation Visualizer")
        self.geometry("900x600")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=260)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        ctk.CTkLabel(
            self.sidebar,
            text="Wave Parameters",
            font=ctk.CTkFont(size=18, weight="bold")
        ).pack(pady=20)

        self.freq_entry = ctk.CTkEntry(
            self.sidebar,
            placeholder_text="Frequency (MHz)"
        )
        self.freq_entry.pack(padx=20, pady=10)

        self.calc_btn = ctk.CTkButton(
            self.sidebar,
            text="Simulate",
            command=self.calculate
        )
        self.calc_btn.pack(padx=20, pady=10)

        self.spec_btn = ctk.CTkButton(
            self.sidebar,
            text="Show Spectrum",
            command=self.show_spectrum
        )
        self.spec_btn.pack(padx=20, pady=10)

        self.lbl_wave = ctk.CTkLabel(self.sidebar, text="Wavelength: --")
        self.lbl_wave.pack(pady=5)

        self.lbl_band = ctk.CTkLabel(self.sidebar, text="Band: --")
        self.lbl_band.pack(pady=5)

        self.lbl_mode = ctk.CTkLabel(self.sidebar, text="Mode: --")
        self.lbl_mode.pack(pady=5)

        # Plot area
        self.plot_frame = ctk.CTkFrame(self)
        self.plot_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

        self.canvas = None
        self.display_plot(10, 30)

    def display_plot(self, freq, wavelength):
        if self.canvas:
            self.canvas.get_tk_widget().destroy()

        fig = visualizer.create_propagation_plot(freq, wavelength)
        self.canvas = FigureCanvasTkAgg(fig, master=self.plot_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def show_spectrum(self):
        if self.canvas:
            self.canvas.get_tk_widget().destroy()

        fig = spectrum_plot.plot_frequency_vs_wavelength()
        self.canvas = FigureCanvasTkAgg(fig, master=self.plot_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def calculate(self):
        freq_text = self.freq_entry.get()
        wavelength, error = logic.calculate_wavelength(freq_text)

        if error:
            self.lbl_wave.configure(text=f"Error: {error}", text_color="red")
            return

        freq = float(freq_text)
        band = logic.get_wave_band(freq)
        mode = logic.suggest_propagation_mode(freq)

        self.lbl_wave.configure(
            text=f"Wavelength: {wavelength:.2f} m",
            text_color="white"
        )
        self.lbl_band.configure(
            text=f"Band: {band}",
            text_color="cyan"
        )
        self.lbl_mode.configure(
            text=f"Mode: {mode}",
            text_color="orange"
        )

        self.display_plot(freq, wavelength)


if __name__ == "__main__":
    app = App()
    app.mainloop()
