import json, sys

with open('C:/Users/kalom/Downloads/yerba/yerba_mate_biennial_growth_new.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

cell = nb['cells'][48]
src = ''.join(cell['source'])

# Find the block to replace by markers
START = '        # Scan context rows (above measurement header) for location/height/date.'
END = '        data_df.columns = new_columns'

start_idx = src.find(START)
end_idx = src.find(END)

if start_idx == -1 or end_idx == -1:
    print(f'Markers not found: start={start_idx}, end={end_idx}')
    sys.exit(1)

old_block = src[start_idx:end_idx + len(END)]

new_block = """        # ================================================================
        # LOCATION RESOLUTION (3-strategy approach):
        # 1. Context rows: scan data rows above the header for location keywords.
        # 2. Column-name scan with forward-fill into Unnamed placeholder columns.
        # 3. Backward-fill any remaining leading Unknowns.
        # ================================================================

        # Strategy 1: scan data rows ABOVE the measurement header row
        col_location_ctx = {}
        col_height_ctx = {}
        col_date_ctx = {}
        for ctx_row_idx in range(header_row_idx):
            row = processed_df.iloc[ctx_row_idx]
            current_label = ""
            for col_idx in range(len(row)):
                val = row.iloc[col_idx]
                if pd.notna(val) and str(val).strip():
                    current_label = str(val).strip()
                if current_label:
                    loc = identify_location_enhanced(current_label)
                    ht = extract_height(current_label)
                    dt = extract_date_from_column(current_label)
                    if loc != "Unknown":
                        col_location_ctx[col_idx] = loc
                    if ht is not None:
                        col_height_ctx[col_idx] = ht
                    if dt is not None:
                        col_date_ctx[col_idx] = dt

        # Strategy 2: scan column names (Row 0) with forward-fill into Unnamed siblings
        # This handles header_row_idx=0 and NaN-padded FR/R:FR triplet columns
        current_label = ""
        for col_idx, col_name in enumerate(processed_df.columns):
            col_str = str(col_name)
            if not col_str.startswith("Unnamed:") and col_str.strip():
                current_label = col_str.strip()
            if current_label:
                loc = identify_location_enhanced(current_label)
                ht = extract_height(current_label)
                dt = extract_date_from_column(current_label)
                if loc != "Unknown" and col_idx not in col_location_ctx:
                    col_location_ctx[col_idx] = loc
                if ht is not None and col_idx not in col_height_ctx:
                    col_height_ctx[col_idx] = ht
                if dt is not None and col_idx not in col_date_ctx:
                    col_date_ctx[col_idx] = dt

        # PASS 1: collect raw attributes per column
        raw_attrs = []
        for i, (orig_col, meas_header) in enumerate(zip(processed_df.columns, measurement_headers)):
            if i == 0:
                raw_attrs.append({"index": i, "type": "time", "orig": orig_col,
                                   "meas_type": "Time", "location": None,
                                   "height": None, "date": None, "is_placeholder": False})
                continue
            meas_type = identify_measurement_type(orig_col, meas_header)
            location = identify_location_enhanced(orig_col)
            height = extract_height(orig_col)
            date = extract_date_from_column(str(orig_col))
            if location == "Unknown" and i in col_location_ctx:
                location = col_location_ctx[i]
            if height is None and i in col_height_ctx:
                height = col_height_ctx[i]
            if date is None and i in col_date_ctx:
                date = col_date_ctx[i]
            orig_str = str(orig_col)
            is_placeholder = (orig_str.startswith("Unnamed:") or
                              (orig_str.strip().lstrip("-").isdigit()))
            raw_attrs.append({"index": i, "type": "data", "orig": orig_col,
                              "meas_type": meas_type, "location": location,
                              "height": height, "date": date,
                              "is_placeholder": is_placeholder})

        # PASS 2: forward-fill location into Unnamed placeholder columns
        last_loc = "Unknown"
        last_height = None
        for attrs in raw_attrs:
            if attrs["type"] == "time":
                continue
            if attrs["location"] != "Unknown":
                last_loc = attrs["location"]
                if attrs["height"] is not None:
                    last_height = attrs["height"]
            elif attrs["is_placeholder"] and last_loc != "Unknown":
                attrs["location"] = last_loc
                if attrs["height"] is None:
                    attrs["height"] = last_height

        # PASS 3: backward-fill any remaining leading Unknowns
        first_loc = "Unknown"
        first_height = None
        for attrs in raw_attrs:
            if attrs["type"] == "data" and attrs["location"] != "Unknown":
                first_loc = attrs["location"]
                first_height = attrs["height"]
                break
        for attrs in raw_attrs:
            if attrs["type"] == "data" and attrs["location"] == "Unknown":
                attrs["location"] = first_loc
                if attrs["height"] is None:
                    attrs["height"] = first_height
            elif attrs["type"] == "data":
                break

        # PASS 4: build final column names from resolved attributes
        new_columns = []
        column_counter = {}
        for attrs in raw_attrs:
            if attrs["type"] == "time":
                new_columns.append("Time")
                continue
            location = attrs["location"]
            height = attrs["height"]
            date = attrs["date"]
            meas_type = attrs["meas_type"]

            parts = []
            if date:
                parts.append(f"Date_{date}")
            if location != "Unknown":
                parts.append(location)
            if height:
                parts.append(f"{height}m")
            if meas_type != "Unknown":
                parts.append(meas_type)

            new_name = "_".join(parts) if parts else f"Col_{attrs['index']}"

            if new_name in column_counter:
                column_counter[new_name] += 1
                new_name = f"{new_name}_dup{column_counter[new_name]}"
            else:
                column_counter[new_name] = 0

            new_columns.append(new_name)

        data_df.columns = new_columns"""

fixed = src[:start_idx] + new_block + src[end_idx + len(END):]
cell['source'] = fixed

with open('C:/Users/kalom/Downloads/yerba/yerba_mate_biennial_growth_new.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print('Three-pass location fix applied successfully!')
print(f'Replaced {len(old_block)} chars with {len(new_block)} chars')
