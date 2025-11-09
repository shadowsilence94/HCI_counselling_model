# Research Data Collection Guide

## Overview
This guide explains the data collection features added to support your HCI research on LLM-assisted peer counselling sessions.

## Research Questions Addressed

**RQ1**: How can the use of an LLM help peer to peer counselling sessions perform better in terms of Therapeutic Alliance?

**RQ2**: How will an LLM workflow help the peers counsel better?

**RQ3**: How does the use of an LLM throughout the counselling session increase the quality of the therapy?

## Data Collection Methods

### 1. Quantitative Survey Data

#### Working Alliance Inventory (WAI-SR) Measures
- **Pre-session expectations** (1-7 Likert scale):
  - Therapeutic alliance expectation
  - Counselor trust expectation  
  - Goal agreement expectation

- **Post-session actual** (1-7 Likert scale):
  - Therapeutic alliance actual
  - Counselor trust actual
  - Goal agreement actual
  - Bond quality

#### Session Rating Scale (SRS) Measures
- **Baseline** (1-10 scale):
  - Relationship quality baseline
  - Goals/topics baseline
  - Approach/method baseline
  - Overall baseline

- **Post-session** (1-10 scale):
  - Relationship quality post
  - Goals/topics post
  - Approach/method post
  - Overall post

#### Counselor Self-Efficacy Scale (Custom Likert 1-5)
- **Pre-session confidence**:
  - Counseling confidence
  - Communication confidence
  - Empathy confidence

- **Post-session confidence**:
  - Counseling confidence post
  - Communication confidence post
  - Empathy confidence post
  - AI helpfulness rating

#### Cognitive Load (NASA-TLX Style, 1-10 scale)
- **Pre-session expectations**:
  - Mental demand expectation
  - Effort expectation

- **Post-session actual**:
  - Mental demand actual
  - Temporal demand
  - Performance satisfaction
  - Effort actual
  - Frustration level

#### LLM-Specific Evaluation (1-5 Likert)
- AI response quality
- AI empathy perception
- AI understanding
- Workflow effectiveness

### 2. Behavioral Trace Data

#### Linguistic Empathy Markers (Automated Analysis)
- **Reflective statements**: "I understand that...", "It sounds like...", "What I'm hearing is..."
- **Open-ended questions**: "How do you...", "What is...", "Can you tell me..."
- **Validation phrases**: "That makes sense", "Your feelings are valid", "It's normal to feel..."

#### Metrics Calculated:
- Total empathy markers per session
- Empathy markers per therapist response
- Individual counts for each marker type

## CSV Export Features

### 1. All Sessions Export (`/export/csv/all-sessions`)
Comprehensive dataset for JASP statistical analysis including:
- Session metadata and duration
- All survey responses (pre/post)
- Calculated change scores
- Behavioral trace data
- Condition assignments

### 2. Individual Session Export (`/export/csv/session/{id}`)
Message-level analysis including:
- Timestamp and role for each message
- Empathy marker analysis per message
- Rating data
- Word counts and response times

## Statistical Analysis Setup

### Recommended JASP Analysis

#### 1. One-way Repeated Measures ANOVA
**Dependent Variables**:
- Therapeutic Alliance scores (WAI-SR)
- Session Rating Scale scores (SRS)
- Self-Efficacy scores
- Cognitive Load scores
- Empathy Marker frequencies

**Independent Variable**: Condition (Control vs Co-pilot vs Workflow)

#### 2. Post-hoc Tests
If ANOVA is significant (p < .05):
- Bonferroni-corrected paired-samples t-tests
- Compare all condition pairs

#### 3. Change Score Analysis
Use calculated change scores (post - pre) for:
- Therapeutic alliance improvement
- Self-efficacy improvement
- Cognitive load reduction

## Data Quality Measures

### Inclusion Criteria
- Sessions with status = 'completed'
- Both pre and post surveys completed
- Minimum session duration (configurable)

### Data Validation
- All Likert scales properly bounded
- Missing data handling (empty strings in CSV)
- Participant ID anonymization (P001, P002, etc.)

## Usage Instructions

### 1. Data Collection
1. Participants complete pre-session survey
2. Conduct counselling session with assigned condition
3. Participants complete post-session survey
4. System automatically calculates behavioral metrics

### 2. Data Export
1. **For JASP Analysis**: Click "📈 Export All Data" button
2. **For Individual Review**: Click "📊 Export CSV" for specific sessions
3. Import CSV files directly into JASP

### 3. JASP Analysis Steps
1. Import the all-sessions CSV file
2. Set up repeated measures ANOVA with conditions as factor
3. Add dependent variables (alliance scores, SRS scores, etc.)
4. Run analysis with Bonferroni post-hoc corrections
5. Generate descriptive statistics and effect sizes

## Research Conditions

### Condition Assignment
Automatically determined by settings combination:
- **Control**: Basic cognitive empathy, formal tone
- **Co-pilot**: Emotional empathy with AI assistance
- **Workflow**: Structured questionnaire approach with AI

### Randomization
Implement counterbalancing across participants for:
- Condition order (if within-subjects)
- Empathy model assignment
- Topic/scenario assignment

## Data Privacy & Ethics

### Anonymization
- Participant IDs generated automatically (P001, P002...)
- No personal information in exports
- Session content can be anonymized if needed

### Storage
- Current: In-memory (development)
- Production: Implement secure database storage
- Backup: Regular exports recommended

## Troubleshooting

### Common Issues
1. **Missing survey data**: Ensure both pre/post surveys completed
2. **Empty CSV**: Check session status = 'completed'
3. **JASP import errors**: Verify CSV format and encoding

### Data Validation
- Check for outliers in Likert scale responses
- Verify session duration reasonableness
- Confirm empathy marker counts align with session length

## Contact
For technical issues or research methodology questions, contact the Only Human research team.
