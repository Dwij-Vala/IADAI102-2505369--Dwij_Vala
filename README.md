# ⚽ FootLens Analytics
### Player Injuries and Team Performance Dashboard

**An interactive football analytics dashboard exploring the relationship between player injuries, team performance, and post-recovery outcomes.**

---

## 👨‍🎓 Student Information

| Detail | Information |
|---|---|
| **Student Name** | Dwij Vala |
| **Student ID** | 2505369 |
| **School** | Udgam School for Children |
| **CRS** | Artificial Intelligence |
| **Course** | Mathematics for AI-II |
| **Programme** | IBCP Year 2 |
| **Assessment** | Summative Assessment |

---

## 🌐 Live Application

**Streamlit Dashboard:** 

The FootLens Analytics dashboard is deployed using Streamlit Community Cloud. Use the link above to access and interact with the live application.

---

## 📌 Project Overview

FootLens Analytics is a data-driven football analytics project developed as part of the Mathematics for AI-II Summative Assessment.

The project focuses on understanding how player injuries can influence team performance, match outcomes, and individual player ratings. Using historical football injury and performance data across multiple seasons, the dashboard provides an interactive platform to explore injury patterns and compare performance before, during, and after player absences.

The application is designed to help football analysts, coaches, and team management explore patterns that could support better decisions regarding player recovery, squad planning, and performance management.

Rather than simply displaying statistics, FootLens Analytics transforms the dataset into meaningful visual insights through data preprocessing, statistical analysis, feature engineering, and interactive visualizations.

---

## 🎯 Project Objectives

The main objectives of this project are to:

- Analyse the relationship between player injuries and team performance.
- Identify injury categories associated with larger changes in team performance.
- Compare match outcomes before, during, and after player absences.
- Examine individual player ratings before injury and after recovery.
- Identify patterns in injury frequency across teams, seasons, and months.
- Explore the relationship between player age and performance changes.
- Present findings through an interactive and user-friendly dashboard.

---

## 🔍 Research Questions

The analysis is guided by the following research questions:

1. Which injury types are associated with the largest decline in team performance?
2. How does a team's win, draw, and loss record change during a player's absence?
3. How do individual player ratings compare before an injury and after recovery?
4. Are there particular months, seasons, or clubs that experience higher injury frequencies?
5. Which teams appear to experience the greatest performance impact during player absences?
6. Is there a relationship between player age and performance changes following an injury?

These questions guide the data exploration, statistical analysis, and dashboard visualizations.

---

## 📊 Dashboard Features

FootLens Analytics includes six main sections.

### 1. Executive Overview
- Key performance indicators.
- Overview of injury records and affected players.
- Comparison of team points per match across different phases.
- Automatically generated descriptive insights.

### 2. Injury Impact Analysis
- Comparison of team performance across injury categories.
- Injury impact analysis table.
- Monthly injury heatmap.
- Player age versus performance change scatter plot.

### 3. Player Recovery Analysis
- Player rating comparison before injury and after recovery.
- Recovery duration distribution.
- Comeback leaderboard.
- Individual player performance summaries.

### 4. Team and Season Analysis
- Injury record comparisons across teams and seasons.
- Team performance changes during player absences.
- Seasonal injury trends.

### 5. Statistical Analysis
- Descriptive statistical summaries.
- Pearson correlation analysis.
- Correlation matrix visualization.
- Exploratory Welch's t-test comparing performance across phases.

### 6. Data Quality and Explorer
- Data quality audit.
- Missing value and duplicate checks.
- Filtered dataset exploration.
- CSV export functionality.

---

## 📈 Data Analysis and Methodology

The project uses Python-based data analysis techniques to transform the original dataset into an analytical structure suitable for visualization.

### Data Preprocessing
- Loaded and inspected the original football injury dataset using Pandas.
- Handled missing and invalid values.
- Converted date fields into appropriate datetime formats.
- Standardized relevant data fields.
- Created additional analytical features.

### Feature Engineering

Several additional variables were created to support the analysis, including:

- Recovery duration.
- Average player rating before injury.
- Average player rating after recovery.
- Player rating change.
- Team points per match across different phases.
- Team performance drop index.
- Match-level performance records.

### Exploratory Data Analysis

The analysis uses techniques such as:

- `groupby()` for grouping records by players, teams, and seasons.
- `agg()` for calculating statistical summaries.
- `pivot_table()` for comparing performance across categories.
- Descriptive statistics to understand distributions and trends.
- Correlation analysis to explore relationships between numerical variables.

### Statistical Interpretation

The project uses descriptive and exploratory statistical methods to identify patterns in the dataset.

The results should be interpreted carefully. Observed changes in team performance do not automatically establish that injuries caused those changes. Other factors, including opposition strength, squad depth, and match conditions, may also contribute.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical computations |
| Plotly | Interactive visualizations |
| Streamlit | Dashboard development |
| SciPy | Statistical analysis |
| GitHub | Version control and project hosting |
| Streamlit Community Cloud | Application deployment |

---

## 📁 Project Structure

```text
FootLens_Analytics/
│
├── app.py
├── requirements.txt
├── README.md
├── PROJECT_METHODOLOGY.md
├── BUILD_VALIDATION.md
├── .gitignore
│
├── data/
│   └── football_injuries.csv
│
└── utils/
    ├── __init__.py
    ├── data.py
    ├── analysis.py
    └── charts.py
```

### File Descriptions

- **app.py:** Main Streamlit application containing the dashboard layout, navigation, filters, and analytical sections.
- **requirements.txt:** Lists the Python packages required to run the application.
- **README.md:** Project documentation and setup instructions.
- **PROJECT_METHODOLOGY.md:** Explains the analytical methodology and data processing approach.
- **BUILD_VALIDATION.md:** Contains project validation and testing information.
- **data/football_injuries.csv:** Dataset used for the analysis.
- **utils/data.py:** Handles data loading, cleaning, and feature engineering.
- **utils/analysis.py:** Contains analytical functions and statistical calculations.
- **utils/charts.py:** Contains reusable functions for creating interactive visualizations.

---

## 💻 Installation and Local Setup

To run FootLens Analytics locally, follow these steps.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git
```

### 2. Navigate to the project directory

```bash
cd YOUR_REPOSITORY_NAME
```

### 3. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser at the local Streamlit address.

---

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud** and connected directly to the GitHub repository.

Deployment process:

1. Upload the complete project to GitHub.
2. Connect the GitHub repository to Streamlit Community Cloud.
3. Select `app.py` as the main application file.
4. Install the dependencies listed in `requirements.txt`.
5. Deploy the application.
6. Add the generated public application URL to this README.

**Live Application:** [ADD YOUR STREAMLIT LINK HERE]

---

## 📌 Important Analytical Considerations

- The dataset contains historical injury and performance records.
- Missing match outcomes are excluded from relevant calculations rather than automatically classified as losses.
- Recovery duration summaries use valid date intervals, with the recovery KPI restricted to intervals of 0–365 days.
- Player rating changes are calculated by comparing average ratings before injury and after recovery.
- Correlation indicates association, not causation.
- The statistical test is exploratory because repeated player and team records may not be independent.
- Injury counts are not adjusted for squad size or player minutes because those exposure measures are not available in the supplied dataset.

These considerations are important when interpreting the dashboard's findings.

---

## 🚀 Future Improvements

Potential extensions of FootLens Analytics include:

- Integrating live football match and player performance data.
- Incorporating injury severity and player workload indicators.
- Developing predictive models for injury risk.
- Including squad depth and player replacement analysis.
- Adding more advanced statistical models to investigate performance changes.
- Expanding the dataset to cover additional clubs and seasons.

---

## 👨‍💻 Developed By

**Dwij Vala**  
IBCP Year 2  
Artificial Intelligence  
Udgam School for Children

**Course:** Mathematics for AI-II  
**Project:** FootLens Analytics

---

*FootLens Analytics | Turning Football Data into Meaningful Insights ⚽*
