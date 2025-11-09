# JASP Statistical Analysis Guide

## Overview
This guide provides step-by-step instructions for analyzing your HCI research data in JASP software.

## Data Preparation

### 1. Export Data
1. Complete all counselling sessions with participants
2. Click "📈 Export All Data" button in the application
3. Save the CSV file (e.g., `hci_research_data_20251109_192138.csv`)

### 2. JASP Import
1. Open JASP software
2. File → Open → Select your CSV file
3. Verify data types are correctly detected

## Primary Analyses

### Analysis 1: Therapeutic Alliance (RQ1)

#### Dependent Variables:
- `therapeutic_alliance_actual` (WAI-SR post-session)
- `alliance_change` (improvement score)
- `bond_quality` (relationship quality)

#### Steps in JASP:
1. **Descriptives**:
   - Analyses → Descriptives → Descriptive Statistics
   - Move alliance variables to "Variables" box
   - Check: Mean, Std. deviation, Minimum, Maximum
   - Split by: `condition`

2. **One-Way ANOVA**:
   - Analyses → ANOVA → ANOVA
   - Dependent Variable: `therapeutic_alliance_actual`
   - Fixed Factors: `condition`
   - Post Hoc Tests: Check "Bonferroni"
   - Options: Check "Descriptive statistics", "Effect size estimates"

3. **Repeated Measures** (if within-subjects):
   - Analyses → ANOVA → Repeated Measures ANOVA
   - Within-Subject Factors: Add "Time" (2 levels: pre, post)
   - Between-Subject Factors: `condition`
   - Dependent Variables: `therapeutic_alliance_expectation`, `therapeutic_alliance_actual`

### Analysis 2: Counselor Performance (RQ2)

#### Dependent Variables:
- `counseling_confidence_change`
- `communication_confidence_change`
- `empathy_confidence_change`
- `total_empathy_markers`
- `empathy_markers_per_response`

#### Steps in JASP:
1. **Self-Efficacy Analysis**:
   - One-Way ANOVA for each confidence change score
   - Dependent: `counseling_confidence_change`
   - Factor: `condition`
   - Post Hoc: Bonferroni corrections

2. **Behavioral Measures**:
   - ANOVA for `total_empathy_markers`
   - ANOVA for `empathy_markers_per_response`
   - Correlation analysis between confidence and empathy markers

### Analysis 3: Therapy Quality (RQ3)

#### Dependent Variables:
- `overall_change` (SRS overall improvement)
- `avg_rating` (session ratings)
- `ai_response_quality`
- `workflow_effectiveness`
- `cognitive_load_composite`

#### Steps in JASP:
1. **Session Quality ANOVA**:
   - Dependent: `overall_change`
   - Factor: `condition`
   - Include covariates: `session_duration_minutes`, `total_messages`

2. **AI-Specific Measures**:
   - Compare `ai_response_quality` across conditions
   - Analyze `workflow_effectiveness` ratings
   - Test cognitive load differences

## Advanced Analyses

### 1. Mediation Analysis
Test if empathy markers mediate the relationship between condition and therapeutic alliance:
- Analyses → Regression → Mediation Analysis
- X (Predictor): `condition` (dummy coded)
- M (Mediator): `total_empathy_markers`
- Y (Outcome): `therapeutic_alliance_actual`

### 2. Correlation Matrix
Explore relationships between all key variables:
- Analyses → Regression → Correlation Matrix
- Include all continuous DVs
- Check: Pearson correlations, significance flags

### 3. Multiple Regression
Predict therapeutic alliance from multiple factors:
- Analyses → Regression → Linear Regression
- Dependent: `therapeutic_alliance_actual`
- Covariates: `empathy_markers_per_response`, `session_duration_minutes`, `avg_rating`
- Factors: `condition`, `empathy_model`

## Effect Size Interpretation

### Cohen's d Guidelines:
- Small effect: d = 0.2
- Medium effect: d = 0.5  
- Large effect: d = 0.8

### Eta-squared (η²) Guidelines:
- Small effect: η² = 0.01
- Medium effect: η² = 0.06
- Large effect: η² = 0.14

## Sample JASP Output Interpretation

### Example ANOVA Results:
```
Therapeutic Alliance by Condition
F(2, 87) = 8.45, p < .001, η² = .163

Post-hoc comparisons (Bonferroni corrected):
- Control vs Co-pilot: p = .002, d = 0.67
- Control vs Workflow: p = .012, d = 0.54  
- Co-pilot vs Workflow: p = .456, d = 0.13
```

**Interpretation**: Significant main effect of condition on therapeutic alliance. Both AI conditions (Co-pilot and Workflow) showed significantly higher alliance scores than Control, with medium to large effect sizes.

## Data Quality Checks

### 1. Assumptions Testing
- **Normality**: Analyses → Descriptives → Check Q-Q plots
- **Homogeneity**: Levene's test in ANOVA options
- **Sphericity**: Mauchly's test for repeated measures

### 2. Outlier Detection
- **Descriptives**: Check for values > 3 SD from mean
- **Box plots**: Visual inspection in Descriptives
- **Cook's distance**: In regression diagnostics

### 3. Missing Data
- **Pattern analysis**: Check if missing data is random
- **Listwise deletion**: Default JASP handling
- **Multiple imputation**: If needed for large missing data

## Reporting Results

### APA Style Example:
"A one-way ANOVA revealed a significant effect of condition on therapeutic alliance scores, F(2, 87) = 8.45, p < .001, η² = .163. Post-hoc comparisons using Bonferroni correction indicated that both the Co-pilot condition (M = 5.67, SD = 0.89) and Workflow condition (M = 5.43, SD = 0.76) resulted in significantly higher therapeutic alliance scores than the Control condition (M = 4.89, SD = 0.82), p = .002 and p = .012, respectively. No significant difference was found between the two AI-assisted conditions, p = .456."

## Visualization in JASP

### 1. Descriptive Plots
- Analyses → Descriptives → Check "Distribution plots"
- Create box plots split by condition
- Add confidence intervals

### 2. ANOVA Plots  
- In ANOVA options, check "Descriptive plots"
- Add error bars (confidence intervals)
- Split plots by condition

### 3. Correlation Plots
- In Correlation Matrix, check "Correlation plot"
- Visualize correlation matrix as heatmap

## Power Analysis

### Post-hoc Power Calculation:
- Use observed effect sizes to calculate achieved power
- Analyses → Frequencies → Log-Linear Regression → Power
- Input: Effect size, alpha level (0.05), sample size

### Sample Size for Future Studies:
- Use G*Power software for prospective power analysis
- Input: Expected effect size, desired power (0.80), alpha (0.05)

## Troubleshooting

### Common JASP Issues:
1. **Import errors**: Check CSV encoding (UTF-8)
2. **Missing factor levels**: Verify condition coding
3. **Assumption violations**: Consider non-parametric alternatives
4. **Convergence issues**: Check for multicollinearity

### Alternative Analyses:
- **Non-parametric**: Kruskal-Wallis test for non-normal data
- **Robust methods**: Use bootstrapping options
- **Bayesian**: Switch to Bayesian ANOVA for uncertainty quantification

## Next Steps

1. **Replication**: Plan follow-up studies with larger samples
2. **Qualitative analysis**: Analyze open-ended feedback
3. **Longitudinal**: Track changes over multiple sessions
4. **Machine learning**: Predict outcomes from behavioral traces
