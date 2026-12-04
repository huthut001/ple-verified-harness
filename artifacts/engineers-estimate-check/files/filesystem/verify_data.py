import pandas as pd

estimate_path = "/filesystem/Cost Estimates/DSR_Ph3_Engineers_Estimate.xlsx"
hgl_path = "/filesystem/Reports-Studies/DSR_Ph3_StormDrain_HGL.xlsx"

try:
    estimate_xls = pd.ExcelFile(estimate_path)
    print("Estimate Sheets:", estimate_xls.sheet_names)
    estimate_dict = pd.read_excel(estimate_path, sheet_name=None)
    
    section_2_sheet = None
    for s in estimate_dict.keys():
        if "Section 2" in s or "Storm" in s or "Drain" in s:
            section_2_sheet = s
            break
            
    if section_2_sheet:
        print(f"Found potential Section 2 sheet: {section_2_sheet}")
        print(estimate_dict[section_2_sheet].head(50))
    else:
        print("Could not identify Section 2 sheet.")
except Exception as e:
    print(f"Error reading estimate: {e}")

try:
    hgl_xls = pd.ExcelFile(hgl_path)
    print("\nHGL Sheets:", hgl_xls.sheet_names)
    hgl_dict = pd.read_excel(hgl_path, sheet_name=None)
    for s in hgl_dict.keys():
        print(f"\nHGL Sheet ({s}) preview:\n", hgl_dict[s].head(20))
except Exception as e:
    print(f"Error reading HGL: {e}")
