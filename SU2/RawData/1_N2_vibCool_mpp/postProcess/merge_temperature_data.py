import pandas as pd

def merge_temperature_data(tr_file, ve_file, output_file):
    # Load the CSV files
    df_tr = pd.read_csv(tr_file)
    df_ve = pd.read_csv(ve_file)

    # Merge the dataframes on the common Time column
    # Using how='outer' ensures that if there are any slight mismatches in 
    # time steps between the two files, no data points are dropped.
    merged_df = pd.merge(df_tr, df_ve, on="Time (s)", how="outer")

    # Rename the columns to match your desired output
    merged_df.rename(columns={
        "Time (s)": "Time",
        "Temperature_tr": "Temperature_TR"
        # "Temperature_ve" is already named correctly in the source file
    }, inplace=True)

    # Sort by time to ensure chronological order after the merge
    merged_df.sort_values(by="Time", inplace=True)

    # Save to a new CSV file without the index column
    merged_df.to_csv(output_file, index=False)
    print(f"Successfully merged data into {output_file}")

# Example usage:
merge_temperature_data(
    tr_file="tr_temperature_vs_time_data.csv",
    ve_file="ve_temperature_vs_time_data.csv",
    output_file="su2_merged_temperature_data.csv"
)
