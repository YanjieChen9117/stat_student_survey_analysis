import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr, linregress
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

# Read and preprocess data
df = pd.read_csv('Student Attitudes About Statistics Survey (Responses)_preprocessed.csv')
df = df.dropna(how='all')
# first_stats_class is already boolean type in pandas

numeric_cols = df.columns[3:29]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Categorize majors
stem_keywords = [
    'Economics', 'Math', 'Physics', 'Biology', 'Science', 
    'Engineering', 'Architecture', 'Cognitive Science'
]

def categorize_major(major):
    if pd.isna(major):
        return 'Others'
    major_lower = str(major).lower()
    if 'psych' in major_lower:
        return 'Psychology'
    for keyword in stem_keywords:
        if keyword.lower() in major_lower:
            return 'STEM'
    return 'Others'

df['major_category'] = df['major'].apply(categorize_major)

# Define test metrics (needed for plot 8)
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

# Create composite scores
confidence_cols = [
    'confidence_understanding_new_stats',
    'comfort_interpreting_visualizations',
    'comfort_with_math_notation',
    'confidence_explaining_stats',
    'confidence_identifying_misleading_stats',
    'confidence_evaluating_sample_size',
    'comfort_distinguishing_correlation_causation'
]
df['confidence_composite'] = df[confidence_cols].mean(axis=1)

# ============================================================================
# VISUALIZATION 1: Demographics Overview with Major Categories
# ============================================================================
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Student Demographics Overview', fontsize=16, fontweight='bold')

# Year distribution
year_counts = df['year'].value_counts().sort_index()
axes[0, 0].bar(year_counts.index, year_counts.values, color='skyblue', edgecolor='black')
axes[0, 0].set_xlabel('Year', fontweight='bold')
axes[0, 0].set_ylabel('Number of Students', fontweight='bold')
axes[0, 0].set_title('Distribution by Year')
axes[0, 0].set_xticks([1, 2, 3, 4])
axes[0, 0].set_xticklabels(['Year 1', 'Year 2', 'Year 3', 'Year 4'])
for i, v in enumerate(year_counts.values):
    axes[0, 0].text(year_counts.index[i], v + 0.5, str(v), ha='center', fontweight='bold')

# Major categories
major_cat_counts = df['major_category'].value_counts()
colors_major = ['#ff9999', '#66b3ff', '#99ff99']
axes[0, 1].bar(range(len(major_cat_counts)), major_cat_counts.values, 
               color=colors_major, edgecolor='black')
axes[0, 1].set_xticks(range(len(major_cat_counts)))
axes[0, 1].set_xticklabels(major_cat_counts.index, fontweight='bold')
axes[0, 1].set_ylabel('Number of Students', fontweight='bold')
axes[0, 1].set_title('Distribution by Major Category')
for i, v in enumerate(major_cat_counts.values):
    axes[0, 1].text(i, v + 0.5, f'{v}\n({v/len(df)*100:.1f}%)', 
                    ha='center', fontweight='bold')

# First stats class
first_class = df['first_stats_class'].value_counts()
colors_pie = ['#ff9999', '#66b3ff']
axes[1, 0].pie(first_class.values, labels=['First Time', 'Repeat'], autopct='%1.1f%%',
               colors=colors_pie, startangle=90, textprops={'fontweight': 'bold'})
axes[1, 0].set_title('First Statistics Class?')

# Major category pie
colors_pie2 = ['#ff9999', '#66b3ff', '#99ff99']
axes[1, 1].pie(major_cat_counts.values, labels=major_cat_counts.index,
               autopct='%1.1f%%', colors=colors_pie2, startangle=90,
               textprops={'fontweight': 'bold'})
axes[1, 1].set_title('Major Category Distribution')

plt.tight_layout()
plt.savefig('plot1_demographics.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plot1_demographics.png")
plt.close()

# ============================================================================
# VISUALIZATION 2: Attitudes Towards Statistics
# ============================================================================
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Student Attitudes Towards Statistics', fontsize=16, fontweight='bold')

attitude_cols = [
    'interest_in_statistics',
    'enjoyment_of_learning_stats',
    'openness_to_advanced_stats_courses',
    'stats_relevance_daily_life',
    'stats_usefulness_future_career',
    'importance_stats_for_all_students'
]

# Mean scores with error bars
means = [df[col].mean() for col in attitude_cols]
stds = [df[col].std() for col in attitude_cols]
labels = ['Interest', 'Enjoyment', 'Openness to\nAdvanced', 'Daily Life\nRelevance', 
          'Career\nUsefulness', 'Importance\nfor All']

x_pos = np.arange(len(labels))
axes[0, 0].bar(x_pos, means, yerr=stds, capsize=5, color='lightgreen', 
               edgecolor='black', alpha=0.7, error_kw={'linewidth': 2})
axes[0, 0].set_ylabel('Mean Score (1-5)', fontweight='bold')
axes[0, 0].set_title('Attitude Metrics Overview')
axes[0, 0].set_xticks(x_pos)
axes[0, 0].set_xticklabels(labels, fontsize=9)
axes[0, 0].set_ylim(0, 5.5)
axes[0, 0].axhline(y=3, color='r', linestyle='--', alpha=0.5, label='Neutral (3.0)')
axes[0, 0].legend()

# Distribution of interest levels
interest_dist = df['interest_in_statistics'].value_counts().sort_index()
axes[0, 1].bar(interest_dist.index, interest_dist.values, color='steelblue', edgecolor='black')
axes[0, 1].set_xlabel('Interest Level', fontweight='bold')
axes[0, 1].set_ylabel('Number of Students', fontweight='bold')
axes[0, 1].set_title('Interest in Statistics Distribution')
axes[0, 1].set_xticks([1, 2, 3, 4, 5])
for i, v in enumerate(interest_dist.values):
    axes[0, 1].text(interest_dist.index[i], v + 0.3, str(v), ha='center', fontweight='bold')

# Enjoyment vs Openness to advanced courses
axes[1, 0].scatter(df['enjoyment_of_learning_stats'], 
                   df['openness_to_advanced_stats_courses'],
                   alpha=0.6, s=100, color='purple', edgecolors='black', linewidth=0.5)
axes[1, 0].set_xlabel('Enjoyment of Learning Stats', fontweight='bold')
axes[1, 0].set_ylabel('Openness to Advanced Courses', fontweight='bold')
axes[1, 0].set_title('Enjoyment vs Openness to Advanced Courses')
axes[1, 0].set_xlim(0.5, 5.5)
axes[1, 0].set_ylim(0.5, 5.5)
# Add correlation
valid_data = df[['enjoyment_of_learning_stats', 'openness_to_advanced_stats_courses']].dropna()
r, p = pearsonr(valid_data['enjoyment_of_learning_stats'], 
                valid_data['openness_to_advanced_stats_courses'])
axes[1, 0].text(0.05, 0.95, f'r = {r:.3f}\np = {p:.4f}', 
                transform=axes[1, 0].transAxes, fontsize=11,
                verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

# Career usefulness by year
career_by_year = df.groupby('year')['stats_usefulness_future_career'].agg(['mean', 'std'])
axes[1, 1].errorbar(career_by_year.index, career_by_year['mean'], 
                    yerr=career_by_year['std'], marker='o', markersize=10,
                    linewidth=2, capsize=5, color='darkorange')
axes[1, 1].set_xlabel('Year', fontweight='bold')
axes[1, 1].set_ylabel('Mean Career Usefulness Score', fontweight='bold')
axes[1, 1].set_title('Perceived Career Usefulness by Year')
axes[1, 1].set_xticks([1, 2, 3, 4])
axes[1, 1].set_xticklabels(['Year 1', 'Year 2', 'Year 3', 'Year 4'])
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('plot2_attitudes.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plot2_attitudes.png")
plt.close()

# ============================================================================
# VISUALIZATION 3: Anxiety and Difficulty
# ============================================================================
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Statistics Anxiety and Difficulty Perceptions', fontsize=16, fontweight='bold')

# Anxiety distribution
anxiety_dist = df['stats_anxiety_level'].value_counts().sort_index()
colors_anxiety = ['#2ecc71', '#f39c12', '#e74c3c', '#c0392b', '#7f0000']
axes[0, 0].bar(anxiety_dist.index, anxiety_dist.values, 
               color=[colors_anxiety[int(i)-1] for i in anxiety_dist.index],
               edgecolor='black', linewidth=1.5)
axes[0, 0].set_xlabel('Anxiety Level', fontweight='bold')
axes[0, 0].set_ylabel('Number of Students', fontweight='bold')
axes[0, 0].set_title('Statistics Anxiety Distribution')
axes[0, 0].set_xticks([1, 2, 3, 4, 5])
axes[0, 0].set_xticklabels(['1\n(Low)', '2', '3\n(Medium)', '4', '5\n(High)'])
for i, v in enumerate(anxiety_dist.values):
    axes[0, 0].text(anxiety_dist.index[i], v + 0.3, str(v), ha='center', 
                    fontweight='bold', fontsize=11)

# Anxiety by major category
anxiety_by_major = df.groupby('major_category')['stats_anxiety_level'].agg(['mean', 'std', 'count'])
categories = ['STEM', 'Psychology', 'Others']
x_pos = np.arange(len(categories))
means = [anxiety_by_major.loc[cat, 'mean'] if cat in anxiety_by_major.index else 0 for cat in categories]
stds = [anxiety_by_major.loc[cat, 'std'] if cat in anxiety_by_major.index else 0 for cat in categories]
axes[0, 1].bar(x_pos, means, yerr=stds, capsize=5, 
               color=['#ff9999', '#66b3ff', '#99ff99'], edgecolor='black', linewidth=1.5)
axes[0, 1].set_xlabel('Major Category', fontweight='bold')
axes[0, 1].set_ylabel('Mean Anxiety Level', fontweight='bold')
axes[0, 1].set_title('Anxiety Level by Major Category')
axes[0, 1].set_xticks(x_pos)
axes[0, 1].set_xticklabels(categories)
axes[0, 1].axhline(y=3, color='gray', linestyle='--', alpha=0.5)
axes[0, 1].set_ylim(0, 5)

# Difficulty perception
difficulty_dist = df['stats_difficulty_vs_other_courses'].value_counts().sort_index()
axes[1, 0].bar(difficulty_dist.index, difficulty_dist.values, 
               color='lightblue', edgecolor='black', linewidth=1.5)
axes[1, 0].set_xlabel('Difficulty vs Other Courses', fontweight='bold')
axes[1, 0].set_ylabel('Number of Students', fontweight='bold')
axes[1, 0].set_title('Perceived Difficulty vs Other Courses')
axes[1, 0].set_xticks([1, 2, 3, 4, 5])
axes[1, 0].set_xticklabels(['1\n(Easier)', '2', '3\n(Similar)', '4', '5\n(Harder)'])
for i, v in enumerate(difficulty_dist.values):
    axes[1, 0].text(difficulty_dist.index[i], v + 0.3, str(v), ha='center', 
                    fontweight='bold', fontsize=11)

# Anxiety by year
anxiety_by_year = df.groupby('year')['stats_anxiety_level'].agg(['mean', 'std'])
axes[1, 1].errorbar(anxiety_by_year.index, anxiety_by_year['mean'], 
                    yerr=anxiety_by_year['std'], marker='s', markersize=10,
                    linewidth=2, capsize=5, color='crimson')
axes[1, 1].set_xlabel('Year', fontweight='bold')
axes[1, 1].set_ylabel('Mean Anxiety Level', fontweight='bold')
axes[1, 1].set_title('Anxiety Level by Year')
axes[1, 1].set_xticks([1, 2, 3, 4])
axes[1, 1].set_xticklabels(['Year 1', 'Year 2', 'Year 3', 'Year 4'])
axes[1, 1].axhline(y=3, color='gray', linestyle='--', alpha=0.5)
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('plot3_anxiety_difficulty.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plot3_anxiety_difficulty.png")
plt.close()

# ============================================================================
# VISUALIZATION 4: Confidence Composite Score Focus
# ============================================================================
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Student Confidence - Composite Score Analysis', fontsize=16, fontweight='bold')

# Confidence distribution (composite) - MAIN FOCUS
axes[0, 0].hist(df['confidence_composite'], bins=15, color='teal', 
                edgecolor='black', alpha=0.7)
axes[0, 0].set_xlabel('Confidence Composite Score', fontweight='bold', fontsize=12)
axes[0, 0].set_ylabel('Number of Students', fontweight='bold', fontsize=12)
axes[0, 0].set_title('Distribution of Composite Confidence Score', fontsize=12, fontweight='bold')
axes[0, 0].axvline(df['confidence_composite'].mean(), color='red', 
                   linestyle='--', linewidth=2, label=f'Mean: {df["confidence_composite"].mean():.2f}')
axes[0, 0].axvline(df['confidence_composite'].median(), color='blue', 
                   linestyle='--', linewidth=2, label=f'Median: {df["confidence_composite"].median():.2f}')
axes[0, 0].legend(fontsize=10)
axes[0, 0].text(0.02, 0.98, f'μ = {df["confidence_composite"].mean():.2f}\nσ = {df["confidence_composite"].std():.2f}',
                transform=axes[0, 0].transAxes, fontsize=11, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

# Confidence by major category
conf_by_major = df.groupby('major_category')['confidence_composite'].agg(['mean', 'std'])
x_pos = np.arange(len(categories))
means = [conf_by_major.loc[cat, 'mean'] if cat in conf_by_major.index else 0 for cat in categories]
stds = [conf_by_major.loc[cat, 'std'] if cat in conf_by_major.index else 0 for cat in categories]
axes[0, 1].bar(x_pos, means, yerr=stds, capsize=5,
               color=['#ff9999', '#66b3ff', '#99ff99'],
               edgecolor='black', linewidth=1.5, alpha=0.8)
axes[0, 1].set_xlabel('Major Category', fontweight='bold', fontsize=12)
axes[0, 1].set_ylabel('Mean Confidence Score', fontweight='bold', fontsize=12)
axes[0, 1].set_title('Confidence by Major Category', fontsize=12, fontweight='bold')
axes[0, 1].set_xticks(x_pos)
axes[0, 1].set_xticklabels(categories, fontsize=11)
axes[0, 1].set_ylim(0, 5)
axes[0, 1].axhline(y=3, color='gray', linestyle='--', alpha=0.5, label='Neutral')
axes[0, 1].legend()

# Confidence by year
conf_by_year = df.groupby('year')['confidence_composite'].agg(['mean', 'std'])
axes[1, 0].bar(conf_by_year.index, conf_by_year['mean'], 
               yerr=conf_by_year['std'], capsize=5,
               color=['#e8f4f8', '#b3d9e6', '#7eb8d4', '#4a97c2'],
               edgecolor='black', linewidth=1.5)
axes[1, 0].set_xlabel('Year', fontweight='bold', fontsize=12)
axes[1, 0].set_ylabel('Mean Confidence Score', fontweight='bold', fontsize=12)
axes[1, 0].set_title('Confidence by Year', fontsize=12, fontweight='bold')
axes[1, 0].set_xticks([1, 2, 3, 4])
axes[1, 0].set_xticklabels(['Year 1', 'Year 2', 'Year 3', 'Year 4'], fontsize=11)
axes[1, 0].set_ylim(0, 5)

# Boxplot comparison by major category
data_conf = [df[df['major_category'] == cat]['confidence_composite'].dropna() 
             for cat in categories]
bp = axes[1, 1].boxplot(data_conf, labels=categories,
                        patch_artist=True, widths=0.6)
for patch, color in zip(bp['boxes'], ['#ff9999', '#66b3ff', '#99ff99']):
    patch.set_facecolor(color)
    patch.set_edgecolor('black')
    patch.set_linewidth(1.5)
for element in ['whiskers', 'fliers', 'means', 'medians', 'caps']:
    plt.setp(bp[element], color='black', linewidth=1.5)
axes[1, 1].set_ylabel('Confidence Composite Score', fontweight='bold', fontsize=12)
axes[1, 1].set_xlabel('Major Category', fontweight='bold', fontsize=12)
axes[1, 1].set_title('Confidence Distribution by Major', fontsize=12, fontweight='bold')
axes[1, 1].grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('plot4_confidence.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plot4_confidence.png")
plt.close()

# ============================================================================
# VISUALIZATION 5: ANXIETY ~ CONFIDENCE REGRESSION ANALYSIS (KEY PLOT)
# ============================================================================
fig = plt.figure(figsize=(16, 10))
gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)
fig.suptitle('Anxiety ~ Confidence: Regression Analysis', fontsize=18, fontweight='bold')

# Main regression plot
ax1 = fig.add_subplot(gs[0, :])
regression_data = df[['stats_anxiety_level', 'confidence_composite']].dropna()
X = regression_data['stats_anxiety_level'].values
y = regression_data['confidence_composite'].values

# Perform linear regression
slope, intercept, r_value, p_value, std_err = linregress(X, y)

# Scatter plot with regression line
ax1.scatter(X, y, alpha=0.6, s=120, color='darkblue', edgecolors='black', linewidth=1)
x_line = np.linspace(X.min(), X.max(), 100)
y_line = slope * x_line + intercept
ax1.plot(x_line, y_line, 'r-', linewidth=3, label='Regression Line')

# Add confidence interval
from scipy import stats as sp_stats
predict_mean = slope * X + intercept
residuals = y - predict_mean
std_residuals = np.std(residuals)
ci = 1.96 * std_residuals  # 95% confidence interval
ax1.fill_between(x_line, y_line - ci, y_line + ci, alpha=0.2, color='red', label='95% CI')

ax1.set_xlabel('Anxiety Level', fontweight='bold', fontsize=14)
ax1.set_ylabel('Confidence Composite Score', fontweight='bold', fontsize=14)
ax1.set_title('Linear Regression: Confidence = f(Anxiety)', fontsize=14, fontweight='bold')
ax1.grid(True, alpha=0.3)
ax1.legend(fontsize=11)

# Add regression equation and statistics
equation_text = f'Confidence = {intercept:.3f} + ({slope:.3f}) × Anxiety\n\n'
equation_text += f'R² = {r_value**2:.3f}\n'
equation_text += f'r = {r_value:.3f}\n'
equation_text += f'p = {p_value:.4f} {"***" if p_value < 0.001 else "**" if p_value < 0.01 else "*" if p_value < 0.05 else "ns"}\n'
equation_text += f'RMSE = {np.sqrt(np.mean(residuals**2)):.3f}\n\n'
equation_text += f'Interpretation:\n'
equation_text += f'Each 1-point ↑ in anxiety\n'
equation_text += f'→ {abs(slope):.3f}-point ↓ in confidence'

ax1.text(0.02, 0.98, equation_text, transform=ax1.transAxes, fontsize=11,
         verticalalignment='top', fontweight='bold',
         bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.8, edgecolor='black', linewidth=2))

# Residual plot
ax2 = fig.add_subplot(gs[1, 0])
ax2.scatter(predict_mean, residuals, alpha=0.6, s=80, color='green', edgecolors='black')
ax2.axhline(y=0, color='red', linestyle='--', linewidth=2)
ax2.set_xlabel('Predicted Confidence', fontweight='bold', fontsize=12)
ax2.set_ylabel('Residuals', fontweight='bold', fontsize=12)
ax2.set_title('Residual Plot', fontsize=12, fontweight='bold')
ax2.grid(True, alpha=0.3)
ax2.text(0.02, 0.98, f'Mean residual: {np.mean(residuals):.4f}\nStd residual: {np.std(residuals):.3f}',
         transform=ax2.transAxes, fontsize=10, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.7))

# Q-Q plot for normality
ax3 = fig.add_subplot(gs[1, 1])
sp_stats.probplot(residuals, dist="norm", plot=ax3)
ax3.set_title('Q-Q Plot (Normality Check)', fontsize=12, fontweight='bold')
ax3.grid(True, alpha=0.3)

plt.savefig('plot5_regression_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plot5_regression_analysis.png")
plt.close()

# ============================================================================
# VISUALIZATION 6: Correlation Heatmap (Simplified - No Department)
# ============================================================================
fig, ax = plt.subplots(figsize=(12, 10))

key_variables = [
    'interest_in_statistics',
    'enjoyment_of_learning_stats',
    'stats_usefulness_future_career',
    'stats_anxiety_level',
    'stats_difficulty_vs_other_courses',
    'confidence_composite',
    'stats_relevance_daily_life',
    'importance_stats_for_all_students'
]

corr_matrix = df[key_variables].corr()

# Create heatmap
sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
            center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8},
            ax=ax, vmin=-1, vmax=1)

# Update labels
labels = ['Interest', 'Enjoyment', 'Career Usefulness', 'Anxiety', 
          'Difficulty', 'Confidence', 'Daily Relevance', 'Importance']
ax.set_xticklabels(labels, rotation=45, ha='right', fontsize=11)
ax.set_yticklabels(labels, rotation=0, fontsize=11)
ax.set_title('Correlation Matrix of Key Variables', fontsize=16, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig('plot6_correlation_heatmap.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plot6_correlation_heatmap.png")
plt.close()

# ============================================================================
# VISUALIZATION 7: Major Category Comparison
# ============================================================================
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Performance by Major Category: STEM vs Psychology vs Others', 
             fontsize=16, fontweight='bold')

categories = ['STEM', 'Psychology', 'Others']
colors_cat = ['#ff9999', '#66b3ff', '#99ff99']

# Anxiety comparison
ax = axes[0, 0]
data_anxiety = [df[df['major_category'] == cat]['stats_anxiety_level'].dropna() 
                for cat in categories]
bp = ax.boxplot(data_anxiety, labels=categories, patch_artist=True, widths=0.6)
for patch, color in zip(bp['boxes'], colors_cat):
    patch.set_facecolor(color)
    patch.set_edgecolor('black')
    patch.set_linewidth(1.5)
ax.set_ylabel('Anxiety Level', fontweight='bold', fontsize=12)
ax.set_title('Anxiety by Major Category', fontsize=12, fontweight='bold')
ax.grid(True, alpha=0.3, axis='y')

# Confidence comparison
ax = axes[0, 1]
data_conf = [df[df['major_category'] == cat]['confidence_composite'].dropna() 
             for cat in categories]
bp = ax.boxplot(data_conf, labels=categories, patch_artist=True, widths=0.6)
for patch, color in zip(bp['boxes'], colors_cat):
    patch.set_facecolor(color)
    patch.set_edgecolor('black')
    patch.set_linewidth(1.5)
ax.set_ylabel('Confidence Score', fontweight='bold', fontsize=12)
ax.set_title('Confidence by Major Category', fontsize=12, fontweight='bold')
ax.grid(True, alpha=0.3, axis='y')

# Enjoyment comparison
ax = axes[1, 0]
data_enjoy = [df[df['major_category'] == cat]['enjoyment_of_learning_stats'].dropna() 
              for cat in categories]
bp = ax.boxplot(data_enjoy, labels=categories, patch_artist=True, widths=0.6)
for patch, color in zip(bp['boxes'], colors_cat):
    patch.set_facecolor(color)
    patch.set_edgecolor('black')
    patch.set_linewidth(1.5)
ax.set_ylabel('Enjoyment Score', fontweight='bold', fontsize=12)
ax.set_title('Enjoyment by Major Category', fontsize=12, fontweight='bold')
ax.grid(True, alpha=0.3, axis='y')

# Interest comparison
ax = axes[1, 1]
data_interest = [df[df['major_category'] == cat]['interest_in_statistics'].dropna() 
                 for cat in categories]
bp = ax.boxplot(data_interest, labels=categories, patch_artist=True, widths=0.6)
for patch, color in zip(bp['boxes'], colors_cat):
    patch.set_facecolor(color)
    patch.set_edgecolor('black')
    patch.set_linewidth(1.5)
ax.set_ylabel('Interest Score', fontweight='bold', fontsize=12)
ax.set_title('Interest by Major Category', fontsize=12, fontweight='bold')
ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('plot7_major_category_comparison.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plot7_major_category_comparison.png")
plt.close()

# ============================================================================
# VISUALIZATION 8: T-Test Results - STEM vs Other Groups (SIGNIFICANT RESULTS)
# ============================================================================

# Read t-test results if available
try:
    ttest_df = pd.read_csv('ttest_results_stem_comparison.csv')
    
    # Filter for significant results only
    sig_results = ttest_df[ttest_df['significant'] == True].copy()
    
    if len(sig_results) > 0:
        print(f"\nGenerating visualization for {len(sig_results)} significant t-test results...")
        
        fig = plt.figure(figsize=(16, 12))
        gs = fig.add_gridspec(3, 2, hspace=0.35, wspace=0.3)
        fig.suptitle('T-Test Analysis: STEM vs Other Groups - Significant Differences', 
                     fontsize=18, fontweight='bold')
        
        # Plot 1: Forest plot of effect sizes (significant results only)
        ax1 = fig.add_subplot(gs[0, :])
        
        # Sort by effect size
        sig_results_sorted = sig_results.sort_values('cohens_d', ascending=True)
        
        y_pos = np.arange(len(sig_results_sorted))
        colors_forest = ['#2ecc71' if d > 0 else '#e74c3c' for d in sig_results_sorted['cohens_d']]
        
        ax1.barh(y_pos, sig_results_sorted['cohens_d'], color=colors_forest, 
                edgecolor='black', linewidth=1.5, alpha=0.7)
        ax1.axvline(x=0, color='black', linestyle='-', linewidth=2)
        ax1.axvline(x=0.2, color='gray', linestyle='--', alpha=0.5, label='Small effect')
        ax1.axvline(x=0.5, color='gray', linestyle='--', alpha=0.5, label='Medium effect')
        ax1.axvline(x=0.8, color='gray', linestyle='--', alpha=0.5, label='Large effect')
        ax1.axvline(x=-0.2, color='gray', linestyle='--', alpha=0.5)
        ax1.axvline(x=-0.5, color='gray', linestyle='--', alpha=0.5)
        ax1.axvline(x=-0.8, color='gray', linestyle='--', alpha=0.5)
        
        labels = [f"{row['comparison']}\n{row['metric']}\n(p={row['p_value']:.3f})" 
                 for _, row in sig_results_sorted.iterrows()]
        ax1.set_yticks(y_pos)
        ax1.set_yticklabels(labels, fontsize=9)
        ax1.set_xlabel("Cohen's d (Effect Size)", fontweight='bold', fontsize=12)
        ax1.set_title("Effect Sizes of Significant Differences (STEM advantage →)", 
                     fontsize=14, fontweight='bold')
        ax1.legend(loc='lower right')
        ax1.grid(True, alpha=0.3, axis='x')
        
        # Add effect size values
        for i, (idx, row) in enumerate(sig_results_sorted.iterrows()):
            ax1.text(row['cohens_d'], i, f"  d={row['cohens_d']:.2f}", 
                    va='center', fontweight='bold', fontsize=9)
        
        # Plot 2: Comparison bars for each significant metric
        significant_metrics = sig_results['metric'].unique()
        
        if len(significant_metrics) >= 1:
            # Get the most significant result
            most_sig = sig_results.loc[sig_results['p_value'].idxmin()]
            
            ax2 = fig.add_subplot(gs[1, 0])
            
            # Create grouped bar chart for the most significant metric
            metric_col = test_metrics.get(most_sig['metric'], most_sig['metric'])
            
            stem_val = df[df['major_category'] == 'STEM'][metric_col].dropna()
            psych_val = df[df['major_category'] == 'Psychology'][metric_col].dropna()
            others_val = df[df['major_category'] == 'Others'][metric_col].dropna()
            
            categories = ['STEM', 'Psychology', 'Others']
            means = [stem_val.mean(), psych_val.mean(), others_val.mean()]
            stds = [stem_val.std(), psych_val.std(), others_val.std()]
            
            x_pos = np.arange(len(categories))
            bars = ax2.bar(x_pos, means, yerr=stds, capsize=5, 
                          color=['#ff9999', '#66b3ff', '#99ff99'],
                          edgecolor='black', linewidth=2, alpha=0.8)
            
            ax2.set_ylabel('Score', fontweight='bold', fontsize=12)
            ax2.set_title(f'Most Significant: {most_sig["metric"]}\n(p = {most_sig["p_value"]:.4f})', 
                         fontsize=12, fontweight='bold')
            ax2.set_xticks(x_pos)
            ax2.set_xticklabels(categories, fontsize=11)
            ax2.set_ylim(0, 5.5)
            
            # Add significance stars
            if 'STEM vs Psychology' in most_sig['comparison'] or 'STEM vs Non-STEM' in most_sig['comparison']:
                y_max = max(means) + max(stds) + 0.3
                ax2.plot([0, 1], [y_max, y_max], 'k-', linewidth=2)
                p_val = most_sig['p_value']
                stars = '***' if p_val < 0.001 else '**' if p_val < 0.01 else '*'
                ax2.text(0.5, y_max, stars, ha='center', fontsize=16, fontweight='bold')
            
            # Add value labels on bars
            for i, (bar, m, s) in enumerate(zip(bars, means, stds)):
                ax2.text(bar.get_x() + bar.get_width()/2, m + s + 0.1, 
                        f'{m:.2f}', ha='center', fontsize=10, fontweight='bold')
        
        # Plot 3: P-value visualization
        ax3 = fig.add_subplot(gs[1, 1])
        
        # Create categories for better visualization
        sig_results_plot = sig_results.copy()
        sig_results_plot['metric_short'] = sig_results_plot['metric'].apply(
            lambda x: x[:20] + '...' if len(x) > 20 else x
        )
        sig_results_plot['comparison_short'] = sig_results_plot['comparison'].apply(
            lambda x: x.replace('STEM vs ', '')
        )
        sig_results_plot['label'] = sig_results_plot['metric_short'] + '\n(' + sig_results_plot['comparison_short'] + ')'
        
        # Sort by p-value
        sig_results_plot = sig_results_plot.sort_values('p_value')
        
        y_pos = np.arange(len(sig_results_plot))
        colors_p = ['#2ecc71' if p < 0.01 else '#f39c12' if p < 0.05 else '#e74c3c' 
                   for p in sig_results_plot['p_value']]
        
        ax3.barh(y_pos, -np.log10(sig_results_plot['p_value']), color=colors_p, 
                edgecolor='black', linewidth=1.5, alpha=0.7)
        ax3.axvline(x=-np.log10(0.05), color='red', linestyle='--', linewidth=2, 
                   label='p = 0.05 threshold')
        ax3.axvline(x=-np.log10(0.01), color='darkred', linestyle='--', linewidth=2, 
                   label='p = 0.01 threshold')
        
        ax3.set_yticks(y_pos)
        ax3.set_yticklabels(sig_results_plot['label'], fontsize=8)
        ax3.set_xlabel('-log₁₀(p-value)', fontweight='bold', fontsize=12)
        ax3.set_title('Statistical Significance (Higher = More Significant)', 
                     fontsize=12, fontweight='bold')
        ax3.legend(fontsize=9)
        ax3.grid(True, alpha=0.3, axis='x')
        
        # Add p-value labels
        for i, (idx, row) in enumerate(sig_results_plot.iterrows()):
            ax3.text(-np.log10(row['p_value']), i, f"  p={row['p_value']:.3f}", 
                    va='center', fontsize=8, fontweight='bold')
        
        # Plot 4: Distribution comparison for top result
        if len(significant_metrics) >= 1:
            ax4 = fig.add_subplot(gs[2, 0])
            
            metric_col = test_metrics.get(most_sig['metric'], most_sig['metric'])
            
            stem_vals = df[df['major_category'] == 'STEM'][metric_col].dropna()
            
            # Determine comparison group based on most significant result
            if 'Psychology' in most_sig['comparison']:
                other_vals = df[df['major_category'] == 'Psychology'][metric_col].dropna()
                other_label = 'Psychology'
            elif 'Others' in most_sig['comparison']:
                other_vals = df[df['major_category'] == 'Others'][metric_col].dropna()
                other_label = 'Others'
            else:
                other_vals = df[df['major_category'] != 'STEM'][metric_col].dropna()
                other_label = 'Non-STEM'
            
            # Box plots
            bp = ax4.boxplot([stem_vals, other_vals], 
                            labels=['STEM', other_label],
                            patch_artist=True, widths=0.6)
            
            bp['boxes'][0].set_facecolor('#ff9999')
            bp['boxes'][1].set_facecolor('#66b3ff')
            
            for element in ['boxes', 'whiskers', 'fliers', 'means', 'medians', 'caps']:
                plt.setp(bp[element], linewidth=2)
            
            ax4.set_ylabel('Score', fontweight='bold', fontsize=12)
            ax4.set_title(f'Distribution Comparison: {most_sig["metric"]}', 
                         fontsize=12, fontweight='bold')
            ax4.grid(True, alpha=0.3, axis='y')
            
            # Add statistical info
            info_text = f"STEM: μ={stem_vals.mean():.2f}, σ={stem_vals.std():.2f}\n"
            info_text += f"{other_label}: μ={other_vals.mean():.2f}, σ={other_vals.std():.2f}\n"
            info_text += f"Difference: {most_sig['difference']:.2f}\n"
            info_text += f"Cohen's d: {most_sig['cohens_d']:.2f}\n"
            info_text += f"p = {most_sig['p_value']:.4f}"
            
            ax4.text(0.98, 0.98, info_text, transform=ax4.transAxes, 
                    fontsize=10, verticalalignment='top', horizontalalignment='right',
                    bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7, 
                             edgecolor='black', linewidth=2))
        
        # Plot 5: Summary table
        ax5 = fig.add_subplot(gs[2, 1])
        ax5.axis('off')
        
        # Create summary table
        table_data = []
        table_data.append(['Metric', 'Comparison', 'STEM\nMean', 'Other\nMean', 
                          'Diff', "Cohen's\nd", 'p-value'])
        
        for _, row in sig_results.iterrows():
            comp_short = row['comparison'].replace('STEM vs ', '')
            metric_short = row['metric'][:15] + '...' if len(row['metric']) > 15 else row['metric']
            table_data.append([
                metric_short,
                comp_short,
                f"{row['stem_mean']:.2f}",
                f"{row['other_mean']:.2f}",
                f"{row['difference']:+.2f}",
                f"{row['cohens_d']:.2f}",
                f"{row['p_value']:.3f}"
            ])
        
        table = ax5.table(cellText=table_data, cellLoc='center', loc='center',
                         colWidths=[0.20, 0.15, 0.10, 0.10, 0.10, 0.12, 0.10])
        table.auto_set_font_size(False)
        table.set_fontsize(8)
        table.scale(1, 2)
        
        # Style header row
        for i in range(7):
            cell = table[(0, i)]
            cell.set_facecolor('#4472C4')
            cell.set_text_props(weight='bold', color='white')
        
        # Color rows by significance
        for i in range(1, len(table_data)):
            p_val = float(table_data[i][6])
            color = '#d4edda' if p_val < 0.01 else '#fff3cd'
            for j in range(7):
                table[(i, j)].set_facecolor(color)
        
        ax5.set_title('Summary of Significant Differences', fontsize=12, fontweight='bold', pad=20)
        
        plt.savefig('plot8_ttest_significant_results.png', dpi=300, bbox_inches='tight')
        print("✓ Saved: plot8_ttest_significant_results.png")
        plt.close()
    else:
        print("No significant t-test results to visualize.")
        
except FileNotFoundError:
    print("T-test results file not found. Run analysis.py first.")
except Exception as e:
    print(f"Error creating t-test visualization: {e}")

print("\n" + "="*80)
print("ALL VISUALIZATIONS COMPLETED SUCCESSFULLY!")
print("="*80)
