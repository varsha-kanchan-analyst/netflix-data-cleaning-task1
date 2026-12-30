# Task 1: Data Cleaning and Preprocessing

**Dataset:** Netflix Movies and TV Shows (Kaggle dataset, downloaded from the TidyTuesday mirror dated 2021-04-20)
**Tools:** Python, Pandas

## Files
- `netflix_titles_raw.csv`: original data
- `clean.py`: cleaning script
- `netflix_titles_cleaned.csv`: cleaned data

Run with `pip install pandas`, then `python clean.py`.

## Summary of changes
- Rows went from 7,787 to 7,786. One duplicate was found after ignoring `show_id`.
- Filled missing values with "Unknown": director (2,389), cast (718), country (507), rating (7).
- Left 10 missing `date_added` values empty, so no dates are invented.
- Renamed `type`, `cast` and `listed_in` to `content_type`, `cast_members` and `genres`.
- Trimmed extra spaces and stray commas in text.
- Merged rating `UR` into `NR`.
- Converted `date_added` to dd-mm-yyyy and added `year_added`.
- Split `duration` into `duration_value` (integer) and `duration_unit`.

## Notes
- 12 titles have a year added earlier than the release year. They were kept for review.
- Old release years (from 1925) and movie lengths of 3 to 312 minutes were kept, as extreme values are not necessarily errors.
- `country` and `genres` can hold several comma-separated values.
- CSV files do not store data types. When reloading, use `parse_dates=["date_added"], dayfirst=True`.
