import pandas as pd

# Load data
new_file_path = "2021_wld_new.csv"
old_file_path = "2021_wld_old.csv"
product_mapping  = "product_mapping.csv"
flow_mapping  = "flow_mapping.csv"

df_new = pd.read_csv(new_file_path)
df_old = pd.read_csv(old_file_path)
df_map_product = pd.read_csv(product_mapping)
df_map_flow = pd.read_csv(flow_mapping)

# Convert mapping to dictionary
mapping_product_dict = dict(zip(df_map_product["New_Format"], df_map_product["Old_Format"]))
mapping_flow_dict = dict(zip(df_map_flow["New_Format"], df_map_flow["Old_Format"]))

# Apply mapping
df_new["Product"] = df_new["Product"].map(mapping_product_dict)
df_new["Flow"] = df_new["Flow"].map(mapping_flow_dict)
df_new.rename(columns={'Flow': 'Flow type'}, inplace=True)

# Extract relevant columns from old format
old_columns = df_old.columns.tolist()

# Pivot new data to match old format
pivot_df = df_new.pivot_table(index=['Flow type'],
                              columns='Product',
                              values='OBS_VALUE',
                              aggfunc='sum').reset_index()

# Rename columns to match old format where possible
column_mapping = {col: col for col in pivot_df.columns if col in old_columns}
pivot_df.rename(columns=column_mapping, inplace=True)

# Ensure all expected columns exist
for col in old_columns:
    if col not in pivot_df.columns:
        pivot_df[col] = 100000  # Fill missing columns with zeros

# Reorder columns to match old format
pivot_df = pivot_df[old_columns]

# Reorder index to match old format
pivot_df.set_index("Flow type", inplace=True)
df_old.set_index("Flow type", inplace=True)
pivot_df = pivot_df.reindex(df_old.index)
pivot_df.reset_index(drop=False, inplace=True)


# pivot_df = pivot_df[old_columns]

# Save the reformatted file
pivot_df.to_csv("2021_wld_new_reformatted.csv", index=False)

print("Reformatted CSV saved as '2021_wld_new_reformatted.csv'")