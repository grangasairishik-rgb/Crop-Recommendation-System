import pandas as pd

# ✅ Use FULL absolute path (change if needed)
file_path = r"C:\Users\Rishik\OneDrive\Desktop\mini project1\CropMLminiproject.xlsx"

# -----------------------------
# 1️⃣ Load Excel File Safely
# -----------------------------
xls = pd.ExcelFile(file_path)
print("Available Sheets:", xls.sheet_names)

# -----------------------------
# 2️⃣ Auto-detect Sheets
# -----------------------------
crop_sheet = None
state_sheet = None
central_sheet = None

for sheet in xls.sheet_names:
    name = sheet.lower()
    if "crop" in name:
        crop_sheet = sheet
    elif "state" in name:
        state_sheet = sheet
    elif "central" in name:
        central_sheet = sheet

print("Detected Sheets:")
print("Crop Sheet:", crop_sheet)
print("State Sheet:", state_sheet)
print("Central Sheet:", central_sheet)


# ==================================================
# 3️⃣ Clean Crop Recommendation (ML dataset)
# ==================================================
df_crop = pd.read_excel(file_path, sheet_name=crop_sheet)

df_crop.columns = df_crop.columns.str.strip().str.lower()
df_crop = df_crop.drop_duplicates()

numeric_cols = ['n', 'p', 'k', 'temperature', 'humidity', 'ph', 'rainfall']

for col in numeric_cols:
    df_crop[col] = pd.to_numeric(df_crop[col], errors='coerce')

df_crop = df_crop.dropna(subset=numeric_cols)

df_crop = df_crop[
    (df_crop['ph'] >= 0) & (df_crop['ph'] <= 14) &
    (df_crop['humidity'] >= 0) & (df_crop['humidity'] <= 100)
]

print("Cleaned crop dataset shape:", df_crop.shape)


# ==================================================
# 4️⃣ Clean Statewise Data
# ==================================================
if state_sheet:
    df_state = pd.read_excel(file_path, sheet_name=state_sheet)

    df_state.columns = df_state.columns.str.strip().str.lower()
    df_state = df_state.drop_duplicates()
    df_state = df_state.dropna(subset=['crop'])

    df_state['crop'] = df_state['crop'].str.strip().str.lower()

    print("Cleaned statewise shape:", df_state.shape)
else:
    print("No state sheet found.")


# ==================================================
# 5️⃣ Clean Central Data
# ==================================================
if central_sheet:
    df_central = pd.read_excel(file_path, sheet_name=central_sheet)

    df_central.columns = df_central.columns.str.strip().str.lower()
    df_central = df_central.drop_duplicates()
    df_central = df_central.dropna(subset=['crop'])

    if 'duration (days)' in df_central.columns:
        df_central['duration (days)'] = pd.to_numeric(
            df_central['duration (days)'], errors='coerce'
        )

    df_central['crop'] = df_central['crop'].str.strip().str.lower()

    print("Cleaned central shape:", df_central.shape)
else:
    print("No central sheet found.")


# ==================================================
# 6️⃣ Save Cleaned Files
# ==================================================
df_crop.to_csv("cleaned_crop_recommendation.csv", index=False)

if state_sheet:
    df_state.to_csv("cleaned_statewise.csv", index=False)

if central_sheet:
    df_central.to_csv("cleaned_central.csv", index=False)

print("All cleaning completed successfully.")