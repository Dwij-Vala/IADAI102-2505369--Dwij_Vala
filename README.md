# FootLens Analytics
## Player Injuries & Team Performance Dashboard

FootLens Analytics is an interactive Streamlit application built for the Mathematics for AI-II Summative Assessment, Scenario 1. It explores the relationship between football injury records, team match outcomes, player ratings and recorded recovery intervals.

## Features
- Executive overview with KPI cards and automated descriptive insights
- Injury type impact analysis using before-injury vs during-absence points per match
- Team win/draw/loss comparisons across before, absence and post-recovery phases
- Monthly injury frequency heatmap by team
- Player age vs team performance drop scatter plot
- Pre-injury and post-recovery player-rating comparisons
- Comeback leaderboard
- Team and season comparisons
- Descriptive statistics, correlation matrix and exploratory Welch t-test
- Sidebar filters for team, season, position, injury, age and date
- Data quality audit and CSV downloads

## Dataset
The supplied source file is stored at `data/football_injuries.csv`. The current supplied dataset has 656 rows and 42 source columns. The app retains the source columns and creates analytical columns during loading.

The dataset contains player/team identity, position, age, season, FIFA rating, injury type, injury and return dates, and up to three match observations in the before-injury, missed-match and after-injury phases.

## Run locally
Python 3.10+ is recommended.

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install and run:
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Create a GitHub repository using the repository naming convention given by your assignment.
2. Upload `app.py`, `requirements.txt`, `README.md`, the `utils/` folder and the dataset under `data/`.
3. Open Streamlit Community Cloud and connect your GitHub account.
4. Select the repository, branch and `app.py` as the main file.
5. Deploy and test the live application.
6. Add the deployed URL and screenshots to this README before submission.

## Project structure
```text
FootLens_Analytics_V2/
├── app.py
├── requirements.txt
├── README.md
├── PROJECT_METHODOLOGY.md
├── BUILD_VALIDATION.md
├── data/
│   └── football_injuries.csv
└── utils/
    ├── __init__.py
    ├── data.py
    ├── analysis.py
    └── charts.py
```

## Research questions
1. Which injury categories are associated with the largest reduction in team points per match during player absence?
2. How do win, draw and loss rates compare before injury, during absence and after recovery?
3. How do player ratings differ between recorded pre-injury and post-recovery matches?
4. Which teams and periods have the highest recorded injury counts?
5. Is player age associated with recovery duration or the team performance drop index?

## Analytical definitions
- **Recovery Days:** Calendar days between injury date and return date. Negative intervals are invalid. The app's recovery KPI and histogram focus on intervals from 0 to 365 days; all parsed intervals remain inspectable in the data table.
- **Match points:** Win = 3, draw = 1, loss/lose = 0.
- **Points per match:** Points divided by valid match results recorded in that phase.
- **Team Points Drop Index:** Before-injury points per match minus during-absence points per match. Positive values indicate lower team points per match during absence.
- **Player Rating Change:** Average post-recovery player rating minus average pre-injury player rating. It is calculated only where both phases have valid ratings.
- **Win/draw/loss rates:** Count of each result divided by valid recorded results in that phase.

## Important limitations
- The dataset is observational. Comparisons do not prove that injuries caused changes in team performance.
- Up to three matches are supplied for each phase. These observations are not necessarily a random or complete sample of all matches.
- Some players and clubs recur across records. The observations may therefore not be independent.
- Injury counts are not adjusted for squad size, minutes played or player exposure.
- The dataset does not include a reliable clinical injury-severity field.
- The t-test is exploratory and should not be treated as definitive because repeated player/team records can violate independence assumptions.
- Text annotations such as `6(S)` are parsed to the numeric component for rating summaries; original source columns are retained.

## Assessment alignment
The application addresses the assignment's requirements for data preprocessing, feature engineering, exploratory data analysis, five or more interactive visualizations, user-focused dashboard design, GitHub documentation and Streamlit deployment.
