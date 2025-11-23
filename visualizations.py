import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr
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

dept_cols = [
    'comfortable_approaching_department',
    'department_reputation_among_peers',
    'positive_impression_of_department',
    'department_organized_responsive',
    'department_cares_about_students',
    'department_inclusive',
    'know_where_to_seek_help'
]
df['dept_satisfaction_composite'] = df[dept_cols].mean(axis=1)

# ============================================================================
# VISUALIZATION 1: Demographics Overview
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

# Top majors
top_majors = df['major'].value_counts().head(8)
axes[0, 1].barh(range(len(top_majors)), top_majors.values, color='lightcoral', edgecolor='black')
axes[0, 1].set_yticks(range(len(top_majors)))
axes[0, 1].set_yticklabels(top_majors.index, fontsize=9)
axes[0, 1].set_xlabel('Number of Students', fontweight='bold')
axes[0, 1].set_title('Top 8 Majors')
axes[0, 1].invert_yaxis()
for i, v in enumerate(top_majors.values):
    axes[0, 1].text(v + 0.1, i, str(v), va='center', fontweight='bold')

# First stats class
first_class = df['first_stats_class'].value_counts()
colors_pie = ['#ff9999', '#66b3ff']
axes[1, 0].pie(first_class.values, labels=['First Time', 'Repeat'], autopct='%1.1f%%',
               colors=colors_pie, startangle=90, textprops={'fontweight': 'bold'})
axes[1, 0].set_title('First Statistics Class?')

# Psychology vs Others
psych_count = df['major'].str.contains('Psychology', case=False, na=False).sum()
other_count = len(df) - psych_count
axes[1, 1].pie([psych_count, other_count], labels=['Psychology', 'Other Majors'],
               autopct='%1.1f%%', colors=['#99ff99', '#ffcc99'], startangle=90,
               textprops={'fontweight': 'bold'})
axes[1, 1].set_title('Psychology Major Distribution')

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

# Anxiety by year
anxiety_by_year = df.groupby('year')['stats_anxiety_level'].agg(['mean', 'std', 'count'])
axes[0, 1].errorbar(anxiety_by_year.index, anxiety_by_year['mean'], 
                    yerr=anxiety_by_year['std'], marker='s', markersize=10,
                    linewidth=2, capsize=5, color='crimson')
axes[0, 1].set_xlabel('Year', fontweight='bold')
axes[0, 1].set_ylabel('Mean Anxiety Level', fontweight='bold')
axes[0, 1].set_title('Anxiety Level by Year')
axes[0, 1].set_xticks([1, 2, 3, 4])
axes[0, 1].set_xticklabels(['Year 1', 'Year 2', 'Year 3', 'Year 4'])
axes[0, 1].axhline(y=3, color='gray', linestyle='--', alpha=0.5)
axes[0, 1].grid(True, alpha=0.3)

# Anxiety vs Confidence (IMPORTANT CORRELATION)
axes[1, 0].scatter(df['stats_anxiety_level'], df['confidence_composite'],
                   alpha=0.6, s=100, color='darkred', edgecolors='black', linewidth=0.5)
axes[1, 0].set_xlabel('Anxiety Level', fontweight='bold')
axes[1, 0].set_ylabel('Confidence Composite Score', fontweight='bold')
axes[1, 0].set_title('Anxiety vs Confidence (Inverse Relationship)')
# Add correlation
valid_data = df[['stats_anxiety_level', 'confidence_composite']].dropna()
r, p = pearsonr(valid_data['stats_anxiety_level'], valid_data['confidence_composite'])
axes[1, 0].text(0.05, 0.95, f'r = {r:.3f}\np = {p:.4f}\n(Significant!)', 
                transform=axes[1, 0].transAxes, fontsize=11, fontweight='bold',
                verticalalignment='top', bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
# Add trend line
z = np.polyfit(valid_data['stats_anxiety_level'], valid_data['confidence_composite'], 1)
p_line = np.poly1d(z)
x_line = np.linspace(valid_data['stats_anxiety_level'].min(), 
                     valid_data['stats_anxiety_level'].max(), 100)
axes[1, 0].plot(x_line, p_line(x_line), "r--", linewidth=2, alpha=0.8)

# Difficulty perception
difficulty_dist = df['stats_difficulty_vs_other_courses'].value_counts().sort_index()
axes[1, 1].bar(difficulty_dist.index, difficulty_dist.values, 
               color='lightblue', edgecolor='black', linewidth=1.5)
axes[1, 1].set_xlabel('Difficulty vs Other Courses', fontweight='bold')
axes[1, 1].set_ylabel('Number of Students', fontweight='bold')
axes[1, 1].set_title('Perceived Difficulty vs Other Courses')
axes[1, 1].set_xticks([1, 2, 3, 4, 5])
axes[1, 1].set_xticklabels(['1\n(Easier)', '2', '3\n(Similar)', '4', '5\n(Harder)'])
for i, v in enumerate(difficulty_dist.values):
    axes[1, 1].text(difficulty_dist.index[i], v + 0.3, str(v), ha='center', 
                    fontweight='bold', fontsize=11)

plt.tight_layout()
plt.savefig('plot3_anxiety_difficulty.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plot3_anxiety_difficulty.png")
plt.close()

# ============================================================================
# VISUALIZATION 4: Confidence and Competence
# ============================================================================
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Student Confidence and Competence', fontsize=16, fontweight='bold')

# Individual confidence metrics
conf_means = [df[col].mean() for col in confidence_cols]
conf_labels = ['Understanding\nNew Stats', 'Interpreting\nVisualizations', 
               'Math\nNotation', 'Explaining\nStats',
               'Identifying\nMisleading Stats', 'Evaluating\nSample Size',
               'Correlation vs\nCausation']

x_pos = np.arange(len(conf_labels))
colors_conf = plt.cm.viridis(np.linspace(0.3, 0.9, len(conf_labels)))
bars = axes[0, 0].bar(x_pos, conf_means, color=colors_conf, edgecolor='black', alpha=0.8)
axes[0, 0].set_ylabel('Mean Score (1-5)', fontweight='bold')
axes[0, 0].set_title('Confidence Metrics Breakdown')
axes[0, 0].set_xticks(x_pos)
axes[0, 0].set_xticklabels(conf_labels, fontsize=8, rotation=45, ha='right')
axes[0, 0].set_ylim(0, 5.5)
axes[0, 0].axhline(y=3, color='r', linestyle='--', alpha=0.5)
for i, (bar, val) in enumerate(zip(bars, conf_means)):
    axes[0, 0].text(bar.get_x() + bar.get_width()/2, val + 0.1, 
                    f'{val:.2f}', ha='center', fontsize=9, fontweight='bold')

# Confidence distribution (composite)
axes[0, 1].hist(df['confidence_composite'], bins=15, color='teal', 
                edgecolor='black', alpha=0.7)
axes[0, 1].set_xlabel('Confidence Composite Score', fontweight='bold')
axes[0, 1].set_ylabel('Number of Students', fontweight='bold')
axes[0, 1].set_title('Distribution of Overall Confidence')
axes[0, 1].axvline(df['confidence_composite'].mean(), color='red', 
                   linestyle='--', linewidth=2, label=f'Mean: {df["confidence_composite"].mean():.2f}')
axes[0, 1].legend()

# Confidence by year
conf_by_year = df.groupby('year')['confidence_composite'].agg(['mean', 'std'])
axes[1, 0].bar(conf_by_year.index, conf_by_year['mean'], 
               yerr=conf_by_year['std'], capsize=5,
               color=['#e8f4f8', '#b3d9e6', '#7eb8d4', '#4a97c2'],
               edgecolor='black', linewidth=1.5)
axes[1, 0].set_xlabel('Year', fontweight='bold')
axes[1, 0].set_ylabel('Mean Confidence Score', fontweight='bold')
axes[1, 0].set_title('Confidence by Year')
axes[1, 0].set_xticks([1, 2, 3, 4])
axes[1, 0].set_xticklabels(['Year 1', 'Year 2', 'Year 3', 'Year 4'])
axes[1, 0].set_ylim(0, 5)

# Psychology vs Others - Confidence comparison
psych_students = df[df['major'].str.contains('Psychology', case=False, na=False)]
other_students = df[~df['major'].str.contains('Psychology', case=False, na=False)]

data_conf = [psych_students['confidence_composite'].dropna(), 
             other_students['confidence_composite'].dropna()]
bp = axes[1, 1].boxplot(data_conf, labels=['Psychology', 'Other Majors'],
                        patch_artist=True, widths=0.6)
for patch, color in zip(bp['boxes'], ['#ffb3ba', '#baffc9']):
    patch.set_facecolor(color)
    patch.set_edgecolor('black')
    patch.set_linewidth(1.5)
for element in ['whiskers', 'fliers', 'means', 'medians', 'caps']:
    plt.setp(bp[element], color='black', linewidth=1.5)
axes[1, 1].set_ylabel('Confidence Composite Score', fontweight='bold')
axes[1, 1].set_title('Confidence: Psychology vs Other Majors')
axes[1, 1].grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('plot4_confidence.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plot4_confidence.png")
plt.close()

# ============================================================================
# VISUALIZATION 5: Department Satisfaction
# ============================================================================
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Department Satisfaction and Support', fontsize=16, fontweight='bold')

# Department metrics
dept_means = [df[col].mean() for col in dept_cols]
dept_labels = ['Comfortable\nApproaching', 'Reputation', 'Positive\nImpression',
               'Organized &\nResponsive', 'Cares About\nStudents', 
               'Inclusive', 'Know Where\nto Seek Help']

x_pos = np.arange(len(dept_labels))
colors_dept = plt.cm.RdYlGn(np.linspace(0.3, 0.9, len(dept_labels)))
bars = axes[0, 0].barh(x_pos, dept_means, color=colors_dept, edgecolor='black', alpha=0.8)
axes[0, 0].set_xlabel('Mean Score (1-5)', fontweight='bold')
axes[0, 0].set_title('Department Satisfaction Metrics')
axes[0, 0].set_yticks(x_pos)
axes[0, 0].set_yticklabels(dept_labels, fontsize=9)
axes[0, 0].set_xlim(0, 5.5)
axes[0, 0].axvline(x=3, color='r', linestyle='--', alpha=0.5)
axes[0, 0].invert_yaxis()
for i, (bar, val) in enumerate(zip(bars, dept_means)):
    axes[0, 0].text(val + 0.1, bar.get_y() + bar.get_height()/2, 
                    f'{val:.2f}', va='center', fontsize=9, fontweight='bold')

# Communication with department
comm_dist = df['communicated_with_department'].value_counts().sort_index()
axes[0, 1].bar(comm_dist.index, comm_dist.values, color='mediumpurple', 
               edgecolor='black', linewidth=1.5)
axes[0, 1].set_xlabel('Communication Level', fontweight='bold')
axes[0, 1].set_ylabel('Number of Students', fontweight='bold')
axes[0, 1].set_title('Frequency of Department Communication')
axes[0, 1].set_xticks([1, 2, 3, 4, 5])
for i, v in enumerate(comm_dist.values):
    axes[0, 1].text(comm_dist.index[i], v + 0.5, str(v), ha='center', 
                    fontweight='bold', fontsize=11)

# Department satisfaction distribution
axes[1, 0].hist(df['dept_satisfaction_composite'], bins=12, color='coral', 
                edgecolor='black', alpha=0.7)
axes[1, 0].set_xlabel('Department Satisfaction Composite', fontweight='bold')
axes[1, 0].set_ylabel('Number of Students', fontweight='bold')
axes[1, 0].set_title('Overall Department Satisfaction Distribution')
axes[1, 0].axvline(df['dept_satisfaction_composite'].mean(), color='darkred', 
                   linestyle='--', linewidth=2, 
                   label=f'Mean: {df["dept_satisfaction_composite"].mean():.2f}')
axes[1, 0].legend()

# Satisfaction by year
sat_by_year = df.groupby('year')['dept_satisfaction_composite'].agg(['mean', 'std'])
axes[1, 1].plot(sat_by_year.index, sat_by_year['mean'], marker='D', 
                markersize=12, linewidth=3, color='darkgreen')
axes[1, 1].fill_between(sat_by_year.index, 
                        sat_by_year['mean'] - sat_by_year['std'],
                        sat_by_year['mean'] + sat_by_year['std'],
                        alpha=0.3, color='green')
axes[1, 1].set_xlabel('Year', fontweight='bold')
axes[1, 1].set_ylabel('Mean Satisfaction Score', fontweight='bold')
axes[1, 1].set_title('Department Satisfaction by Year')
axes[1, 1].set_xticks([1, 2, 3, 4])
axes[1, 1].set_xticklabels(['Year 1', 'Year 2', 'Year 3', 'Year 4'])
axes[1, 1].grid(True, alpha=0.3)
axes[1, 1].set_ylim(2.5, 4.5)

plt.tight_layout()
plt.savefig('plot5_department_satisfaction.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plot5_department_satisfaction.png")
plt.close()

# ============================================================================
# VISUALIZATION 6: Correlation Heatmap
# ============================================================================
fig, ax = plt.subplots(figsize=(14, 10))

key_variables = [
    'interest_in_statistics',
    'enjoyment_of_learning_stats',
    'stats_usefulness_future_career',
    'stats_anxiety_level',
    'stats_difficulty_vs_other_courses',
    'confidence_composite',
    'dept_satisfaction_composite',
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
          'Difficulty', 'Confidence', 'Dept Satisfaction', 
          'Daily Relevance', 'Importance']
ax.set_xticklabels(labels, rotation=45, ha='right', fontsize=10)
ax.set_yticklabels(labels, rotation=0, fontsize=10)
ax.set_title('Correlation Matrix of Key Variables', fontsize=16, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig('plot6_correlation_heatmap.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plot6_correlation_heatmap.png")
plt.close()

print("\n" + "="*80)
print("ALL VISUALIZATIONS COMPLETED SUCCESSFULLY!")
print("="*80)

