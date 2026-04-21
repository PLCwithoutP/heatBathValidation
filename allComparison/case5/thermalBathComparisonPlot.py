import pandas as pd
import matplotlib.pyplot as plt

path = './'
# Load the CSV files
mutationpp_df = pd.read_csv(path+'mutationpp_5air_reacting.csv')
lemans_df = pd.read_csv(path+'LeMANS.csv', header=None)
lemans_df.columns = ['Time (s)', 'Temperature_tr']
hy2Foam_df = pd.read_csv(path+'hy2Foam.csv', header=None)
hy2Foam_df.columns = ['Time (s)', 'Temperature_tr']
dsmc_df = pd.read_csv(path+'dsmcFoam.csv', header=None)
dsmc_df.columns = ['Time (s)', 'Temperature_tr']
eilmer5_df = pd.read_csv(path+'eilmer5_6reactions_thermalBath.csv')
eilmer5_df.columns = ['Time (s)', 'Temperature_tr']
nexaFoam_df = pd.read_csv(path+'nexaFoam.csv')
nexaFoam_df.columns = ['Time (s)', 'Temperature_tr']
nexaFoam_mpp_df = pd.read_csv(path+'nexaFoam_mpp.csv')
nexaFoam_mpp_df.columns = ['Time (s)', 'Temperature_tr']
# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(mutationpp_df['Time (s)'], mutationpp_df['Temperature_tr'], label='SU2-Mutation++', color='blue')
#plt.plot(native_df['Time (s)'], native_df['Temperature_tr'], label='SU2-Native Library', color='red')
plt.plot(lemans_df['Time (s)'], lemans_df['Temperature_tr'], label='LeMANS', color='green')
plt.plot(hy2Foam_df['Time (s)'], hy2Foam_df['Temperature_tr'], label='hy2Foam', color='orange')
plt.plot(dsmc_df['Time (s)'], dsmc_df['Temperature_tr'], label='dsmcFoam', color='black', marker='+', linestyle='None')
plt.plot(eilmer5_df['Time (s)'], eilmer5_df['Temperature_tr'], label='eilmer5', color='purple')
plt.plot(nexaFoam_df['Time (s)'], nexaFoam_df['Temperature_tr'], label='nexaFoam', color='red')
plt.plot(nexaFoam_mpp_df['Time (s)'], nexaFoam_mpp_df['Temperature_tr'], label='nexaFoam-Mutation++', color='black')
# Set log scale for x-axis
plt.xscale('log')

# Add labels, legend, and grid
plt.xlabel('Time (s)')
plt.ylabel('Temperature (K)')
plt.title('Air-5 Reacting Flow')
#plt.title('Mutation++ vs. Native TC Library')
plt.legend()
plt.grid(True)
plt.tight_layout()

# Save the plot
plt.savefig(path+'air5_mppvsnative_extended.png')
plt.savefig(path+'air5_mppvsnative_extended.svg',format='svg')
plt.show()

