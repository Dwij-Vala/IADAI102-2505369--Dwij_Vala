# FootLens Analytics: Methodology and Analysis Plan

## Unit of analysis
The main unit is one injury record. Match-level charts expand each injury record into its available match observations by phase. Repeated player names are retained because one player may sustain multiple injuries.

## Data preparation
1. Read the supplied CSV without overwriting the original source file.
2. Normalize whitespace and common text placeholders (`N.A.`, `N/A`, `NA`) into missing values.
3. Convert age and FIFA rating to numeric values.
4. Parse injury and return dates.
5. Calculate injury-to-return calendar days and flag negative intervals.
6. Convert match goal differences to numeric.
7. Convert player ratings to numeric while retaining original rating columns.
8. Map match results to points: win 3, draw 1, loss/lose 0.
9. Calculate phase-level matches, points, points per match, win/draw/loss counts and rates, mean goal difference and mean player rating.
10. Calculate the team points drop index and player rating change.

## Five core research questions
### 1. Which injury categories coincide with the largest team performance drop?
Group by injury type and compare mean before-injury points per match with mean during-absence points per match. Report record counts alongside the mean to show sample size.

### 2. How do match outcomes differ across injury phases?
Expand match observations into a long table and compare win, draw and loss rates across the three phases. Missing results are excluded, not treated as losses.

### 3. How do player ratings change after recovery?
Compare the mean of up to three recorded pre-injury player ratings with the mean of up to three post-recovery ratings. Rank only records with both phase averages.

### 4. Which teams and periods have the highest injury frequency?
Group injury records by team, season and injury month. These are raw counts, not exposure-adjusted rates.

### 5. Is age associated with recovery duration or team performance drop?
Use scatter plots and Pearson correlations as exploratory descriptive tools. Correlation does not establish causation.

## Statistical caution
The data contains repeated teams and potentially repeated players. The simple Welch two-sample t-test shown in the dashboard assumes independent samples, an assumption that may not hold. Its p-value is therefore exploratory only. A stronger inferential design would require match-level and player-level identifiers, broader match coverage and a model accounting for clustering.

## Quality checks to complete before submission
- Confirm date parsing and inspect invalid date intervals.
- Inspect rating strings that could not be parsed.
- Review missingness and duplicate records.
- Check sample size for every injury-type comparison.
- Confirm chart labels, filters and downloaded outputs.
- Verify that the app works locally and after Streamlit Cloud deployment.
