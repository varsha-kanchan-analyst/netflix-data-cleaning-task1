# Interview Questions

**1. What are missing values and how do you handle them?**
Absent entries (NaN, None, NaT). Find them with `isnull().sum()`. Then drop them, fill them (mean, median, mode or "Unknown") or leave them, depending on how many there are and why they are missing.

**2. How do you treat duplicate records?**
Find them with `duplicated()`, decide which columns define a unique record, check the matches, then use `drop_duplicates()`.

**3. dropna() vs fillna()?**
`dropna()` removes rows or columns with missing values. `fillna()` keeps them and replaces the gaps.

**4. What is outlier treatment and why is it important?**
Handling unusually extreme values, found with the IQR rule, z-scores or box plots. They can distort averages and models. Options are to keep, cap, transform or remove them, after checking whether they are errors.

**5. Explain standardizing data.**
In cleaning, it means making formats and labels consistent (case, spacing, units, category names). In statistics, it means rescaling to mean 0 and standard deviation 1: z = (x - mean) / std.

**6. How do you handle inconsistent date/time formats?**
Parse with `pd.to_datetime()`, stating the format where known, use `errors="coerce"`, then inspect the values that failed. Watch for day/month ambiguity and time zones.

**7. Common data cleaning challenges?**
Missing values, duplicates, inconsistent formats, typos, wrong types, outliers and unclear column meanings.

**8. How can you check data quality?**
Check completeness, uniqueness, validity, consistency, accuracy and timeliness, using profiling, range checks and cross-column rules.
