with open("build_full_memo.py", "r") as f:
    code = f.read()

# Add cantSplit and tblHeader helper functions and apply them
old_tbl_code = """    def format_table_header(row, col_widths=None):
        for idx, cell in enumerate(row.cells):"""

new_tbl_code = """    def make_row_cant_split(row):
        trPr = row._element.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    def make_row_header(row):
        trPr = row._element.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

    def format_table_header(row, col_widths=None):
        make_row_cant_split(row)
        make_row_header(row)
        for idx, cell in enumerate(row.cells):"""

old_data_code = """    def format_table_data_cells(table, col_widths=None, alt_color="F8F9FA"):
        for r_idx, row in enumerate(table.rows[1:]):"""

new_data_code = """    def format_table_data_cells(table, col_widths=None, alt_color="F8F9FA"):
        for r_idx, row in enumerate(table.rows[1:]):
            make_row_cant_split(row)"""

assert old_tbl_code in code
assert old_data_code in code

code = code.replace(old_tbl_code, new_tbl_code).replace(old_data_code, new_data_code)

with open("build_full_memo.py", "w") as f:
    f.write(code)

print("Updated table splitting in build_full_memo.py successfully")
