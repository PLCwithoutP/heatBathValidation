import pandas as pd
import matplotlib.pyplot as plt
import re
from pathlib import Path

# === USER CONFIGURATION ===
# Set the directory containing VTKtoCSV output files
csv_directory = Path("./outputCSVs")
output_plot_path = "./postProcess/temperatures_vs_time_plot.png"
output_tr_data_path = "./postProcess/temperature_tr_vs_time_data.csv"
output_ve_data_path = "./postProcess/temperature_ve_vs_time_data.csv"
time_step = 1e-9  # Time step in seconds

# ==========================

# Collect all .csv files in the directory
file_paths = sorted(csv_directory.glob("*.csv"))

# Prepare lists
times = []
temperatures = []
data_points_tr = []
data_points_ve = []

# Extract data
for path in file_paths:
    match = re.search(r"_(\d+)\.csv$", path.name)
    if match:
        iteration = int(match.group(1))
        time = iteration * time_step

        df = pd.read_csv(path)
        if 'Temperature_tr' in df.columns and not df.empty:
            temperature = df['Temperature_tr'].iloc[0]
            #times.append(time)
            #temperatures.append(temperature)
            data_points_tr.append((time, temperature))
        if 'Temperature_ve' in df.columns and not df.empty:
            temperature = df['Temperature_ve'].iloc[0]
            #times.append(time)
            #temperatures.append(temperature)
            data_points_ve.append((time, temperature))

# Sort data by time
data_points_tr.sort()
data_points_ve.sort()

# Unpack sorted data
times, temperatures_tr = zip(*data_points_tr)
times, temperatures_ve = zip(*data_points_ve)

# Save extracted data to CSV
output_tr_df = pd.DataFrame({
    'Time (s)': times,
    'Temperature_tr': temperatures_tr
})
output_tr_df.to_csv(output_tr_data_path, index=False)

output_ve_df = pd.DataFrame({
    'Time (s)': times,
    'Temperature_ve': temperatures_ve
})
output_ve_df.to_csv(output_ve_data_path, index=False)
# Plotting
plt.figure(figsize=(8, 5))
plt.plot(times, temperatures_tr, marker='o')
plt.plot(times, temperatures_ve, marker='o')
plt.xscale('log')

#plt.title('Temperature_tr vs Time (Log Scale)')
plt.title('Vibrational Heating Thermal Bath')

plt.xlabel('Time (s) [log scale]')
plt.ylabel('Temperature (K)')
plt.grid(True, which="both", ls="--")
plt.tight_layout()
plt.savefig(output_plot_path)
plt.show()
print(f"Plot saved as {output_plot_path}")
print(f"Temperature_tr data saved as {output_tr_data_path}")
print(f"Temperature_ve data saved as {output_ve_data_path}")
