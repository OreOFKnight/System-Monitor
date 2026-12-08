import customtkinter as ctk
import psutil as ps

def getRamPercent():
    return ps.virtual_memory().percent

def getRamUsage():
    return ps.virtual_memory().used / (1024 ** 3)

def getDiskUsage():
    return ps.disk_usage('/').percent

def getCpuPercent():
    return ps.cpu_percent(interval=None)

def updateLabels():
    ramPercentLabel.configure(text=f"RAM Usage: {getRamPercent()}%")
    ramUsageLabel.configure(text=f"RAM Usage (GB): {getRamUsage():.2f} GB")
    diskLabel.configure(text=f"Disk Usage: {getDiskUsage()}%")
    cpuLabel.configure(text=f"CPU Usage: {getCpuPercent()}%")
    app.after(1000, updateLabels)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("System Monitor")
app.geometry("600x600")

titleLabel = ctk.CTkLabel(
    app,
    font=("Arial", 28),
    text="System Monitor"
)

ramPercentLabel = ctk.CTkLabel(
    app,
    font=("Arial", 18),
    text=f"RAM Usage: {getRamPercent()}%"
)

ramUsageLabel = ctk.CTkLabel(
    app,
    font=("Arial", 18),
    text=f"RAM Usage (GiB): {getRamUsage():.2f} GiB"
)

diskLabel = ctk.CTkLabel(
    app,
    font=("Arial", 18),
    text=f"Disk Usage: {getDiskUsage()}%"
)

cpuLabel = ctk.CTkLabel(
    app,
    font=("Arial", 18),
    text=f"CPU Usage: {getCpuPercent()}%"
)

titleLabel.pack(pady=20)
ramPercentLabel.pack(pady=10)
ramUsageLabel.pack(pady=10)
diskLabel.pack(pady=10)
cpuLabel.pack(pady=10)

app.after(1000, updateLabels)

app.mainloop()
