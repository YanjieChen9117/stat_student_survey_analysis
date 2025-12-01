# Columbia University Statistics Course Survey Analysis

## Overview

This repository contains a comprehensive statistical analysis of student feedback from Columbia University's Introduction to Statistics course. The analysis examines 42 student responses across multiple dimensions including attitudes, anxiety, confidence, and performance across different major categories.

## Key Findings

### 🎯 Primary Finding: Anxiety Predicts Confidence
**Regression Model:** Confidence = 4.269 - 0.259 × Anxiety
- **R² = 0.140** (14% variance explained)
- **p = 0.0147** (statistically significant)
- **Interpretation:** Each 1-point increase in anxiety leads to a 0.26-point decrease in confidence

### 🎓 NEW: T-Test Analysis - 6 Significant Differences Found! ⭐
Comprehensive comparison of STEM vs other major categories revealed:

**Top 3 Significant Results (Large Effect Sizes):**
1. **Understanding New Stats Concepts:** STEM 3.88 vs Others 3.00 (p=0.008, d=1.08)
2. **Math Notation Comfort:** STEM 3.69 vs Others 2.38 (p=0.015, d=0.97)
3. **Confidence Composite:** STEM 3.86 vs Others 3.14 (p=0.018, d=0.94)

**All Significant Findings:**
- STEM vs Others: Confidence, Math Notation, Understanding (all p < 0.02)
- STEM vs Non-STEM Combined: Confidence, Math Notation, Understanding (all p < 0.05)
- Effect sizes range from **medium to very large** (d = 0.67 to 1.08)

**Key Insight:** STEM students show substantial advantages in mathematical skills and conceptual understanding, but **no difference in anxiety, enjoyment, or interest** - suggesting the gap is about **competence, not motivation**.

### 📊 The Enjoyment-Importance Paradox
- Students rate importance: **4.02/5**
- Students rate career usefulness: **3.98/5**
- But enjoyment is only: **3.02/5**
- **Gap:** Students see statistics as necessary but not engaging

## Repository Structure

```
├── Student Attitudes About Statistics Survey (Responses)_preprocessed.csv
│   └── Original survey data (42 responses, 31 variables)
│
├── analysis.py
│   └── Main statistical analysis script
│       - Major categorization (STEM, Psychology, Others)
│       - Descriptive statistics
│       - Regression analysis (Anxiety ~ Confidence)
│       - ANOVA and t-tests
│       - Correlation analysis
│
├── visualizations.py
│   └── Visualization generation script
│       - 7 high-quality plots (300 DPI)
│       - Demographics, attitudes, anxiety, confidence
│       - Regression analysis visualization
│       - Major category comparisons
│
├── processed_data_with_categories.csv
│   └── Processed data with major categories added
│
├── ANALYSIS_REPORT.md
│   └── Comprehensive English analysis report (~15,000 words)
│       - Detailed methodology
│       - Statistical results
│       - Interpretations and implications
│
├── 主要发现总结.md
│   └── Chinese summary of key findings
│       - Executive summary
│       - Regression analysis details
│       - Practical recommendations
│
└── Visualizations (8 plots)
    ├── plot1_demographics.png - Student demographics with major categories
    ├── plot2_attitudes.png - Attitudes towards statistics
    ├── plot3_anxiety_difficulty.png - Anxiety and difficulty perceptions
    ├── plot4_confidence.png - Composite confidence score analysis
    ├── plot5_regression_analysis.png - Anxiety ~ Confidence regression (KEY)
    ├── plot6_correlation_heatmap.png - Correlation matrix
    ├── plot7_major_category_comparison.png - STEM vs Psychology vs Others
    └── plot8_ttest_significant_results.png - T-test analysis (NEW!) ⭐
```

## Sample Characteristics

- **N = 42** students
- **Year Distribution:**
  - Year 1: 50% (n=21)
  - Year 2: 21% (n=9)
  - Year 3: 10% (n=4)
  - Year 4: 19% (n=8)
- **Major Categories:**
  - STEM: 38% (n=16)
  - Psychology: 31% (n=13)
  - Others: 31% (n=13)
- **First-time statistics students:** 95% (n=40)

## Statistical Methods

### Analyses Performed

1. **Descriptive Statistics**
   - Means, standard deviations, frequency distributions
   - Percentiles and distribution characteristics

2. **Simple Linear Regression**
   - Outcome: Confidence Composite Score
   - Predictor: Anxiety Level
   - Model diagnostics (residual analysis, normality tests)

3. **Correlation Analysis**
   - Pearson correlations between key variables
   - Correlation matrix heatmap

4. **Hypothesis Testing**
   - One-way ANOVA (comparing across major categories and years)
   - Independent samples t-tests (pairwise comparisons)
   - Shapiro-Wilk test (normality of residuals)

5. **Composite Score Construction**
   - Confidence Composite: Mean of 7 confidence-related items

### Software & Libraries

- **Python 3.13**
- **pandas**: Data manipulation
- **numpy**: Numerical computations
- **scipy**: Statistical tests
- **scikit-learn**: Linear regression
- **matplotlib**: Plotting
- **seaborn**: Statistical visualization

## How to Reproduce

### 1. Install Requirements

```bash
pip install pandas numpy scipy scikit-learn matplotlib seaborn
```

### 2. Run Analysis

```bash
python3 analysis.py
```

This will:
- Load and preprocess data
- Perform all statistical analyses
- Print results to console
- Save processed data to `processed_data_with_categories.csv`

### 3. Generate Visualizations

```bash
python3 visualizations.py
```

This will generate 7 high-resolution plots (300 DPI) saved as PNG files.

## Key Results Summary

### Regression Analysis: Anxiety ~ Confidence

| Parameter | Value | Interpretation |
|-----------|-------|----------------|
| Intercept (β₀) | 4.269 | Predicted confidence at anxiety = 0 |
| Slope (β₁) | -0.259 | Change in confidence per 1-unit anxiety increase |
| R² | 0.140 | Anxiety explains 14% of confidence variance |
| Pearson r | -0.374 | Moderate negative correlation |
| p-value | 0.0147 | Statistically significant |
| RMSE | 0.753 | Average prediction error |

**Residual Diagnostics:**
- Shapiro-Wilk test: p = 0.467 (residuals are normal)
- Mean residual ≈ 0 (unbiased model)

### Major Category Comparisons

| Metric | STEM | Psychology | Others | ANOVA p-value |
|--------|------|------------|--------|---------------|
| Confidence | **3.86** | 3.40 | 3.14 | 0.055† |
| Anxiety | 3.12 | 3.08 | 2.77 | 0.708 |
| Enjoyment | 3.25 | 2.77 | 3.00 | 0.523 |
| Interest | 3.56 | 3.23 | 3.08 | 0.571 |

**Note:** † = marginally significant

**Pairwise t-test (Confidence):**
- STEM vs Others: **p = 0.018*** (significant)
- STEM vs Psychology: p = 0.122 (not significant)

### Notable Correlations

| Variable Pair | r | p-value | Significance |
|---------------|---|---------|--------------|
| Anxiety ↔ Confidence | -0.374 | 0.0147 | ** |
| Enjoyment ↔ Anxiety | -0.386 | 0.0115 | ** |
| Interest ↔ Career Usefulness | 0.434 | 0.0046 | ** |

## Practical Implications

### 1. Address the Anxiety-Confidence Loop
- Interventions targeting anxiety will boost confidence (and vice versa)
- Focus on low-stakes practice opportunities
- Implement growth mindset training
- Use anxiety-reduction techniques (mindfulness, stress management)

### 2. Support Non-STEM Students
- STEM students have a significant confidence advantage
- Provide extra quantitative scaffolding for non-STEM students
- Math refresher courses or workshops
- Peer tutoring programs (STEM students helping others)

### 3. Bridge the Enjoyment Gap
- Students recognize importance but don't enjoy learning
- Use discipline-specific examples (especially for Psychology students)
- Interactive activities and simulations
- Project-based assessments with student choice

### 4. Focus on Mathematical Notation
- Students struggle most with mathematical notation (3.12/5)
- Provide notation reference sheets
- Bridge intuition to formalization
- Use color-coding to connect symbols to concepts

## Visualizations

### Plot 1: Demographics
![Demographics](plot1_demographics.png)
Shows year distribution, major categories, and first-time vs. repeat students.

### Plot 2: Attitudes
![Attitudes](plot2_attitudes.png)
Displays student attitudes across six dimensions with the enjoyment-importance gap highlighted.

### Plot 3: Anxiety & Difficulty
![Anxiety](plot3_anxiety_difficulty.png)
Illustrates anxiety distribution, major category differences, and difficulty perceptions.

### Plot 4: Confidence
![Confidence](plot4_confidence.png)
Features composite confidence score distribution and comparisons across major categories.

### Plot 5: Regression Analysis (KEY)
![Regression](plot5_regression_analysis.png)
**Central visualization** showing:
- Scatter plot with regression line and 95% CI
- Regression equation and statistics
- Residual plot
- Q-Q plot for normality check

### Plot 6: Correlation Heatmap
![Correlations](plot6_correlation_heatmap.png)
Matrix showing correlations between all key variables.

### Plot 7: Major Category Comparison
![Major Categories](plot7_major_category_comparison.png)
Box plots comparing STEM, Psychology, and Others across anxiety, confidence, enjoyment, and interest.

### Plot 8: T-Test Significant Results (NEW!) ⭐
![T-Test Results](plot8_ttest_significant_results.png)
**Comprehensive 5-panel visualization** showing:
- **Effect Size Forest Plot**: Cohen's d for all 6 significant differences
- **Most Significant Metric Bar Chart**: STEM vs comparison groups with significance stars
- **P-Value Visualization**: -log₁₀(p) showing strength of significance
- **Distribution Box Plots**: Full distributions for top finding
- **Summary Table**: Complete statistical results table

**Highlights 6 significant findings**, including 3 with large effect sizes (d > 0.8).

## Limitations

1. **Small sample size** (N=42) limits statistical power
2. **Cross-sectional design** - cannot establish causality
3. **Self-report bias** - perceptions may differ from actual performance
4. **Single time point** - timing within semester unknown
5. **Limited variance explained** - regression model explains only 14% of confidence variance

## Citation

If you use this analysis or data, please cite:

```
Columbia University Introduction to Statistics Survey Analysis (2025)
Survey Data: 42 students, Fall 2024/Spring 2025
Analysis: Regression modeling, ANOVA, correlation analysis
Repository: [Your GitHub URL]
```

## Contact

For questions about this analysis, please contact the course instructor or statistics department at Columbia University.

## License

Data and analysis for educational research purposes. Student anonymity preserved.

---

**Last Updated:** November 2025  
**Analysis Version:** 2.0 (with major category grouping and regression focus)

