
#  Craigslist Used Car Price Trends – Capstone Project

This project explores pricing trends in the used car market using a publicly available Craigslist Cars and Trucks dataset. It demonstrates a full ETL pipeline with data extraction, cleaning, transformation, and an interactive Streamlit dashboard for visual exploration.

---

##  Project Objectives

- Identify how car price varies based on mileage, year, condition, fuel type, and location.
- Engineer features such as car age and value per mile to analyse depreciation trends.
- Clean and transform 450,000+ rows of messy real-world data.
- Provide an interactive dashboard for filtering by region, fuel, and condition.

---

##  Dataset

- **Source**: [Kaggle – Craigslist Cars and Trucks](https://www.kaggle.com/datasets/austinreese/craigslist-carstrucks-data)
- **Size**: ~450,000 records
- **Key Columns**: price, year, manufacturer, model, condition, odometer, fuel, transmission, state, posting date

---

##  Project Structure

```
📁 data/             - raw, processed, and output data
📁 config/           - config files for environment or database settings
📁 src/              - modular ETL logic (extract, transform, load)
📁 scripts/          - main pipeline runner (run_etl.py)
📁 tests/            - pytest unit tests for transformations
📁 app/              - Streamlit dashboard
📁 notebooks/        - exploratory data analysis (optional)
📁 docs/             - screenshots or diagrams
📄 requirements.txt  - project dependencies
```

---

##  How to Run

1. Clone the repository and navigate to the project folder.
2. Install dependencies:
    ```
    pip install -r requirements.txt
    ```
3. Run the ETL pipeline:
    ```
    python scripts/run_etl.py
    ```
4. Launch the Streamlit dashboard:
    ```
    streamlit run app/streamlit_app.py
    ```

---

##  Testing

- Unit tests written using `pytest`
- To run tests:
    ```
    pytest tests/
    ```

---

##  Visuals

*Screenshot or GIF of your Streamlit dashboard goes here*

---

##  Reflection & Future Improvements

- Improve detection and handling of extreme outliers
- Add predictive pricing model using regression
- Deploy dashboard using Streamlit Community Cloud

---


## Overview

## Dataset

## Project structure

## How to run

## Testing

## Future work

## AI usage statement

## User stories
As a user, I want to see how car prices change with mileage so I can understand depreciation.

As a user, I want to filter listings by region to compare price differences.

As a data engineer, I want to clean inconsistent and missing values to ensure accurate analysis.

As a developer, I want to test my transformations so my ETL is reliable.


## Data Extraction

The `extract.py` script handles the ingestion of the `vehicles_messy.csv` dataset, downloaded from Kapple. It uses `pandas` to read the raw data and logs the process for transparency and potential debugging.

### Features
- Loads data from `data/raw/vehicles_messy.csv`
- Logs extraction steps and errors to `extract_data.log`
- Returns a raw `pandas.DataFrame` ready for the transforming

### Unit Tests
Unit tests are located in `tests/unit_tests/test_extract.py` and cover:
- Confirmation that function returns a pandas dataframe
- Confirmation that the dataframe is not empty
- Ensures the file is in the correct location
- Making sure all columns have been returned


 All extract tests pass using `pytest`.

###  How to Run
To execute the extract step standalone:
```bash
python3 scripts/run_etl.py


### Issues Faced During the Extract Phase (and How I Resolved Them)

#### Confusing Errors from `db_config.py`
- **Issue:** I kept getting errors like `"Configuration error: source_database dbname is set to 'error'"` even though I wasn’t using a database.
- **Cause:** The project had a `db_config.py` file that was being called by default in the template, even though I wasn’t using it.
- **Resolution:** I traced the error back to the default `extract.py` and cleaned up the code to only include logic for local CSV extraction. I ensured that only the relevant file-based logic was called.



### 3. **Not Knowing When to Run the Extract Script**
- **Issue:** I wasn’t sure how or when to run the extract script (`extract.py`) or whether it worked until I saw the logs and data.
- **Resolution:** I created a `run_etl.py` file inside `scripts/`, which calls the `extract_data()` function. This helped me run and test the pipeline end-to-end from the command line using:
  ```bash
  python3 scripts/run_etl.py
  ```


### 4. **Missing or Confusing File Paths**
- **Issue:** I wasn’t sure if the script was loading the correct CSV file or saving the output to the right place.
- **Resolution:** I explicitly defined the file path to `vehicles_messy.csv` using `os.path.join` and printed/logged the shape of the DataFrame to confirm it was loading correctly.

---

### 5. **Uncertainty Around Testing**
- **Issue:** I wasn’t sure when or how to test the extract logic.
- **Resolution:** I created a `test_extract.py` in `tests/unit_tests/`, used `pytest`, and confirmed everything worked by running:
  ```bash
  pytest tests/unit_tests/test_extract.py
  ```
  All tests passed and confirmed the extract function behaves correctly and reliably.


