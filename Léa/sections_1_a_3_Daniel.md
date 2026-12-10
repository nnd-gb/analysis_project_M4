# Scientific report — Sections 1 to 3 — Daniel

## 1. Definition of the Study Framework

### 1.1 Description of the study population

The target population is the population of Efrei students concerned by the semester covered by the questionnaire. The questionnaire is anonymous and the observation unit is one student. Participation was voluntary.

| Element | Description |
|---|---|
| Responses received | 37 |
| Eligibility rule | Only respondents with Q2 = “Yes” (semester completed at Efrei) are retained |
| Students retained for the study | 32 (5 responses excluded because Q2 ≠ “Yes”) |
| Team structure (Q1) | 8 teams; sizes 4, 5, 4, 4, 4, 5, 4, 2 (total 32) |

### 1.2 Description of the collected variables (type, role, measurement method)

The complete questionnaire contains the following variables. No variable is omitted from this inventory.

| Code | Question / variable | Type | Role | Measurement method |
|---|---|---|---|---|
| Q1 | Which team do you belong to? | Qualitative nominal, 8 categories | Identification and team aggregation | Single choice: Team 1 to Team 8. |
| Q2 | Did you complete the semester covered by the survey at Efrei? | Qualitative binary | Eligibility filter | Single choice: Yes / No. |
| Q3 | How nervous or anxious do you usually feel when sitting an exam? | Qualitative ordinal, 4 levels | Explanatory | Single choice ordered from “Not at all” to “Very much”. |
| Q4 | Hours spent on paid work in a typical week | Quantitative discrete | Explanatory | Numeric entry in hours per week; 0 means no paid work. |
| Q5 | Hours of AI use for school per day | Quantitative discrete | Explanatory | Numeric entry in hours per day, from 0 to 24. |
| Q6 | Can you imagine studying without AI? | Qualitative binary | Explanatory | Single choice: Yes / No. |
| Q7 | One-way trip from home to Efrei | Qualitative ordinal, 5 classes | Explanatory | Single choice using ordered travel-time classes. |
| Q8 | Hours of physical activity or sport per week | Qualitative ordinal, 4 classes | Explanatory | Single choice using ordered hour classes. |
| Q9 | Number of caffeinated drinks in a typical week | Qualitative ordinal, 5 classes | Explanatory | Single choice using ordered count classes. |
| Q10 | Distribution of study time between alone and with other students | Qualitative ordinal | Explanatory | Single choice from “Always alone” to “About half alone, half with other students”. |
| Q11 | Average actual sleep per night during the 7 days before the numerical exam | Qualitative ordinal, 5 classes | Explanatory | Single choice using ordered sleep-hour classes. |
| Q12 | Days per week reviewing course material outside class | Qualitative ordinal | Explanatory | Single choice using ordered day-frequency classes. |
| Q13 | Non-academic screen time per day | Quantitative continuous | Explanatory | Numeric entry in hours per day; decimals are allowed. |
| Q14 | Quiet and dedicated study space at home | Qualitative binary | Explanatory | Single choice: Yes / No. |
| Q15 | Previous Mathematics examination papers completed in full | Quantitative discrete | Explanatory | Numeric integer entry, including 0. |
| Q16 | Frequency of independent Mathematics study | Qualitative ordinal, 5 options | Explanatory | Single choice ordered from studying only before exams to studying four or more times per week. |
| Q17 | Most common place for exam review or homework | Qualitative nominal, 4 options | Explanatory | Single choice: study-place categories. |
| Q18 | How far in advance revision usually starts | Qualitative ordinal, 4 classes | Explanatory | Single choice using ordered time-before-exam classes. |
| Q19 | Average grade for the Probability and Statistics quizzes | Quantitative continuous | Response / performance | Numeric self-reported grade on a scale from 0 to 20. |

### 1.3 Discussion of potential biases related to the survey

| Bias / limitation | Consequence |
|---|---|
| Voluntary sample (selection bias) | The respondents may differ from the full student population. |
| Self-reported variables | Memory, rounding and social-desirability effects may affect work, AI use, screen time, sleep and grades. |
| Self-reported grade (Q19) | The quiz average is not provided by the administration and cannot be verified. |
| Small sample size | With 32 eligible students, statistical power is limited and small real effects may go undetected. |
| Observational design | An association cannot be interpreted as a causal effect; reverse causality and unmeasured confounders remain possible. |
| Cross-sectional measurement | The survey covers a limited period and does not establish temporal order. |

## 2. Statistical Formulation of the Problem

### 2.1 Importance of formulating the questions in statistical terms

A vague question such as “does the study environment influence grades?” does not define what is being estimated or how uncertainty should be controlled. A statistical formulation identifies the population parameter, states a null hypothesis and an alternative hypothesis, fixes the first-kind error risk, and specifies the decision rule. This prevents a visual difference in a small sample from being presented as a general or causal conclusion.

All formal inference is conducted at the first-kind error risk \(\alpha = 5\%\), corresponding to 95% confidence intervals. A non-rejection of a null hypothesis does not prove that the null is true; it means that the sample does not provide enough evidence against it under the chosen procedure.

### 2.2 Definition of the parameters of interest

| Symbol | Parameter | Interpretation | Required data |
|---|---|---|---|
| \(\mu\) | Population mean of Q19 | Average Probability and Statistics quiz grade in the target population | Individual Q19 values |
| \(p_6\) | Population proportion answering “No” to Q6 | Proportion unable to imagine studying without AI | Individual Q6 values |
| \(p_{14}\) | Population proportion answering “Yes” to Q14 | Proportion with a quiet dedicated study space | Individual Q14 values |
| \(\mu_{14,Yes}\) | Mean Q19 among Q14 = Yes students | Average quiz grade for students reporting a quiet space | Individual Q14 and Q19 values |
| \(\mu_{14,No}\) | Mean Q19 among Q14 = No students | Average quiz grade for students not reporting a quiet space | Individual Q14 and Q19 values |
| \(\boldsymbol{m}_k\) | Mean vector for team \(k\) | Average Q4, Q5, Q13, Q15 and Q19 profile of team \(k\) | Team-level means (one row per team) |

### 2.3 Formulation of the statistical hypotheses

**Formal hypothesis tests**

| Research question | Null hypothesis \(H_0\) | Alternative hypothesis \(H_1\) | Decision rule |
|---|---|---|---|
| Is the mean Q19 different from the reference 10/20? | \(\mu = 10\) | \(\mu \neq 10\) | Two-sided Student procedure at \(\alpha = 5\%\): reject or do not reject \(H_0\). |
| Is the Q6 “No” proportion different from 50%? | \(p_6 = 0.50\) | \(p_6 \neq 0.50\) | Two-sided proportion procedure at \(\alpha = 5\%\): reject or do not reject \(H_0\). |

**Descriptive and exploratory questions (no formal hypothesis test)**

| Research question | Formulation | Approach |
|---|---|---|
| Does Q14 define a valid formal comparison in the current sample? | No formal causal claim is made | Descriptive comparison only: report frequencies and group summaries; do not claim an effect. |
| Do team profiles differ? | No inferential null hypothesis is tested | Exploratory description of positions, distances and variable contributions. |
| Are team means robust to one extreme student? | Sensitivity question, not a population test | Recalculate each team mean after removing its most extreme individual. |

## 3. Methodological Choices

### 3.1 Choice of inference tools (estimation, confidence intervals, hypothesis tests)

| Objective | Retained tool | Mathematical object |
|---|---|---|
| Estimate the global Q19 mean | Point estimate and 95% Student confidence interval | \(\bar{x} \pm t_{n-1;0.975}\, s/\sqrt{n}\) |
| Test \(\mu = 10\) | Two-sided Student conformity test | \(t=(\bar{x}-10)/(s/\sqrt{n})\) |
| Estimate the Q6 “No” proportion | Point estimate and normal 95% confidence interval | \(\hat p \pm 1.96\sqrt{\hat p(1-\hat p)/n}\) |
| Test \(p_6 = 0.50\) | Two-sided \(z\) test for a proportion | \(z=(\hat p-p_0)/\sqrt{p_0(1-p_0)/n}\) |
| Describe the variables | Mean, standard deviation, frequencies, proportions | Sample estimates (report the sample size and the measurement scale) |
| Describe Q14 | Frequencies, proportion and group summaries for Q19 | Group counts, means and standard deviations |
| Compare team profiles without reducing | Centred ACP | Covariance matrix \(\Sigma\) |
| Compare team profiles with equalized scales | Centred-reduced ACP | Correlation matrix \(R\) |
| Compare average team profiles | Euclidean distances in standardized space | Distance between team vectors |
| Show the fragility of team means | Leave-one-extreme-out sensitivity analysis | Recomputed team mean |

**Definition of the exploratory tools (ACP).** Let \(X\) be the matrix whose rows are the eight teams and whose columns are Q4, Q5, Q13, Q15 and Q19. The centred matrix is obtained by subtracting the mean of each column:

\[
X_c = X - \mathbf{1}\bar{x}^{\mathsf{T}}.
\]

The sample covariance matrix is:

\[
\Sigma = \frac{1}{K-1}X_c^{\mathsf{T}}X_c,
\]

where \(K=8\) is the number of teams. The eigenvalues \(\lambda_j\) are ordered from largest to smallest, and the explained inertia of axis \(j\) is:

\[
\operatorname{oqe}_j = \frac{\lambda_j}{\operatorname{tr}(\Sigma)}.
\]

For the centred-reduced ACP, each column is also divided by its sample standard deviation:

\[
X_s = \frac{X-\bar{x}}{s},
\]

and the analysis is based on the correlation matrix \(R\), whose diagonal is equal to one.

**Meaning of an interval or of a non-rejection.** A 95% confidence interval gives a range of parameter values compatible with the sample and the model assumptions used to construct it. If an interval contains the reference value, this does not prove equality; it means that equality cannot be rejected at the corresponding level. With small groups, wide intervals reflect imprecision and a high risk of a second-kind error.

### 3.2 Justification of the models and tests used

- **Student confidence interval and conformity test (Q19).** The population standard deviation is unknown and is replaced by the sample standard deviation \(s\); the Student distribution is therefore the appropriate reference for a mean.
- **Normal interval and \(z\) test for a proportion (Q6).** Q6 is a binary variable, so the parameter of interest is a proportion. The normal approximation is the course tool for a single proportion, provided its validity conditions are met (see 3.3).
- **Frequencies and group summaries only for Q14.** One of the two Q14 groups is very small, so a formal comparison of means would be unreliable. Descriptive language is the only defensible choice.
- **Centred ACP.** It preserves the original units and variances, which shows the structure of the raw data; the drawback is that a high-variance variable may dominate the first axes.
- **Centred-reduced ACP.** Dividing each variable by its standard deviation puts all variables on a common scale, so that no variable dominates because of its unit. Using both ACPs allows the effect of scaling to be compared.
- **Euclidean distances in standardized space.** They give a direct measure of how similar two average team profiles are.
- **Leave-one-extreme-out sensitivity analysis.** Team means are based on 2 to 5 students; the analysis shows how much one individual response can move a team mean.
- **Chi-square test not retained.** An independence chi-square test requires, according to the course reference, at least 50 observations and theoretical cell counts of at least 5. The eligible sample contains 32 students, and a Q14 × Q6 table would have theoretical counts below 5 because of the very small Q14 group. A table may be shown as a validity check in an appendix, but no chi-square statistic or decision is interpreted.
- **Methods deliberately excluded.** Welch tests, ANOVA, Mann–Whitney tests, Spearman tests and formal significance tests for correlations are not part of the retained course toolkit or are not required for the assigned analysis. A descriptive association must not be described as “significant” without a valid course-supported test.
- **Significance level \(\alpha = 5\%\).** This is the standard level used in the course: a 5% risk of rejecting \(H_0\) when it is true (first-kind error).
- **No causal wording.** An association between a habit and Q19 does not prove that changing the habit would change the grade.

### 3.3 Discussion of the validity conditions

| Tool | Validity condition | Discussion |
|---|---|---|
| Student interval and test (Q19) | Independent observations; course conditions on the sample size | Each student answered the questionnaire independently. The eligible sample (32 students) is slightly above 30, but the voluntary selection limits generalisation. |
| Proportion interval and \(z\) test (Q6) | \(n\geq30\), \(np_0\geq5\) and \(n(1-p_0)\geq5\) | With \(n=32\) and \(p_0=0.50\), \(np_0 = n(1-p_0) = 16\geq5\): the conditions hold, though \(n\) is close to the threshold. |
| Q14 group summaries | Sufficient size in each group | The complement group has only 3 students: only descriptive language is valid. |
| Chi-square test | \(n\geq50\) and theoretical counts \(\geq5\) | Not satisfied (32 students; small Q14 group): the test is not used. |
| ACP and distances | Enough observations; interpretation limited to the observed units | There are only 8 team observations, so at most 7 axes can be non-zero and the maps are exploratory. Team means based on 2 to 5 students are unstable, and aggregation removes within-team variability: results describe teams, not individual students. |

**Data availability constraint.** The sensitivity analysis removes the most extreme student from each team and recomputes the team mean; this requires the individual observations. The team-level file contains only the team means and team sizes, so the following quantities cannot be obtained from it and must remain marked as pending until the individual clean file is supplied:

- individual Q14 frequencies and the Q14 group means of Q19;
- the Q14 × Q6 contingency table and its theoretical counts;
- within-team standard deviations;
- the shift in a team mean after removing one extreme student.

No individual-level result is reconstructed or invented from the aggregate file.
