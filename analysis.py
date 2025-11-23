import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from scipy.stats import chi2_contingency, pearsonr, spearmanr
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
# 2. DEMOGRAPHIC OVERVIEW
# ============================================================================
print("\n" + "="*80)
print("2. DEMOGRAPHIC OVERVIEW")
print("="*80)

print("\nYear distribution:")
year_counts = df['year'].value_counts().sort_index()
print(year_counts)
print(f"\nYear 1 (Freshmen): {(year_counts[1]/len(df)*100):.1f}%")

print("\nTop 10 majors:")
major_counts = df['major'].value_counts().head(10)
print(major_counts)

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
# 5. CONFIDENCE AND COMPETENCE
# ============================================================================
print("\n" + "="*80)
print("5. CONFIDENCE AND COMPETENCE")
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

print("\nMean confidence scores (1-5 scale):")
for col in confidence_cols:
    mean_val = df[col].mean()
    print(f"  {col}: {mean_val:.2f}")

# Create composite confidence score
df['confidence_composite'] = df[confidence_cols].mean(axis=1)
print(f"\nComposite Confidence Score: {df['confidence_composite'].mean():.2f} ± {df['confidence_composite'].std():.2f}")

# ============================================================================
# 6. DEPARTMENT SATISFACTION
# ============================================================================
print("\n" + "="*80)
print("6. DEPARTMENT SATISFACTION")
print("="*80)

dept_cols = [
    'comfortable_approaching_department',
    'department_reputation_among_peers',
    'positive_impression_of_department',
    'department_organized_responsive',
    'department_cares_about_students',
    'department_inclusive',
    'know_where_to_seek_help'
]

print("\nMean satisfaction scores (1-5 scale):")
for col in dept_cols:
    mean_val = df[col].mean()
    print(f"  {col}: {mean_val:.2f}")

df['dept_satisfaction_composite'] = df[dept_cols].mean(axis=1)
print(f"\nComposite Department Satisfaction: {df['dept_satisfaction_composite'].mean():.2f} ± {df['dept_satisfaction_composite'].std():.2f}")

# ============================================================================
# 7. CORRELATIONS ANALYSIS
# ============================================================================
print("\n" + "="*80)
print("7. KEY CORRELATIONS")
print("="*80)

# Correlation between anxiety and confidence
valid_data = df[['stats_anxiety_level', 'confidence_composite']].dropna()
corr_anxiety_confidence, p_val = pearsonr(
    valid_data['stats_anxiety_level'],
    valid_data['confidence_composite']
)
print(f"\nAnxiety vs Confidence: r = {corr_anxiety_confidence:.3f}, p = {p_val:.4f}")

# Correlation between enjoyment and anxiety
valid_data = df[['enjoyment_of_learning_stats', 'stats_anxiety_level']].dropna()
corr_enjoy_anxiety, p_val = pearsonr(
    valid_data['enjoyment_of_learning_stats'],
    valid_data['stats_anxiety_level']
)
print(f"Enjoyment vs Anxiety: r = {corr_enjoy_anxiety:.3f}, p = {p_val:.4f}")

# Correlation between interest and future career usefulness
valid_data = df[['interest_in_statistics', 'stats_usefulness_future_career']].dropna()
corr_interest_career, p_val = pearsonr(
    valid_data['interest_in_statistics'],
    valid_data['stats_usefulness_future_career']
)
print(f"Interest vs Career Usefulness: r = {corr_interest_career:.3f}, p = {p_val:.4f}")

# Correlation between confidence and department satisfaction
valid_data = df[['confidence_composite', 'dept_satisfaction_composite']].dropna()
corr_conf_dept, p_val = pearsonr(
    valid_data['confidence_composite'],
    valid_data['dept_satisfaction_composite']
)
print(f"Confidence vs Dept Satisfaction: r = {corr_conf_dept:.3f}, p = {p_val:.4f}")

# ============================================================================
# 8. COMPARISON BY YEAR
# ============================================================================
print("\n" + "="*80)
print("8. ANALYSIS BY YEAR")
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
# 9. PSYCHOLOGY MAJOR ANALYSIS (Most common major)
# ============================================================================
print("\n" + "="*80)
print("9. PSYCHOLOGY MAJOR DEEP DIVE")
print("="*80)

psych_students = df[df['major'].str.contains('Psychology', case=False, na=False)]
other_students = df[~df['major'].str.contains('Psychology', case=False, na=False)]

print(f"\nPsychology students: {len(psych_students)}")
print(f"Other students: {len(other_students)}")

print("\nComparison of key metrics:")
print(f"  Anxiety - Psych: {psych_students['stats_anxiety_level'].mean():.2f}, Others: {other_students['stats_anxiety_level'].mean():.2f}")
print(f"  Confidence - Psych: {psych_students['confidence_composite'].mean():.2f}, Others: {other_students['confidence_composite'].mean():.2f}")
print(f"  Enjoyment - Psych: {psych_students['enjoyment_of_learning_stats'].mean():.2f}, Others: {other_students['enjoyment_of_learning_stats'].mean():.2f}")

# T-test for anxiety difference
t_stat, p_val = stats.ttest_ind(
    psych_students['stats_anxiety_level'].dropna(),
    other_students['stats_anxiety_level'].dropna()
)
print(f"\nT-test (Anxiety - Psych vs Others): t = {t_stat:.3f}, p = {p_val:.4f}")

# ============================================================================
# 10. FIRST TIME vs REPEAT STUDENTS
# ============================================================================
print("\n" + "="*80)
print("10. FIRST-TIME vs REPEAT STUDENTS")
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

