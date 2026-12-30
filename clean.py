import pandas as pd

df = pd.read_csv("netflix_titles_raw.csv")
raw_rows = len(df)
print("Missing values before:\n", df.isnull().sum())

# 1. Clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
df = df.rename(columns={"type": "content_type", "cast": "cast_members", "listed_in": "genres"})

# 2. Trim extra spaces and stray commas in text
for col in df.columns.drop("release_year"):
    df[col] = df[col].str.strip().str.replace(r"\s+", " ", regex=True)
for col in ["director", "cast_members", "country", "genres"]:
    df[col] = df[col].str.strip(" ,").replace("", pd.NA)

# 3. Remove duplicates (full row, then ignoring the ID)
df = df.drop_duplicates()
full_removed = raw_rows - len(df)
before = len(df)
df = df.drop_duplicates(subset=df.columns.drop("show_id"))
id_removed = before - len(df)

# 4. Missing values
text_cols = ["director", "cast_members", "country", "rating"]
df[text_cols] = df[text_cols].fillna("Unknown")

# 5. Standardize ratings (UR and NR both mean not rated)
df["rating"] = df["rating"].replace({"UR": "NR"})

# 6. Dates and data types (missing dates stay empty)
df["date_added"] = pd.to_datetime(df["date_added"], format="%B %d, %Y", errors="coerce")
df["year_added"] = df["date_added"].dt.year.astype("Int64")

# 7. Split duration into number and unit
parts = df["duration"].str.extract(r"(\d+)\s*(min|Season)")
df["duration_value"] = pd.to_numeric(parts[0]).astype("Int64")
df["duration_unit"] = parts[1].map({"min": "minutes", "Season": "seasons"})
df = df.drop(columns="duration")

# 8. Quality checks (flagged values are reported, not deleted)
print("Full duplicates removed:", full_removed)
print("Duplicates ignoring ID removed:", id_removed)
print("Rows:", raw_rows, "->", len(df))
print("Duplicate IDs:", df.show_id.duplicated().sum())
print("Added before release year:", (df.year_added < df.release_year).sum())
print("Release year range:", df.release_year.min(), df.release_year.max())
print("Movie length range:", df.loc[df.duration_unit == "minutes", "duration_value"].agg(["min", "max"]).tolist())
print("Missing values after:\n", df.isnull().sum())

df.to_csv("netflix_titles_cleaned.csv", index=False, date_format="%d-%m-%Y")
