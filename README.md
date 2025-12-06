#  Craigslist Used Car Listing - Exploring Value in the Second-Hand Market

This project explores pricing trends in the used car market using a publicly available Craigslist Cars and Trucks dataset. It demonstrates a full ETL pipeline with data extraction, cleaning, transformation, and an interactive Streamlit dashboard for visual exploration.


## Epic:
As a car enthusiast who’s always scrolling through AutoTrader and Craigslist listings, I’ve often wondered how mileage, fuel type, and region affect pricing. This project let me explore that data first-hand through a full ETL pipeline, creating a Streamlit dashboard to share findings and practice agile delivery in a team setting.
---

## User Stories
- As a user, I want to see how car prices change with mileage so I can understand depreciation.
- As a user, I want to filter listings by region to compare price differences.
- As a data engineer, I want to clean inconsistent and missing values to ensure accurate analysis.
- As a developer, I want to test my transformations so my ETL is reliable.


## Why This Dataset?
I’m genuinely passionate about cars and love exploring the used market just for fun. This Craigslist dataset was the perfect playground: 450,000 rows of raw, messy listings filled with the kinds of inconsistencies you’d expect in real life. That made it ideal for demonstrating strong cleaning logic, testing, and visual storytelling.

## Tools & Packages Used
- **pandas** – Core data manipulation
- **numpy** – For calculations like price per mile
- **Streamlit** – To create an interactive dashboard
- **pytest** – For unit and component testing
- **Altair** – Simple yet customisable visualisation library
- **pathlib / os** – Safe file handling and pathing across platforms
- **logging** – Robust, readable logging for debugging


## Agile Teamwork & Structure
I worked iteratively, testing each part of the pipeline as I built it. I used a Kanban board to manage my workflow and collaborated with peers to share blockers and breakthroughs. Everything is modular and clearly structured for collaboration:

📁 **src/** - extract, transform, load logic  
📁 **tests/** - pytest suites (unit, component, integration)  
📁 **streamlit_app/** - dashboard pages and data utils  
📁 **scripts/** - run_etl.py (includes automatic dashboard launch)

![alt text](docs/image-2.png)

## Extract

The extract phase reads the raw CSV using pandas. I kept this step light: just validation (file path, shape) and logging. I used @st.cache_data in the Streamlit loader to avoid repeated loads.

**Challenges:**

- Mac and Windows path compatibility issues (especially with Path() vs string paths). I had to ensure run_etl.py worked regardless of OS or folder depth.
- Accidentally ran older test files, thinking extract had failed — fixed by adding better logging.

![alt text](docs/image-3.png)

## Transform
This was the most technically challenging but rewarding part of the project:

- Cleaned 25+ columns with inconsistent formats  
- Handled outliers (e.g. million-mile cars)  
- Removed emojis and symbols  
- Simplified categories like fuel type, paint colour, and transmission  
- Standardised messy manufacturer and model names using **fuzzy matching** (TheFuzz), which helped correct variations like “Chevy” vs “Chevrolet” or “Mercedez” vs “Mercedes-Benz”  
- Created insight columns: `price_per_mile`, `vehicle_age`, `is_budget_car`  
- Added state name expansion, date parsing, and string truncation


![alt text](docs/image-4.png)

![alt text](docs/image-5.png)

![alt text](docs/image-6.png)

## Load
Final data was saved into two locations:

`data/processed/vehicles_cleaned.csv`  
and  
`data/output/vehicles_final_output.csv`

![alt text](docs/image-7.png)

## Testing:
- Unit tests: for extract and transform functions (e.g. output is not empty, column count is correct)
- Component tests: for load functions (e.g. file saves, values persist)
- Integration test: one `test_end_to_end_pipeline()` that runs everything on the real messy CSV and confirms that output files are created and consistent.

I also wrote **component and integration tests** for these to ensure transformations worked as expected across the pipeline.

![alt text](docs/image-8.png)

### Streamlit Dashboard

After ETL, I built a multi-page Streamlit dashboard, organised like this:

- Price vs Mileage – scatter plot + filters
- Price by Region – bar chart to compare states
- Price Bands – explore how cars differ in value at low, medium, and high mileage

To avoid 325MB memory errors, I filtered the data in each page script before plotting. I also made the filter widgets small and fast to respond.

## Most Interesting Insight 
In many states, older budget cars below £3000 were *not* necessarily more likely to have high mileage — suggesting a pocket of undervalued, reliable listings. This contradicted my assumption and showed how regional filters really matter when car shopping.

## Challenges Faced
- **Windows/Mac Compatibility:** File paths and environment handling caused repeated bugs until I enforced use of `Path()` objects and project-root-relative logic.
- **Large Dataset Crashing Dashboard:** The Streamlit dashboard broke due to dataset size; I fixed this by lazy loading and slicing the data based on filters before rendering.

## Future Improvements
- Add tooltips and hover info to graphs to support accessibility
- Save user selections across pages with session state
- Limit heavy chart rendering for faster performance
- Incorporate a heat map showing how different areas car value and depreciation rate differ
