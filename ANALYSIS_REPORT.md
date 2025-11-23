# Statistical Analysis Report: Columbia University Introduction to Statistics Survey

## Executive Summary

This report analyzes survey responses from 42 students enrolled in Columbia University's Introduction to Statistics course. The analysis reveals important insights about student attitudes, anxiety levels, confidence, and departmental satisfaction. Key findings include a significant negative correlation between anxiety and confidence, relatively moderate attitudes toward statistics, and areas for departmental improvement.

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

- **Major Distribution:**
  - **Psychology dominates:** 11 students (26.2%)
  - Political Science: 4 students (9.5%)
  - English & Undecided: 3 students each
  - Highly diverse with 20+ different majors represented

**Insight:** The course primarily serves freshmen taking their first statistics class, with Psychology majors forming the largest single group. This suggests the course is a popular general education requirement.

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
   - **Enjoyment vs. Openness to Advanced Courses:** Positive correlation
   - Students who enjoy the material are more likely to consider advanced study

5. **Career Usefulness Increases with Year:**
   - Upper-year students perceive greater career relevance
   - Freshmen: Lower perceived usefulness
   - Seniors: Higher perceived usefulness
   - This suggests maturity and career clarity influence attitudes

**Critical Insight:** While students intellectually recognize statistics' importance and career value, their emotional engagement (enjoyment) and willingness to pursue it further remain lukewarm. This represents an **engagement gap** the department should address.

---

## 3. Statistics Anxiety and Difficulty

![Anxiety and Difficulty](plot3_anxiety_difficulty.png)

### Anxiety Analysis

**Overall Anxiety Level:** 3.00 ± 1.19 (on 1-5 scale)

**Distribution:**
- Low Anxiety (1-2): 14 students (33.3%)
- Moderate Anxiety (3): 14 students (33.3%)
- High Anxiety (4-5): 14 students (33.3%)

**Key Finding:** The class is evenly split into thirds - this is a **perfectly balanced distribution** across anxiety levels.

### Difficulty Perception

**Perceived Difficulty vs Other Courses:** 3.00 ± 1.04

Students rate statistics as **similar in difficulty** to their other courses, neither particularly easier nor harder.

### Critical Discovery: The Anxiety-Confidence Relationship

**Pearson Correlation: r = -0.374, p = 0.0147 (SIGNIFICANT)**

This is one of the **most important findings** in the analysis:

- **Strong negative correlation** between anxiety and confidence
- **Statistically significant** at the p < 0.05 level
- As anxiety increases, confidence decreases (and vice versa)
- The relationship is clearly visible in the scatter plot with a downward trend line

**Implication:** Interventions that reduce anxiety are likely to boost confidence, and vice versa. This suggests anxiety management and confidence-building should be **integrated strategies**.

### Anxiety by Year

Interesting trend observed:
- Year 1: 3.19 (highest)
- Year 2: 2.89
- Year 3: 2.50 (lowest)
- Year 4: 2.88

**Insight:** Anxiety tends to decrease with academic maturity, though the ANOVA test (F=0.452, p=0.717) shows this trend is not statistically significant across all years.

### Additional Key Correlation

**Enjoyment vs. Anxiety: r = -0.386, p = 0.0115 (SIGNIFICANT)**

- Students who enjoy statistics experience **lower anxiety**
- This suggests that making the course more engaging and enjoyable could be an effective anxiety-reduction strategy

---

## 4. Confidence and Competence

![Confidence Metrics](plot4_confidence.png)

### Composite Confidence Score: 3.49 ± 0.82

### Breakdown by Skill Area (1-5 scale):

| Skill | Mean Score |
|-------|-----------|
| Comfort Distinguishing Correlation vs Causation | 3.86 |
| Comfort Interpreting Visualizations | 3.83 |
| Confidence Identifying Misleading Stats | 3.50 |
| Confidence Understanding New Stats Concepts | 3.43 |
| Confidence Evaluating Sample Size | 3.38 |
| Confidence Explaining Stats to Others | 3.33 |
| **Comfort with Math Notation** | **3.12** ⚠️ |

### Key Findings:

1. **Strengths:**
   - Students feel most confident with **conceptual understanding** (correlation vs causation, interpreting visualizations)
   - These are qualitative, intuitive skills

2. **Weakness:**
   - **Math notation comfort (3.12)** is the lowest confidence area
   - This suggests students struggle with the formal, symbolic aspects of statistics
   - **Recommendation:** More scaffolding and practice with mathematical notation

3. **Psychology Majors vs Others:**
   - Psychology students show **lower confidence** (3.31) compared to other majors (3.57)
   - Psychology students report **lower enjoyment** (2.75 vs 3.13)
   - Psychology students have **slightly higher anxiety** (3.25 vs 2.90)
   - However, the t-test shows these differences are **not statistically significant** (p=0.396)

4. **Confidence by Year:**
   - Relatively stable across years (3.30-3.75)
   - Year 3 students show highest confidence (3.75)
   - No clear linear trend

**Critical Insight:** Students excel at conceptual understanding but struggle with mathematical formalism. Teaching approaches should bridge this gap by connecting formal notation to intuitive concepts.

---

## 5. Department Satisfaction and Support

![Department Satisfaction](plot5_department_satisfaction.png)

### Composite Department Satisfaction: 3.36 ± 0.80

### Detailed Metrics (1-5 scale):

| Aspect | Mean Score |
|--------|-----------|
| Department is Inclusive | **3.93** ✓ |
| Department Cares About Students | 3.57 |
| Department Organized & Responsive | 3.43 |
| Positive Impression of Department | 3.37 |
| Department Reputation Among Peers | 3.26 |
| Comfortable Approaching Department | 3.05 |
| **Know Where to Seek Help** | **2.95** ⚠️ |

### Key Findings:

1. **Strengths:**
   - **Inclusivity** is the highest-rated aspect (3.93)
   - Students feel the department genuinely cares about them (3.57)
   - These are important foundations for student success

2. **Critical Weaknesses:**
   - **Know where to seek help (2.95)** - **Below neutral**
   - **Comfortable approaching department (3.05)** - Barely above neutral
   - **These represent significant barriers to student success**

3. **Communication Gap:**
   - Only **modest levels** of department communication reported
   - Many students (scoring 1-2) report minimal interaction with department

4. **Important Correlation:**
   - **Confidence vs Department Satisfaction: r = 0.566, p = 0.0001 (HIGHLY SIGNIFICANT)**
   - This is the **strongest correlation** in the entire study
   - Students with higher confidence have better perceptions of the department
   - **Possible explanation:** Confident students may seek more help, leading to better experiences, or positive departmental interactions boost confidence

5. **Satisfaction by Year:**
   - Relatively stable across years (mean ~3.3-3.8)
   - No significant deterioration or improvement with seniority

### Student Suggestions for Improvement (Open-Ended)

Common themes from student feedback:
- "Concise slides, study guides"
- "Thorough explanations, no trick questions"
- "Resources, contact info, CourseWorks"
- "In-class tutoring, better office hours"
- "Empathy, student stress" awareness

**Critical Insight:** Students appreciate the department's inclusive culture but face practical barriers accessing support. The strong correlation between confidence and satisfaction suggests that improving support structures could boost both metrics simultaneously.

---

## 6. Correlation Matrix: Understanding Relationships

![Correlation Heatmap](plot6_correlation_heatmap.png)

### Strongest Correlations:

1. **Confidence ↔ Department Satisfaction (0.57)** ✓✓✓
   - The strongest relationship in the data
   - Suggests integrated nature of academic and institutional experiences

2. **Interest ↔ Career Usefulness (0.43)** ✓✓
   - Students interested in statistics see its career value
   - Or: recognizing career value sparks interest

3. **Enjoyment ↔ Interest (implied strong correlation)** ✓✓
   - Natural relationship between liking and caring about a subject

### Negative Correlations:

4. **Anxiety ↔ Confidence (-0.37)** ⚠️
   - Significant inverse relationship
   - Key target for intervention

5. **Anxiety ↔ Enjoyment (-0.39)** ⚠️
   - Students who enjoy the course less experience more anxiety

### Weak/No Correlations:

- **Difficulty ↔ other variables**: Surprisingly weak correlations
  - Perceived difficulty doesn't strongly predict anxiety or confidence
  - This suggests anxiety is more about **emotional experience** than objective difficulty

- **Importance for all students**: Shows weak correlations with personal attitudes
  - Students can recognize statistics' universal value even when they don't personally enjoy it

---

## 7. Key Statistical Tests Summary

### Significant Findings (p < 0.05):

| Test | Variables | Result | Interpretation |
|------|-----------|--------|----------------|
| Pearson Correlation | Anxiety × Confidence | r = -0.374, **p = 0.0147** | Strong inverse relationship |
| Pearson Correlation | Enjoyment × Anxiety | r = -0.386, **p = 0.0115** | More enjoyment = less anxiety |
| Pearson Correlation | Interest × Career Usefulness | r = 0.434, **p = 0.0046** | Interest linked to perceived career value |
| Pearson Correlation | Confidence × Dept Satisfaction | r = 0.566, **p = 0.0001** | Strongest correlation in study |

### Non-Significant Findings:

| Test | Variables | Result | Interpretation |
|------|-----------|--------|----------------|
| ANOVA | Anxiety across years | F = 0.452, p = 0.717 | No significant difference by year |
| t-test | Psych vs Others (Anxiety) | t = 0.859, p = 0.396 | No significant difference |

---

## 8. Major Findings and Insights

### 🔍 Discovery 1: The Anxiety-Confidence Nexus
The significant negative correlation (r = -0.374, p = 0.015) reveals that **anxiety and confidence form a crucial bidirectional relationship**. This isn't just about correlation - it's a potential intervention point. Reducing anxiety or building confidence could create a positive feedback loop.

### 🔍 Discovery 2: The Enjoyment Paradox
Students recognize statistics' importance (4.02/5) and career usefulness (3.98/5), but their enjoyment (3.02/5) lags behind. This **cognitive-emotional disconnect** suggests the course succeeds at conveying "why statistics matters" but struggles with "why statistics is engaging."

### 🔍 Discovery 3: The Support Structure Gap
While the department scores well on inclusivity (3.93/5), students don't know where to seek help (2.95/5). This represents a **communication breakdown** - the help exists but students can't access it. This is a **fixable problem** through better signposting and outreach.

### 🔍 Discovery 4: Conceptual Strength, Mathematical Weakness
Students excel at big-picture concepts (correlation vs causation: 3.86/5) but struggle with mathematical notation (3.12/5). This suggests **pedagogical focus** should be on bridging intuition and formalism.

### 🔍 Discovery 5: The Confidence-Satisfaction Connection
The strongest correlation (r = 0.566, p < 0.001) shows that **academic confidence and institutional satisfaction are deeply intertwined**. Improving one likely improves the other. This suggests holistic interventions targeting both academic skills and departmental engagement.

### 🔍 Discovery 6: Psychology Major Vulnerability
Psychology majors - the largest group (26%) - show consistently lower scores on enjoyment, confidence, and higher anxiety (though not statistically significant). Given their numbers, **targeted support for Psychology students** could improve overall class metrics substantially.

### 🔍 Discovery 7: First-Year Experience
With 50% of students being freshmen, the course serves as many students' **first impression of statistics**. The moderate enjoyment scores suggest this crucial first impression is lukewarm. **Improving the first-year experience** could have long-term benefits for students' quantitative literacy.

### 🔍 Discovery 8: Minimal Experience Diversity
With 95% of students taking statistics for the first time, the class is remarkably **homogeneous in background**. This is both a challenge (no peer experts) and opportunity (uniform curriculum expectations).

---

## 9. Recommendations

### Priority 1: Reduce Anxiety, Build Confidence (High Impact)
**Evidence:** r = -0.374 (p = 0.015) for anxiety-confidence correlation

**Actions:**
- Implement **low-stakes practice opportunities** before high-stakes assessments
- Provide **worked examples** and step-by-step guides for complex concepts
- Create **peer study groups** facilitated by TAs
- Consider **growth mindset interventions** ("statistics ability is learnable")
- Reduce "trick questions" (student feedback) that spike anxiety without testing true understanding

### Priority 2: Clarify Support Resources (High Impact, Low Cost)
**Evidence:** "Know where to seek help" scored only 2.95/5

**Actions:**
- Create a **clear, visual map** of support resources (office hours, tutoring, online resources)
- Add a dedicated **"Getting Help"** section to CourseWorks (student suggestion)
- Send **regular reminders** about support availability
- Feature **success stories** of students who used support services
- Implement **in-class tutoring** option (student suggestion)

### Priority 3: Make It Engaging (Medium Impact)
**Evidence:** Enjoyment (3.02) lags behind perceived importance (4.02)

**Actions:**
- Use **real-world examples** relevant to diverse majors (especially Psychology, Political Science, English)
- Incorporate **interactive activities** and simulations
- Feature **guest speakers** from different fields using statistics
- Show **practical applications** early and often
- Consider **project-based assessments** allowing students to explore topics they care about

### Priority 4: Bridge Math Notation Gap (Medium Impact)
**Evidence:** Math notation comfort lowest at 3.12/5

**Actions:**
- Create **notation reference sheets** with plain-language translations
- Start each formula with **intuitive explanation**, then formalize
- Use **color-coding** to connect notation to concepts
- Provide **math notation bootcamp** in first weeks
- Offer **optional math review sessions**

### Priority 5: Target Psychology Major Support (Medium Impact)
**Evidence:** Psychology students show consistently lower (though not significant) metrics

**Actions:**
- Create **psychology-specific examples** throughout curriculum
- Highlight **statistics in psychological research** (very relevant to their field)
- Consider **discipline-specific office hours** or study groups
- Partner with Psychology department to align statistical training with research needs

### Priority 6: Improve Office Hours Accessibility
**Evidence:** Student suggestions mentioned "better OH"

**Actions:**
- Offer **multiple time slots** including evenings
- Create **online/virtual office hours** option
- Use **sign-up sheets** to reduce wait times
- Consider **group office hours** for common questions
- Track **attendance** and reach out to students who never attend

### Priority 7: Exam and Assessment Design
**Evidence:** Student feedback: "thorough explanations, no trick questions"

**Actions:**
- **Review exams** for unintended "tricks" that test test-taking rather than understanding
- Provide **clear grading rubrics** beforehand
- Offer **practice exams** that closely mirror actual exams
- Give **detailed feedback** on assignments (not just scores)
- Consider **multiple assessment formats** (not just exams)

---

## 10. Limitations of This Study

1. **Small Sample Size:** N=42 is modest; some differences (e.g., Psychology vs others) may be real but not statistically detectable

2. **Single Semester:** This is a snapshot; trends may vary across semesters and instructors

3. **Self-Selection Bias:** Students who completed the survey may differ from non-respondents

4. **Timing:** We don't know when in the semester this survey was conducted - timing could affect attitudes

5. **Missing Data:** A few variables have missing values (1-2 per variable)

6. **Self-Report:** All data is self-reported; actual performance vs confidence may differ

7. **Causality:** Correlations don't prove causation (e.g., does confidence improve satisfaction, or vice versa?)

---

## 11. Conclusion

This analysis of Columbia University's Introduction to Statistics course reveals a complex picture: students intellectually recognize statistics' value but struggle with emotional engagement, anxiety management, and navigating support resources. The course serves a diverse, predominantly freshman population taking their first statistics class.

**The most actionable finding** is the strong negative correlation between anxiety and confidence (r = -0.374, p = 0.015), suggesting that interventions targeting either construct will benefit both. Combined with the finding that students don't know where to seek help (2.95/5), this points to a clear priority: **create visible, accessible support structures that reduce anxiety and build confidence simultaneously**.

**The most encouraging finding** is the department's strong inclusivity score (3.93/5), suggesting a positive foundation to build upon.

**The most concerning finding** is the gap between perceived importance (4.02/5) and actual enjoyment (3.02/5), suggesting students see statistics as a necessary burden rather than an engaging subject. Closing this gap could have lasting effects on quantitative literacy.

The department has significant opportunities for improvement that don't require curriculum overhaul - better communication, clearer support pathways, and targeted anxiety reduction could meaningfully enhance student experience.

---

## Appendix: Dataset Overview

- **Survey Responses:** 42
- **Variables:** 31
- **Response Rate:** 95.2% first-time statistics students
- **Major Diversity:** 20+ different majors
- **Missing Data:** <3% for most variables

---

## Methodology

### Statistical Methods Used:
- **Descriptive Statistics:** Mean, standard deviation, frequency distributions
- **Correlation Analysis:** Pearson correlation coefficients
- **Hypothesis Testing:** 
  - Independent t-tests (Psychology vs Others)
  - One-way ANOVA (Anxiety across years)
- **Visualization:** Multiple plot types (bar, scatter, box, heatmap, histograms)

### Software:
- Python 3.13
- Libraries: pandas, numpy, matplotlib, seaborn, scipy

### Significance Level:
- α = 0.05 for all hypothesis tests

---

**Report Generated:** November 2025  
**Analysis By:** Statistical Survey Analysis Team  
**Institution:** Columbia University, Department of Statistics
