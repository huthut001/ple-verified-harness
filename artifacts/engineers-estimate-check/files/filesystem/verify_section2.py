import pandas as pd
import math

estimate_path = "/filesystem/Cost Estimates/DSR_Ph3_Engineers_Estimate.xlsx"
hgl_path = "/filesystem/Reports-Studies/DSR_Ph3_StormDrain_HGL.xlsx"

hgl_df = pd.read_excel(hgl_path, sheet_name='Pipe Schedule')
hgl_df.columns = hgl_df.iloc[2]
hgl_df = hgl_df.iloc[3:].reset_index(drop=True)
hgl_df['Length (LF)'] = pd.to_numeric(hgl_df['Length (LF)'], errors='coerce')
hgl_df['Diameter (in)'] = pd.to_numeric(hgl_df['Diameter (in)'], errors='coerce')
hgl_df['Rounded_Length'] = hgl_df['Length (LF)'].apply(lambda x: math.ceil(x) if pd.notna(x) else 0)
summary_hgl = hgl_df.groupby('Diameter (in)')['Rounded_Length'].sum().reset_index()

estimate_df = pd.read_excel(estimate_path, sheet_name='Estimate')
section_2_start_idx = estimate_df[estimate_df.iloc[:, 0].astype(str).str.contains("SECTION 2", case=False, na=False)].index[0]
section_3_start_idx = estimate_df[estimate_df.iloc[:, 0].astype(str).str.contains("SECTION 3", case=False, na=False)].index
section_2_end_idx = section_3_start_idx[0] if len(section_3_start_idx) > 0 else len(estimate_df)
section_2 = estimate_df.iloc[section_2_start_idx + 2 : section_2_end_idx].copy()
section_2.columns = ['Item', 'Description', 'Qty', 'Unit', 'UnitPrice', 'ExtCost']
section_2['Item'] = section_2['Item'].astype(str).str.strip().replace('nan', 'None')
section_2['Qty'] = pd.to_numeric(section_2['Qty'], errors='coerce')
section_2['UnitPrice'] = pd.to_numeric(section_2['UnitPrice'], errors='coerce')
section_2['ExtCost'] = pd.to_numeric(section_2['ExtCost'], errors='coerce')

mapping = {"2.04": 36, "2.06": 48, "2.08": 60}
changes = []
corrected_subtotal = 0

for i, row in section_2.iterrows():
    item_id = row['Item']
    if item_id == 'None' or 'Subtotal' in str(row['Description']):
        continue
    current_ext = row['ExtCost']
    if item_id in mapping:
        target_diam = mapping[item_id]
        hgl_row = summary_hgl[summary_hgl['Diameter (in)'] == target_diam]
        if not hgl_row.empty:
            hgl_qty = hgl_row['Rounded_Length'].values[0]
            if row['Qty'] != hgl_qty:
                new_ext = hgl_qty * row['UnitPrice']
                changes.append({
                    'Item': item_id,
                    'Description': row['Description'],
                    'Qty_Old': row['Qty'],
                    'Qty_New': hgl_qty,
                    'Price': row['UnitPrice'],
                    'Ext_Old': row['ExtCost'],
                    'Ext_New': new_ext,
                    'Sheet': 'HGL Pipe Schedule'
                })
                current_ext = new_ext
    if pd.notna(current_ext):
        corrected_subtotal += current_ext

print(f"Corrected Section 2 Subtotal: {corrected_subtotal}")
print("\nChanges Table:")
print(pd.DataFrame(changes))
