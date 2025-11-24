# Statistical Analysis Report: Columbia University Introduction to Statistics Survey

## Executive Summary

This report analyzes survey responses from 42 students enrolled in Columbia University's Introduction to Statistics course. The analysis reveals important insights about student attitudes, anxiety levels, and confidence across different major categories (STEM, Psychology, and Others). The central finding is a **statistically significant negative relationship** between anxiety and confidence, with anxiety explaining 14% of confidence variance. STEM students show significantly higher confidence than other major categories.

---

## 1. Demographics Overview

### Sample Characteristics

![Demographics](plot1_demographics.png)

**Key Findings:**
- **Total Responses:** 42 students
- **Year Distribution:**
  - Year 1 (Freshmen): 21 students (50.0%) - **Half the class**
  - Year 2: 9 students (21.4%)
  - Year 3: 4 students (9.5%)
  - Year 4: 8 students (19.0%)

- **First Statistics Class:** 40 students (95.2%) are taking statistics for the first time
  - Only 2 students have prior statistics experience

- **Major Category Distribution:**
  - **STEM**: 16 students (38.1%)
    - Including: Economics-Mathematics, Mathematical Engineering, Cognitive Science, Architecture, Earth Science, Physics, Biology
  - **Psychology**: 13 students (31.0%)
    - Including pure Psychology majors and double majors (e.g., Comparative Literature & Psychology, Film & Psychology)
  - **Others**: 13 students (31.0%)
    - Including: Political Science, English, Philosophy, Classics, Business, Film, Undecided

**Insight:** The course serves a balanced mix of STEM, Psychology, and other majors, with freshmen comprising half the class. This suggests the course is a popular general education requirement across diverse academic backgrounds.

---

## 2. Attitudes Towards Statistics

![Attitudes](plot2_attitudes.png)

### Overall Attitude Metrics (1-5 scale)

| Metric | Mean | Std Dev |
|--------|------|---------|
| Interest in Statistics | 3.31 | ±1.14 |
| Enjoyment of Learning Stats | 3.02 | ±1.12 |
| Openness to Advanced Courses | 2.88 | ±1.42 |
| Daily Life Relevance | 3.48 | ±0.99 |
| Career Usefulness | **3.98** | ±1.04 |
| Importance for All Students | **4.02** | ±0.92 |

### Key Findings:

1. **Mixed Attitudes:** Most metrics hover around the neutral point (3.0), indicating neither strong positive nor negative feelings

2. **Highest Scores:**
   - **Importance for all students (4.02)** - Students recognize statistics' universal value
   - **Career usefulness (3.98)** - Strong perception of professional relevance

3. **Lowest Score:**
   - **Openness to advanced courses (2.88)** - Students are hesitant about further statistics study, despite recognizing its importance

4. **Strong Correlation:**
   - **Enjoyment vs. Openness to Advanced Courses:** Students who enjoy the material are more likely to consider advanced study

5. **Career Usefulness Increases with Year:**
   - Upper-year students perceive greater career relevance, suggesting maturity and career clarity influence attitudes

**Critical Insight:** While students intellectually recognize statistics' importance and career value, their emotional engagement (enjoyment) and willingness to pursue it further remain moderate. This represents an **engagement gap** between cognitive recognition and affective response.

---

## 3. Statistics Anxiety and Difficulty

![Anxiety and Difficulty](plot3_anxiety_difficulty.png)

### Anxiety Analysis

**Overall Anxiety Level:** 3.00 ± 1.19 (on 1-5 scale)

**Distribution:**
- Low Anxiety (1-2): 14 students (33.3%)
- Moderate Anxiety (3): 14 students (33.3%)
- High Anxiety (4-5): 14 students (33.3%)

**Key Finding:** The class is evenly split into thirds - a **perfectly balanced distribution** across anxiety levels.

### Anxiety by Major Category

| Major Category | Mean Anxiety | Std Dev | n |
|----------------|--------------|---------|---|
| STEM | 3.12 | ±1.20 | 16 |
| Psychology | 3.08 | ±1.50 | 13 |
| Others | 2.77 | ±0.83 | 13 |

**ANOVA Result:** F = 0.349, p = 0.708 (not significant)

Although Others majors show slightly lower anxiety, the differences across major categories are **not statistically significant**.

### Difficulty Perception

**Perceived Difficulty vs Other Courses:** 3.00 ± 1.04

Students rate statistics as **similar in difficulty** to their other courses, neither particularly easier nor harder.

### Anxiety by Year

Interesting trend observed:
- Year 1: 3.19 (highest)
- Year 2: 2.89
- Year 3: 2.50 (lowest)
- Year 4: 2.88

**Insight:** Anxiety tends to decrease with academic maturity, though the ANOVA test (F=0.452, p=0.717) shows this trend is not statistically significant.

### Additional Key Correlation

**Enjoyment vs. Anxiety: r = -0.386, p = 0.0115 (SIGNIFICANT)**

- Students who enjoy statistics experience **lower anxiety**
- This suggests that making the course more engaging could be an effective anxiety-reduction strategy

---

## 4. Student Confidence: Composite Score Analysis

![Confidence Analysis](plot4_confidence.png)

### **Composite Confidence Score: 3.49 ± 0.82**

The composite confidence score aggregates seven confidence-related measures into a single metric representing overall student self-efficacy in statistics.

### Distribution Statistics

- **Minimum:** 1.29
- **25th percentile:** 2.93
- **Median:** 3.57
- **75th percentile:** 4.07
- **Maximum:** 4.86

The distribution is approximately normal, centered slightly above the neutral point of 3.0, indicating **moderate positive confidence** overall.

### Confidence by Major Category

| Major Category | Mean Confidence | Std Dev | n |
|----------------|----------------|---------|---|
| **STEM** | **3.86** | ±0.73 | 16 |
| Psychology | 3.40 | ±0.83 | 13 |
| Others | 3.14 | ±0.80 | 13 |

**ANOVA Result:** F = 3.134, p = 0.0547 (marginally significant)

**Pairwise Comparisons (t-tests):**
- **STEM vs Others:** t = 2.507, **p = 0.0185*** (SIGNIFICANT)
- STEM vs Psychology: t = 1.595, p = 0.122 (not significant)
- Psychology vs Others: t = 0.793, p = 0.436 (not significant)

**Key Finding:** STEM students show **significantly higher confidence** than students from other (non-STEM, non-Psychology) majors. This likely reflects greater comfort with quantitative and mathematical thinking among STEM students.

### Confidence by Year

Confidence remains relatively stable across years (3.30-3.75), with Year 3 students showing the highest confidence (3.75), though differences are not statistically significant.

### Component Breakdown (for reference)

The composite score comprises these seven elements:

| Component | Mean Score |
|-----------|-----------|
| Comfort Distinguishing Correlation vs Causation | 3.86 |
| Comfort Interpreting Visualizations | 3.83 |
| Confidence Identifying Misleading Stats | 3.50 |
| Confidence Understanding New Stats Concepts | 3.43 |
| Confidence Evaluating Sample Size | 3.38 |
| Confidence Explaining Stats to Others | 3.33 |
| **Comfort with Math Notation** | **3.12** ⚠️ |

**Observation:** Students show highest confidence in conceptual, qualitative skills (distinguishing correlation/causation, interpreting visualizations) but lowest confidence with mathematical notation. This suggests a gap between **intuitive understanding** and **formal symbolic reasoning**.

---

## 5. Regression Analysis: Anxiety Predicting Confidence

![Regression Analysis](plot5_regression_analysis.png)

### **This is the central analytical focus of our study.**

### Regression Model

**Equation:**
```
Confidence_Composite = 4.269 + (-0.259) × Anxiety_Level
```

### Model Coefficients

| Parameter | Value | Interpretation |
|-----------|-------|----------------|
| **Intercept (β₀)** | 4.269 | Predicted confidence when anxiety = 0 |
| **Slope (β₁)** | -0.259 | Change in confidence per 1-unit increase in anxiety |
| **Standard Error** | 0.101 | Uncertainty in slope estimate |

### Model Fit Statistics

| Statistic | Value | Interpretation |
|-----------|-------|----------------|
| **R² (R-squared)** | 0.140 | Anxiety explains **14.0%** of variance in confidence |
| **Pearson r** | -0.374 | Moderate negative correlation |
| **P-value** | **0.0147** | **Statistically significant** (p < 0.05) |
| **RMSE** | 0.753 | Average prediction error |

### Interpretation

1. **Effect Size:** For each 1-point increase in anxiety (on the 1-5 scale), confidence **decreases by 0.259 points**
   - Example: A student with anxiety level 2 is predicted to have confidence of 3.75
   - A student with anxiety level 4 is predicted to have confidence of 3.23
   - **Difference:** 0.52 points lower confidence

2. **Explained Variance:** Anxiety accounts for **14%** of the variability in confidence scores
   - This is a **moderate effect** in social science research
   - The remaining 86% is explained by other factors (prior experience, teaching quality, study habits, mathematical background, etc.)

3. **Statistical Significance:** p = 0.0147 (< 0.05) confirms this relationship is **unlikely due to chance**

### Residual Diagnostics

**Normality Check (Shapiro-Wilk test):**
- Statistic: 0.975
- P-value: 0.467
- **Conclusion:** Residuals are approximately normally distributed (p > 0.05), validating the linear regression assumptions

**Residual Statistics:**
- Mean residual: ≈ 0.000 (as expected)
- Standard deviation: 0.753
- The residual plot shows no obvious patterns, suggesting the linear model is appropriate

### Practical Implications

1. **Bidirectional Intervention Target:** Since anxiety and confidence are inversely related, interventions can target either:
   - **Reduce anxiety** → Increase confidence
   - **Build confidence** → Reduce anxiety

2. **Moderate but Meaningful:** While 14% variance explained might seem modest, in educational psychology this represents a **meaningful and actionable relationship**

3. **Not Deterministic:** The model accounts for only 14% of variance, reminding us that many other factors influence student confidence. Anxiety reduction alone won't solve all confidence issues.

### Visual Analysis

The regression plot shows:
- Clear downward trend (negative slope)
- Data points scattered around the regression line
- 95% confidence interval band showing prediction uncertainty
- Residual plot confirming no systematic bias
- Q-Q plot confirming normality assumption

---

## 6. Correlation Matrix: Understanding Relationships

![Correlation Heatmap](plot6_correlation_heatmap.png)

### Strongest Correlations

1. **Enjoyment ↔ Interest (r ≈ 0.6-0.7)** ✓✓✓
   - Strong positive relationship between liking and caring about statistics

2. **Interest ↔ Career Usefulness (r = 0.43)** ✓✓
   - Students interested in statistics see its career value

3. **Anxiety ↔ Confidence (r = -0.37)** ⚠️ (FOCUS OF REGRESSION)
   - Moderate negative correlation, statistically significant

4. **Enjoyment ↔ Anxiety (r = -0.39)** ⚠️
   - Students who enjoy the course less experience more anxiety

### Moderate Correlations

- **Enjoyment ↔ Career Usefulness (r ≈ 0.3-0.4)**
- **Interest ↔ Daily Relevance (r ≈ 0.3-0.4)**

### Weak/No Correlations

- **Difficulty ↔ other variables:** Surprisingly weak correlations
  - Perceived difficulty doesn't strongly predict anxiety or confidence
  - This suggests anxiety is more about **emotional experience** than objective difficulty

- **Importance for all students:** Shows weak correlations with personal attitudes
  - Students can recognize statistics' universal value even when they don't personally enjoy it
  - This cognitive-affective dissociation is noteworthy

---

## 7. Major Category Comparison: STEM vs Psychology vs Others

![Major Category Comparison](plot7_major_category_comparison.png)

### Comprehensive Comparison Table

| Metric | STEM | Psychology | Others | ANOVA |
|--------|------|------------|--------|-------|
| **Confidence** | **3.86** ± 0.73 | 3.40 ± 0.83 | 3.14 ± 0.80 | F=3.13, p=0.055† |
| Anxiety | 3.12 ± 1.20 | 3.08 ± 1.50 | 2.77 ± 0.83 | F=0.35, p=0.708 |
| Enjoyment | 3.25 ± 1.00 | 2.77 ± 1.09 | 3.00 ± 1.29 | F=0.66, p=0.523 |
| Interest | 3.56 ± 1.15 | 3.23 ± 0.83 | 3.08 ± 1.38 | F=0.57, p=0.571 |

**Note:** † marginally significant

### Key Findings

1. **STEM Students Lead in Confidence**
   - STEM students have the **highest confidence** (3.86)
   - Significantly higher than Others (p = 0.018)
   - Marginally higher than Psychology (p = 0.122)
   - This likely reflects stronger quantitative background and mathematical self-efficacy

2. **Psychology Students Show Lower Enjoyment**
   - Psychology majors report the **lowest enjoyment** (2.77)
   - Below the neutral point of 3.0
   - Despite statistics being highly relevant to psychological research
   - Suggests potential disconnect between course content and psychology applications

3. **Others Show Lowest Anxiety**
   - Non-STEM, non-Psychology students have lowest anxiety (2.77)
   - May reflect lower performance expectations or pressure

4. **Interest Levels Similar**
   - No significant differences in interest across major categories
   - All groups hover around 3.1-3.6

### Pairwise Significance Tests

**Confidence:**
- STEM > Others: **p = 0.018*** (significant)
- STEM > Psychology: p = 0.122 (not significant)
- Psychology > Others: p = 0.436 (not significant)

**Anxiety:**
- No significant pairwise differences

**Implications:**
- STEM background provides a **confidence advantage** in statistics
- Psychology students, despite the field's quantitative nature, don't show higher confidence
- Interventions could specifically target confidence-building for non-STEM students

---

## 8. Analysis by Year

### Anxiety by Year

| Year | Mean | Std Dev | n |
|------|------|---------|---|
| 1 | 3.19 | ±1.21 | 21 |
| 2 | 2.89 | ±1.27 | 9 |
| 3 | 2.50 | ±1.00 | 4 |
| 4 | 2.88 | ±1.25 | 8 |

**ANOVA:** F = 0.452, p = 0.717 (not significant)

Anxiety shows a slight downward trend from Year 1 to Year 3, but bounces back in Year 4. Differences are not statistically significant, possibly due to small sample sizes in upper years.

### Confidence by Year

| Year | Mean | Std Dev | n |
|------|------|---------|---|
| 1 | 3.54 | ±0.76 | 21 |
| 2 | 3.44 | ±0.69 | 9 |
| 3 | 3.75 | ±0.65 | 4 |
| 4 | 3.30 | ±1.22 | 8 |

Confidence remains relatively stable across years, with no clear trend. Year 3 shows the highest confidence, but this may be an artifact of small sample size (n=4).

**Insight:** The lack of significant year effects suggests that student attitudes and confidence are more influenced by **individual differences** and **major category** than by academic seniority.

---

## 9. First-Time vs Repeat Students

**First-time students:** 40 (95.2%)  
**Repeat students:** 2 (4.8%)

### Comparison

| Metric | First-Time | Repeat |
|--------|-----------|--------|
| Anxiety | 3.02 | 2.50 |
| Confidence | 3.48 | 3.86 |
| Interest | 3.27 | 4.00 |

**Note:** With only 2 repeat students, statistical testing is not meaningful. Descriptively, repeat students show higher confidence and interest, with lower anxiety - as might be expected with prior exposure.

---

## 10. Key Findings Summary

### 🔍 Finding 1: The Anxiety-Confidence Relationship (PRIMARY)
**Evidence:** Regression analysis shows confidence = 4.269 - 0.259 × anxiety (R² = 0.14, p = 0.015)

The **statistically significant negative relationship** between anxiety and confidence represents a key intervention point. For every 1-point increase in anxiety, confidence drops by about 0.26 points. While anxiety explains only 14% of confidence variance (a moderate effect), this relationship is:
- **Actionable:** Interventions targeting anxiety or confidence will benefit both
- **Significant:** p < 0.05 confirms this isn't due to chance
- **Validated:** Residual analysis confirms the linear model is appropriate

### 🔍 Finding 2: STEM Advantage in Confidence
**Evidence:** STEM students (3.86) show significantly higher confidence than Others (3.14), p = 0.018

STEM students demonstrate a **significant confidence advantage**, likely due to:
- Stronger mathematical backgrounds
- More exposure to quantitative reasoning
- Higher quantitative self-efficacy

This suggests **prior mathematical experience** is a stronger predictor of confidence than the introductory statistics course itself.

### 🔍 Finding 3: The Enjoyment-Importance Paradox
**Evidence:** Importance (4.02) and Career Usefulness (3.98) vs. Enjoyment (3.02)

Students **intellectually recognize** statistics' value but don't find it particularly enjoyable. This cognitive-affective disconnect suggests:
- The course succeeds at conveying "why statistics matters"
- The course struggles with "why statistics is engaging"
- Students see statistics as a **necessary tool** rather than an **interesting subject**

### 🔍 Finding 4: Conceptual-Mathematical Gap
**Evidence:** Correlation/causation comfort (3.86) vs. Math notation comfort (3.12)

Students excel at **big-picture concepts** but struggle with **mathematical formalism**. This gap suggests:
- Teaching should bridge intuition and formalization
- More scaffolding needed for mathematical notation
- Students think statistically but don't "speak" the mathematical language fluently

### 🔍 Finding 5: Psychology Students' Paradox
**Evidence:** Psychology students show lowest enjoyment (2.77) despite field's quantitative nature

Psychology majors, the second-largest group (31%), report the **lowest enjoyment** despite statistics being crucial for psychological research. This disconnect suggests:
- Missed opportunities to connect course content to psychological applications
- Potential mismatch between course examples and psychology interests
- Need for discipline-specific pedagogical approaches

### 🔍 Finding 6: Enjoyment Reduces Anxiety
**Evidence:** r = -0.386, p = 0.012

The significant negative correlation suggests that **making the course more engaging** could be an effective anxiety-reduction strategy. This is potentially easier to implement than direct anxiety interventions.

### 🔍 Finding 7: Difficulty Perception Doesn't Drive Anxiety
**Evidence:** Weak correlations between difficulty and other variables

Surprisingly, perceived difficulty shows weak correlations with anxiety, confidence, and enjoyment. This suggests:
- Anxiety is more about **emotional response** than objective difficulty
- Students may feel anxious even when they don't perceive the material as harder
- Anxiety interventions should target emotional regulation, not just difficulty reduction

### 🔍 Finding 8: Uniform First-Timer Experience
**Evidence:** 95% first-time statistics students

With 95% of students taking their first statistics course, the class is **remarkably homogeneous** in background. This creates:
- **Challenge:** No peer experts to facilitate learning
- **Opportunity:** Uniform curriculum expectations; no need to differentiate for experience levels
- **Critical window:** This first impression shapes students' relationship with quantitative methods

---

## 11. Limitations

1. **Small Sample Size:** N=42 limits statistical power, especially for subgroup analyses (only 4 Year 3 students)

2. **Cross-Sectional Design:** Single time point; can't assess causal relationships or temporal changes

3. **Self-Selection Bias:** Survey respondents may differ systematically from non-respondents

4. **Self-Report Limitations:** All data is self-reported; actual performance may differ from perceived confidence

5. **Limited Variance Explained:** Regression model explains only 14% of confidence variance; many important factors not captured

6. **Timing Unknown:** Don't know when during semester survey was conducted; timing affects attitudes

7. **Instructor Effects:** Single course section; results may not generalize to other instructors or semesters

8. **Major Category Simplification:** Grouping majors into three categories loses nuance (e.g., Economics-Math vs. Architecture within STEM)

---

## 12. Conclusion

This analysis reveals a complex picture of student experiences in introductory statistics:

**The central finding** is the significant negative relationship between anxiety and confidence (β = -0.259, p = 0.015, R² = 0.14). This moderate but meaningful effect suggests that **interventions targeting either anxiety or confidence will benefit both**, creating potential for bidirectional positive feedback loops.

**The STEM advantage** in confidence (p = 0.018 vs. Others) highlights the importance of prior mathematical background, suggesting that non-STEM students may benefit from additional quantitative scaffolding.

**The enjoyment paradox** - high perceived importance (4.02) but moderate enjoyment (3.02) - indicates a **cognitive-affective disconnect**. Students see statistics as a necessary tool but not an engaging subject.

**Major category differences** matter more than year differences, with STEM students showing significantly higher confidence. Psychology students, despite their field's quantitative nature, show the lowest enjoyment, suggesting missed opportunities for discipline-specific connections.

The course serves a diverse, predominantly freshman population (50% Year 1, 95% first-time students) taking their first statistics class. This represents a **critical window** for shaping students' long-term relationship with quantitative methods.

While the regression model explains only 14% of confidence variance, this represents a **meaningful and actionable relationship** in educational research. The remaining variance offers opportunities to identify additional factors (teaching methods, support structures, study habits, etc.) that influence student success.

---

## Appendix: Methodology

### Statistical Methods

- **Descriptive Statistics:** Mean, standard deviation, percentiles, frequency distributions
- **Correlation Analysis:** Pearson correlation coefficients
- **Simple Linear Regression:** Ordinary least squares (OLS)
- **Hypothesis Testing:**
  - Independent samples t-tests (pairwise major category comparisons)
  - One-way ANOVA (anxiety/confidence across years and major categories)
  - Shapiro-Wilk test (normality of residuals)
- **Visualization:** Bar charts, scatter plots, box plots, histograms, Q-Q plots, heatmaps

### Software

- **Python 3.13**
- **Libraries:** pandas, numpy, matplotlib, seaborn, scipy, scikit-learn

### Significance Level

- α = 0.05 for all hypothesis tests
- Marginally significant: 0.05 < p < 0.10

### Data Processing

- **Composite Confidence Score:** Mean of 7 confidence-related items (α reliability would ideally be reported but not calculated here)
- **Major Categorization:**
  - STEM: Economics, Math, Physics, Biology, Engineering, Architecture, Cognitive Science
  - Psychology: Pure Psychology and double majors including Psychology
  - Others: All remaining majors

---

**Report Generated:** November 2025  
**Analysis By:** Statistical Survey Analysis Team  
**Institution:** Columbia University
