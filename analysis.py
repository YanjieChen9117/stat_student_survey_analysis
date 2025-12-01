import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from scipy.stats import pearsonr, linregress, ttest_ind, shapiro
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import warnings
warnings.filterwarnings('ignore')

# Set style for better-looking plots
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Read data
df = pd.read_csv('Student Attitudes About Statistics Survey (Responses)_preprocessed.csv')

# Remove the last empty row
df = df.dropna(how='all')

print("="*80)
print("COLUMBIA UNIVERSITY - INTRODUCTION TO STATISTICS")
print("STUDENT SURVEY ANALYSIS")
print("="*80)
print(f"\nTotal responses: {len(df)}")
print(f"Total variables: {len(df.columns)}")

# ============================================================================
# 1. DATA PREPROCESSING
# ============================================================================
print("\n" + "="*80)
print("1. DATA PREPROCESSING")
print("="*80)

# first_stats_class is already boolean type in pandas

# Identify numeric columns (Likert scale 1-5)
numeric_cols = df.columns[3:29]  # Most survey questions use 1-5 scale
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

print("\nMissing values by column:")
missing = df[numeric_cols].isnull().sum()
missing = missing[missing > 0]
if len(missing) > 0:
    print(missing)
else:
    print("No missing values in numeric columns")

# ============================================================================
# MAJOR GROUPING: STEM, Psychology, Others
# ============================================================================
print("\n" + "="*80)
print("1.1 MAJOR CATEGORIZATION")
print("="*80)

# Define STEM majors
stem_keywords = [
    'Economics', 'Math', 'Physics', 'Biology', 'Science', 
    'Engineering', 'Architecture', 'Cognitive Science'
]

# Categorize majors
def categorize_major(major):
    if pd.isna(major):
        return 'Others'
    major_lower = str(major).lower()
    
    # Check for Psychology (including double majors with Psych)
    if 'psych' in major_lower:
        return 'Psychology'
    
    # Check for STEM
    for keyword in stem_keywords:
        if keyword.lower() in major_lower:
            return 'STEM'
    
    return 'Others'

df['major_category'] = df['major'].apply(categorize_major)

print("\nMajor categories distribution:")
major_cat_counts = df['major_category'].value_counts()
print(major_cat_counts)
for cat in major_cat_counts.index:
    pct = major_cat_counts[cat] / len(df) * 100
    print(f"  {cat}: {major_cat_counts[cat]} students ({pct:.1f}%)")

# Show which majors are in each category
print("\nMajor breakdown by category:")
for category in ['STEM', 'Psychology', 'Others']:
    majors_in_cat = df[df['major_category'] == category]['major'].value_counts()
    print(f"\n{category}:")
    for major, count in majors_in_cat.items():
        print(f"  - {major}: {count}")

# ============================================================================
# 2. DEMOGRAPHIC OVERVIEW
# ============================================================================
print("\n" + "="*80)
print("2. DEMOGRAPHIC OVERVIEW")
print("="*80)

print("\nYear distribution:")
year_counts = df['year'].value_counts().sort_index()
print(year_counts)
print(f"\nYear 1 (Freshmen): {(year_counts[1]/len(df)*100):.1f}%")

print(f"\nFirst statistics class:")
first_class = df['first_stats_class'].value_counts()
print(first_class)
if True in first_class.index:
    print(f"Percentage taking first stats class: {(first_class[True]/len(df)*100):.1f}%")
elif len(first_class) > 0:
    print(f"Percentage taking first stats class: {(first_class.iloc[0]/len(df)*100):.1f}%")

# ============================================================================
# 3. ATTITUDE TOWARDS STATISTICS
# ============================================================================
print("\n" + "="*80)
print("3. ATTITUDE TOWARDS STATISTICS")
print("="*80)

attitude_cols = [
    'interest_in_statistics',
    'enjoyment_of_learning_stats',
    'openness_to_advanced_stats_courses',
    'stats_relevance_daily_life',
    'stats_usefulness_future_career',
    'importance_stats_for_all_students'
]

print("\nMean scores (1-5 scale):")
for col in attitude_cols:
    mean_val = df[col].mean()
    std_val = df[col].std()
    print(f"  {col}: {mean_val:.2f} ± {std_val:.2f}")

# ============================================================================
# 4. ANXIETY AND DIFFICULTY
# ============================================================================
print("\n" + "="*80)
print("4. ANXIETY AND DIFFICULTY ANALYSIS")
print("="*80)

print(f"\nStats Anxiety Level: {df['stats_anxiety_level'].mean():.2f} ± {df['stats_anxiety_level'].std():.2f}")
print(f"Stats Difficulty vs Other Courses: {df['stats_difficulty_vs_other_courses'].mean():.2f} ± {df['stats_difficulty_vs_other_courses'].std():.2f}")

# Anxiety distribution
anxiety_dist = df['stats_anxiety_level'].value_counts().sort_index()
print("\nAnxiety level distribution:")
for level, count in anxiety_dist.items():
    print(f"  Level {int(level)}: {count} students ({count/len(df)*100:.1f}%)")

# ============================================================================
# 5. CONFIDENCE AND COMPETENCE - COMPOSITE SCORE FOCUS
# ============================================================================
print("\n" + "="*80)
print("5. CONFIDENCE ANALYSIS - COMPOSITE SCORE")
print("="*80)

confidence_cols = [
    'confidence_understanding_new_stats',
    'comfort_interpreting_visualizations',
    'comfort_with_math_notation',
    'confidence_explaining_stats',
    'confidence_identifying_misleading_stats',
    'confidence_evaluating_sample_size',
    'comfort_distinguishing_correlation_causation'
]

# Create composite confidence score
df['confidence_composite'] = df[confidence_cols].mean(axis=1)
print(f"\n*** COMPOSITE CONFIDENCE SCORE: {df['confidence_composite'].mean():.2f} ± {df['confidence_composite'].std():.2f} ***")

print("\nIndividual components (for reference):")
for col in confidence_cols:
    mean_val = df[col].mean()
    print(f"  {col}: {mean_val:.2f}")

print("\nConfidence distribution statistics:")
print(f"  Minimum: {df['confidence_composite'].min():.2f}")
print(f"  25th percentile: {df['confidence_composite'].quantile(0.25):.2f}")
print(f"  Median: {df['confidence_composite'].median():.2f}")
print(f"  75th percentile: {df['confidence_composite'].quantile(0.75):.2f}")
print(f"  Maximum: {df['confidence_composite'].max():.2f}")

# ============================================================================
# 6. ANXIETY ~ CONFIDENCE REGRESSION ANALYSIS (KEY FOCUS)
# ============================================================================
print("\n" + "="*80)
print("6. REGRESSION ANALYSIS: ANXIETY ~ CONFIDENCE")
print("="*80)

# Prepare data for regression
regression_data = df[['stats_anxiety_level', 'confidence_composite']].dropna()
X = regression_data['stats_anxiety_level'].values.reshape(-1, 1)
y = regression_data['confidence_composite'].values

# Linear regression using scipy
slope, intercept, r_value, p_value, std_err = linregress(
    regression_data['stats_anxiety_level'],
    regression_data['confidence_composite']
)

print("\n*** LINEAR REGRESSION RESULTS ***")
print(f"Model: Confidence = {intercept:.3f} + {slope:.3f} * Anxiety")
print(f"\nRegression Equation:")
print(f"  Confidence_Composite = {intercept:.3f} + ({slope:.3f}) × Anxiety_Level")
print(f"\nCoefficients:")
print(f"  Intercept (β₀): {intercept:.3f}")
print(f"  Slope (β₁): {slope:.3f}")
print(f"  Standard Error: {std_err:.3f}")
print(f"\nModel Fit:")
print(f"  R-squared (R²): {r_value**2:.3f}")
print(f"  Pearson correlation (r): {r_value:.3f}")
print(f"  P-value: {p_value:.4f} {'***' if p_value < 0.001 else '**' if p_value < 0.01 else '*' if p_value < 0.05 else 'ns'}")

print(f"\nInterpretation:")
print(f"  - For each 1-point increase in anxiety, confidence decreases by {abs(slope):.3f} points")
print(f"  - Anxiety explains {r_value**2*100:.1f}% of the variance in confidence")
print(f"  - The relationship is {'statistically significant' if p_value < 0.05 else 'not significant'}")

# Residual analysis
y_pred = slope * regression_data['stats_anxiety_level'] + intercept
residuals = y - y_pred
print(f"\nResidual Analysis:")
print(f"  Mean residual: {np.mean(residuals):.4f} (should be ~0)")
print(f"  Std dev of residuals: {np.std(residuals):.3f}")
print(f"  RMSE: {np.sqrt(np.mean(residuals**2)):.3f}")

# Test for normality of residuals
stat, p_shapiro = shapiro(residuals)
print(f"\nShapiro-Wilk test for normality of residuals:")
print(f"  Statistic: {stat:.3f}, P-value: {p_shapiro:.3f}")
print(f"  Residuals are {'approximately normal' if p_shapiro > 0.05 else 'not normal'} (p {'>' if p_shapiro > 0.05 else '<'} 0.05)")

# ============================================================================
# 7. CORRELATIONS ANALYSIS
# ============================================================================
print("\n" + "="*80)
print("7. KEY CORRELATIONS")
print("="*80)

# Correlation between enjoyment and anxiety
valid_data = df[['enjoyment_of_learning_stats', 'stats_anxiety_level']].dropna()
corr_enjoy_anxiety, p_val = pearsonr(
    valid_data['enjoyment_of_learning_stats'],
    valid_data['stats_anxiety_level']
)
print(f"\nEnjoyment vs Anxiety: r = {corr_enjoy_anxiety:.3f}, p = {p_val:.4f}")

# Correlation between interest and future career usefulness
valid_data = df[['interest_in_statistics', 'stats_usefulness_future_career']].dropna()
corr_interest_career, p_val = pearsonr(
    valid_data['interest_in_statistics'],
    valid_data['stats_usefulness_future_career']
)
print(f"Interest vs Career Usefulness: r = {corr_interest_career:.3f}, p = {p_val:.4f}")

# ============================================================================
# 8. DETAILED T-TEST ANALYSIS: STEM vs NON-STEM GROUPS
# ============================================================================
print("\n" + "="*80)
print("8. DETAILED T-TEST ANALYSIS: STEM vs OTHER GROUPS")
print("="*80)

# Prepare data for STEM and comparison groups
stem_data = df[df['major_category'] == 'STEM']
psych_data = df[df['major_category'] == 'Psychology']
others_data = df[df['major_category'] == 'Others']
non_stem_data = df[df['major_category'] != 'STEM']  # Combined Psychology + Others

print(f"\nSample sizes:")
print(f"  STEM: n={len(stem_data)}")
print(f"  Psychology: n={len(psych_data)}")
print(f"  Others: n={len(others_data)}")
print(f"  Non-STEM (Psychology + Others): n={len(non_stem_data)}")

# Define all metrics to test
test_metrics = {
    'Confidence Composite': 'confidence_composite',
    'Anxiety Level': 'stats_anxiety_level',
    'Enjoyment': 'enjoyment_of_learning_stats',
    'Interest': 'interest_in_statistics',
    'Career Usefulness': 'stats_usefulness_future_career',
    'Openness to Advanced Courses': 'openness_to_advanced_stats_courses',
    'Math Notation Comfort': 'comfort_with_math_notation',
    'Understanding New Stats': 'confidence_understanding_new_stats',
    'Interpreting Visualizations': 'comfort_interpreting_visualizations'
}

# Store results for visualization
ttest_results = []

print("\n" + "="*80)
print("STEM vs Psychology - T-Tests")
print("="*80)

for metric_name, metric_col in test_metrics.items():
    stem_values = stem_data[metric_col].dropna()
    psych_values = psych_data[metric_col].dropna()
    
    if len(stem_values) > 0 and len(psych_values) > 0:
        t_stat, p_val = ttest_ind(stem_values, psych_values)
        stem_mean = stem_values.mean()
        psych_mean = psych_values.mean()
        diff = stem_mean - psych_mean
        
        # Cohen's d effect size
        pooled_std = np.sqrt(((len(stem_values)-1)*stem_values.std()**2 + 
                              (len(psych_values)-1)*psych_values.std()**2) / 
                             (len(stem_values) + len(psych_values) - 2))
        cohens_d = diff / pooled_std if pooled_std > 0 else 0
        
        result = {
            'comparison': 'STEM vs Psychology',
            'metric': metric_name,
            'stem_mean': stem_mean,
            'other_mean': psych_mean,
            'difference': diff,
            't_stat': t_stat,
            'p_value': p_val,
            'cohens_d': cohens_d,
            'significant': p_val < 0.05
        }
        ttest_results.append(result)
        
        sig_marker = '***' if p_val < 0.001 else '**' if p_val < 0.01 else '*' if p_val < 0.05 else 'ns'
        print(f"\n{metric_name}:")
        print(f"  STEM: {stem_mean:.2f} ± {stem_values.std():.2f}")
        print(f"  Psychology: {psych_mean:.2f} ± {psych_values.std():.2f}")
        print(f"  Difference: {diff:+.2f}")
        print(f"  t = {t_stat:.3f}, p = {p_val:.4f} {sig_marker}")
        print(f"  Cohen's d = {cohens_d:.3f} ({'small' if abs(cohens_d) < 0.5 else 'medium' if abs(cohens_d) < 0.8 else 'large'} effect)")

print("\n" + "="*80)
print("STEM vs Others - T-Tests")
print("="*80)

for metric_name, metric_col in test_metrics.items():
    stem_values = stem_data[metric_col].dropna()
    others_values = others_data[metric_col].dropna()
    
    if len(stem_values) > 0 and len(others_values) > 0:
        t_stat, p_val = ttest_ind(stem_values, others_values)
        stem_mean = stem_values.mean()
        others_mean = others_values.mean()
        diff = stem_mean - others_mean
        
        # Cohen's d effect size
        pooled_std = np.sqrt(((len(stem_values)-1)*stem_values.std()**2 + 
                              (len(others_values)-1)*others_values.std()**2) / 
                             (len(stem_values) + len(others_values) - 2))
        cohens_d = diff / pooled_std if pooled_std > 0 else 0
        
        result = {
            'comparison': 'STEM vs Others',
            'metric': metric_name,
            'stem_mean': stem_mean,
            'other_mean': others_mean,
            'difference': diff,
            't_stat': t_stat,
            'p_value': p_val,
            'cohens_d': cohens_d,
            'significant': p_val < 0.05
        }
        ttest_results.append(result)
        
        sig_marker = '***' if p_val < 0.001 else '**' if p_val < 0.01 else '*' if p_val < 0.05 else 'ns'
        print(f"\n{metric_name}:")
        print(f"  STEM: {stem_mean:.2f} ± {stem_values.std():.2f}")
        print(f"  Others: {others_mean:.2f} ± {others_values.std():.2f}")
        print(f"  Difference: {diff:+.2f}")
        print(f"  t = {t_stat:.3f}, p = {p_val:.4f} {sig_marker}")
        print(f"  Cohen's d = {cohens_d:.3f} ({'small' if abs(cohens_d) < 0.5 else 'medium' if abs(cohens_d) < 0.8 else 'large'} effect)")

print("\n" + "="*80)
print("STEM vs Non-STEM (Combined) - T-Tests")
print("="*80)

for metric_name, metric_col in test_metrics.items():
    stem_values = stem_data[metric_col].dropna()
    non_stem_values = non_stem_data[metric_col].dropna()
    
    if len(stem_values) > 0 and len(non_stem_values) > 0:
        t_stat, p_val = ttest_ind(stem_values, non_stem_values)
        stem_mean = stem_values.mean()
        non_stem_mean = non_stem_values.mean()
        diff = stem_mean - non_stem_mean
        
        # Cohen's d effect size
        pooled_std = np.sqrt(((len(stem_values)-1)*stem_values.std()**2 + 
                              (len(non_stem_values)-1)*non_stem_values.std()**2) / 
                             (len(stem_values) + len(non_stem_values) - 2))
        cohens_d = diff / pooled_std if pooled_std > 0 else 0
        
        result = {
            'comparison': 'STEM vs Non-STEM',
            'metric': metric_name,
            'stem_mean': stem_mean,
            'other_mean': non_stem_mean,
            'difference': diff,
            't_stat': t_stat,
            'p_value': p_val,
            'cohens_d': cohens_d,
            'significant': p_val < 0.05
        }
        ttest_results.append(result)
        
        sig_marker = '***' if p_val < 0.001 else '**' if p_val < 0.01 else '*' if p_val < 0.05 else 'ns'
        print(f"\n{metric_name}:")
        print(f"  STEM: {stem_mean:.2f} ± {stem_values.std():.2f}")
        print(f"  Non-STEM: {non_stem_mean:.2f} ± {non_stem_values.std():.2f}")
        print(f"  Difference: {diff:+.2f}")
        print(f"  t = {t_stat:.3f}, p = {p_val:.4f} {sig_marker}")
        print(f"  Cohen's d = {cohens_d:.3f} ({'small' if abs(cohens_d) < 0.5 else 'medium' if abs(cohens_d) < 0.8 else 'large'} effect)")

# Summary of significant results
print("\n" + "="*80)
print("SUMMARY: SIGNIFICANT RESULTS (p < 0.05)")
print("="*80)

significant_results = [r for r in ttest_results if r['significant']]
if len(significant_results) > 0:
    print(f"\nFound {len(significant_results)} significant differences:\n")
    for i, result in enumerate(significant_results, 1):
        print(f"{i}. {result['comparison']} - {result['metric']}")
        print(f"   STEM: {result['stem_mean']:.2f} vs Other: {result['other_mean']:.2f}")
        print(f"   Difference: {result['difference']:+.2f}")
        print(f"   p = {result['p_value']:.4f}, Cohen's d = {result['cohens_d']:.3f}")
        print()
else:
    print("\nNo significant differences found at p < 0.05 level.")

# Save results to CSV for visualization
results_df = pd.DataFrame(ttest_results)
results_df.to_csv('ttest_results_stem_comparison.csv', index=False)
print("T-test results saved to: ttest_results_stem_comparison.csv")

# ============================================================================
# 9. ANALYSIS BY YEAR
# ============================================================================
print("\n" + "="*80)
print("9. ANALYSIS BY YEAR")
print("="*80)

print("\nAnxiety by year:")
for year in sorted(df['year'].unique()):
    year_data = df[df['year'] == year]['stats_anxiety_level']
    print(f"  Year {int(year)}: {year_data.mean():.2f} ± {year_data.std():.2f} (n={len(year_data)})")

print("\nConfidence by year:")
for year in sorted(df['year'].unique()):
    year_data = df[df['year'] == year]['confidence_composite']
    print(f"  Year {int(year)}: {year_data.mean():.2f} ± {year_data.std():.2f} (n={len(year_data)})")

# ANOVA test for anxiety across years
year_groups = [df[df['year'] == year]['stats_anxiety_level'].dropna() for year in sorted(df['year'].unique())]
f_stat, p_val = stats.f_oneway(*year_groups)
print(f"\nANOVA - Anxiety across years: F = {f_stat:.3f}, p = {p_val:.4f}")

# ============================================================================
# 10. ANALYSIS BY MAJOR CATEGORY (STEM, Psychology, Others)
# ============================================================================
print("\n" + "="*80)
print("10. ANALYSIS BY MAJOR CATEGORY")
print("="*80)

for category in ['STEM', 'Psychology', 'Others']:
    cat_data = df[df['major_category'] == category]
    print(f"\n{category} (n={len(cat_data)}):")
    print(f"  Anxiety: {cat_data['stats_anxiety_level'].mean():.2f} ± {cat_data['stats_anxiety_level'].std():.2f}")
    print(f"  Confidence: {cat_data['confidence_composite'].mean():.2f} ± {cat_data['confidence_composite'].std():.2f}")
    print(f"  Enjoyment: {cat_data['enjoyment_of_learning_stats'].mean():.2f} ± {cat_data['enjoyment_of_learning_stats'].std():.2f}")
    print(f"  Interest: {cat_data['interest_in_statistics'].mean():.2f} ± {cat_data['interest_in_statistics'].std():.2f}")

# ANOVA tests for differences across major categories
print("\n*** ANOVA Tests Across Major Categories ***")

anxiety_by_major = [df[df['major_category'] == cat]['stats_anxiety_level'].dropna() 
                    for cat in ['STEM', 'Psychology', 'Others']]
f_stat, p_val = stats.f_oneway(*anxiety_by_major)
print(f"\nAnxiety across major categories: F = {f_stat:.3f}, p = {p_val:.4f}")

confidence_by_major = [df[df['major_category'] == cat]['confidence_composite'].dropna() 
                       for cat in ['STEM', 'Psychology', 'Others']]
f_stat, p_val = stats.f_oneway(*confidence_by_major)
print(f"Confidence across major categories: F = {f_stat:.3f}, p = {p_val:.4f}")

enjoyment_by_major = [df[df['major_category'] == cat]['enjoyment_of_learning_stats'].dropna() 
                      for cat in ['STEM', 'Psychology', 'Others']]
f_stat, p_val = stats.f_oneway(*enjoyment_by_major)
print(f"Enjoyment across major categories: F = {f_stat:.3f}, p = {p_val:.4f}")

# Pairwise comparisons if ANOVA is significant
print("\n*** Pairwise Comparisons (t-tests) ***")
categories = ['STEM', 'Psychology', 'Others']
for i in range(len(categories)):
    for j in range(i+1, len(categories)):
        cat1, cat2 = categories[i], categories[j]
        
        # Anxiety comparison
        anxiety1 = df[df['major_category'] == cat1]['stats_anxiety_level'].dropna()
        anxiety2 = df[df['major_category'] == cat2]['stats_anxiety_level'].dropna()
        t_stat, p_val = ttest_ind(anxiety1, anxiety2)
        print(f"\n{cat1} vs {cat2} - Anxiety:")
        print(f"  t = {t_stat:.3f}, p = {p_val:.4f} {'*' if p_val < 0.05 else 'ns'}")
        
        # Confidence comparison
        conf1 = df[df['major_category'] == cat1]['confidence_composite'].dropna()
        conf2 = df[df['major_category'] == cat2]['confidence_composite'].dropna()
        t_stat, p_val = ttest_ind(conf1, conf2)
        print(f"{cat1} vs {cat2} - Confidence:")
        print(f"  t = {t_stat:.3f}, p = {p_val:.4f} {'*' if p_val < 0.05 else 'ns'}")

# ============================================================================
# 11. FIRST-TIME vs REPEAT STUDENTS
# ============================================================================
print("\n" + "="*80)
print("11. FIRST-TIME vs REPEAT STUDENTS")
print("="*80)

first_timers = df[df['first_stats_class'] == True]
repeaters = df[df['first_stats_class'] == False]

print(f"\nFirst-time students: {len(first_timers)}")
print(f"Repeat students: {len(repeaters)}")

if len(repeaters) > 0:
    print("\nComparison of key metrics:")
    print(f"  Anxiety - First: {first_timers['stats_anxiety_level'].mean():.2f}, Repeat: {repeaters['stats_anxiety_level'].mean():.2f}")
    print(f"  Confidence - First: {first_timers['confidence_composite'].mean():.2f}, Repeat: {repeaters['confidence_composite'].mean():.2f}")
    print(f"  Interest - First: {first_timers['interest_in_statistics'].mean():.2f}, Repeat: {repeaters['interest_in_statistics'].mean():.2f}")

print("\n" + "="*80)
print("ANALYSIS COMPLETE")
print("="*80)

# Save the processed dataframe for visualization
df.to_csv('processed_data_with_categories.csv', index=False)
print("\nProcessed data saved to: processed_data_with_categories.csv")
