# Scientific report — Questions 1 to 3 — Daniel

## Data sources and scope

This document is based on the team work plan, the reference sheet on hypotheses and validity conditions, and Nancy's file `Données/student-performance-analysis-main/moyennes_equipes_v1.csv`.

The current Nancy file is an aggregated team-level file. It contains one row per team, the team size `n`, and the means of Q4, Q5, Q13, Q15 and Q19. It does **not** contain the individual responses. Therefore, the team ACP can be reproduced from this file, whereas individual-level analyses involving Q6, Q14 or the removal of one extreme student cannot be reconstructed from it.

The numerical results reported here are those produced by `analyse_m4.py`:

| Quantity | Value |
|---|---:|
| Number of received responses in the project | 37 |
| Number of eligible students after Q2 filtering | 32 |
| Number of observed teams in Nancy's file | 8 |
| Team sizes | 4, 5, 4, 4, 4, 5, 4, 2 |
| Total of team sizes | 32 |
| Centred ACP: inertia explained by axis 1 | 80.12% |
| Centred ACP: inertia explained by axis 2 | 13.28% |
| Centred-reduced ACP: inertia explained by axis 1 | 47.96% |
| Centred-reduced ACP: inertia explained by axis 2 | 31.50% |
| Largest variance in centred ACP | Q4 |

## Question 1 — Study framework

### Question 1.1 — What is the target population?

The target population is the population of Efrei students concerned by the semester covered by the questionnaire. The questionnaire is anonymous and the initial observation unit is one student. The data set contained 37 received responses. According to the eligibility rule Q2, 32 students completed the semester at Efrei and were retained for the statistical study; five responses were excluded because Q2 was not equal to “Yes”.

The response variable is Q19, the self-reported average grade obtained in the Probability and Statistics quizzes, measured on a scale from 0 to 20. The main purpose is not to claim a causal effect, but to describe the sample, compare relevant groups when conditions permit, and explore the structure of average team profiles.

### Question 1.2 — What is the observation unit at each stage?

At the questionnaire stage, one observation corresponds to one student. At the team ACP stage, the observations are the eight team means supplied by Nancy. This distinction is essential: a point in the team ACP represents an average team profile and not an individual student. The variability between students inside a team is hidden by the aggregation.

### Question 1.3 — What variables were collected?

The complete questionnaire contains the following variables. No variable is omitted from this inventory.

| Code | Question / variable | Type | Role | Measurement method and coding |
|---|---|---|---|---|
| Q1 | Which team do you belong to? | Qualitative nominal, 8 categories | Identification and team aggregation | Single choice: Team 1 to Team 8. |
| Q2 | Did you complete the semester covered by the survey at Efrei? | Qualitative binary | Eligibility filter | Single choice: Yes / No. Only Yes responses are eligible. |
| Q3 | How nervous or anxious do you usually feel when sitting an exam? | Qualitative ordinal, 4 levels | Explanatory | Single choice ordered from “Not at all” to “Very much”. |
| Q4 | Hours spent on paid work in a typical week | Quantitative discrete | Explanatory | Numeric entry in hours per week; 0 means no paid work. |
| Q5 | Hours of AI use for school per day | Quantitative discrete | Explanatory | Numeric entry in hours per day, from 0 to 24. |
| Q6 | Can you imagine studying without AI? | Qualitative binary | Explanatory | Single choice: Yes / No. “No” is the category used for the proportion test. |
| Q7 | One-way trip from home to Efrei | Qualitative ordinal, 5 classes | Explanatory | Single choice using ordered travel-time classes. |
| Q8 | Hours of physical activity or sport per week | Qualitative ordinal, 4 classes | Explanatory | Single choice using ordered hour classes. |
| Q9 | Number of caffeinated drinks in a typical week | Qualitative ordinal, 5 classes | Explanatory | Single choice using ordered count classes. |
| Q10 | Distribution of study time between alone and with other students | Qualitative ordinal | Explanatory | Single choice from “Always alone” to “About half alone, half with other students”. |
| Q11 | Average actual sleep per night during the 7 days before the numerical exam | Qualitative ordinal, 5 classes | Explanatory | Single choice using ordered sleep-hour classes. The reference grouping is at least 6 hours versus less than 6 hours. |
| Q12 | Days per week reviewing course material outside class | Qualitative ordinal | Explanatory | Single choice using ordered day-frequency classes. |
| Q13 | Non-academic screen time per day | Quantitative continuous | Explanatory | Numeric entry in hours per day; decimals are allowed. |
| Q14 | Quiet and dedicated study space at home | Qualitative binary | Explanatory and Daniel's main Q14 analysis | Single choice: Yes / No. |
| Q15 | Previous Mathematics examination papers completed in full | Quantitative discrete | Explanatory | Numeric integer entry, including 0. |
| Q16 | Frequency of independent Mathematics study | Qualitative ordinal, 5 options | Explanatory | Single choice ordered from studying only before exams to studying four or more times per week. |
| Q17 | Most common place for exam review or homework | Qualitative nominal, 4 options | Explanatory | Single choice: study-place categories. |
| Q18 | How far in advance revision usually starts | Qualitative ordinal, 4 classes | Explanatory | Single choice using ordered time-before-exam classes. |
| Q19 | Average grade for the Probability and Statistics quizzes | Quantitative continuous | Response / performance | Numeric self-reported grade on a scale from 0 to 20. |

### Question 1.4 — Which variables are used in Daniel's block?

Daniel's block uses Q1 for the team identifier, Q4, Q5, Q13, Q15 and Q19 for the team ACP, Q14 for the quiet-study-space analysis, and Q6 for the illustrative Q14 × Q6 contingency table. Q2 is used to define eligibility. The other questionnaire variables remain part of the complete data dictionary but are not analysed in this block.

### Question 1.5 — What are the principal biases and limitations?

| Limitation | Scientific consequence |
|---|---|
| Voluntary sample | The respondents may differ from the full student population; selection bias is possible. |
| Observational design | An association cannot be interpreted as a causal effect. Reverse causality and unmeasured confounders remain possible. |
| Cross-sectional measurement | The survey covers a limited period and does not establish temporal order. |
| Self-reported variables | Memory, rounding and social-desirability effects may affect work, AI use, screen time, sleep and grades. |
| Small team sizes | A team mean based on 2 to 5 students can change substantially after one individual response changes. |
| Aggregation | Team means remove within-team variability and must not be interpreted as individual observations. |
| Missing individual file | Q14, Q6, individual group means and the planned extreme-student sensitivity analysis cannot be recomputed from the current team CSV. |

## Question 2 — Statistical formulation

### Question 2.1 — Why formulate the research questions statistically?

A vague question such as “does the study environment influence grades?” does not define what is being estimated or how uncertainty should be controlled. A statistical formulation identifies the population parameter, states a null hypothesis and an alternative hypothesis, fixes the first-kind error risk, and specifies the decision rule. This prevents a visual difference in a small sample from being presented as a general or causal conclusion.

All formal inference is conducted at the first-kind error risk \(\alpha = 5\%\), corresponding to 95% confidence intervals. A non-rejection of a null hypothesis does not prove that the null is true; it means that the sample does not provide enough evidence against it under the chosen procedure.

### Question 2.2 — Which population parameters are relevant?

| Symbol | Parameter | Interpretation | Required data |
|---|---|---|---|
| \(\mu\) | Population mean of Q19 | Average Probability and Statistics quiz grade in the target population | Individual Q19 values |
| \(p_6\) | Population proportion answering “No” to Q6 | Proportion unable to imagine studying without AI | Individual Q6 values |
| \(p_{14}\) | Population proportion answering “Yes” to Q14 | Proportion with a quiet dedicated study space | Individual Q14 values |
| \(\mu_{14,Yes}\) | Mean Q19 among Q14 = Yes students | Average quiz grade for students reporting a quiet space | Individual Q14 and Q19 values |
| \(\mu_{14,No}\) | Mean Q19 among Q14 = No students | Average quiz grade for students not reporting a quiet space | Individual Q14 and Q19 values |
| \(\boldsymbol{m}_k\) | Mean vector for team \(k\) | Average Q4, Q5, Q13, Q15 and Q19 profile of team \(k\) | Nancy's team-level CSV |

The parameters involving Q14 and Q6 cannot be estimated from the current aggregated team CSV. They require the individual clean data. The team mean vector, in contrast, is directly available in the Nancy file.

### Question 2.3 — What are the hypotheses for the retained formal procedures?

| Research question | Null hypothesis \(H_0\) | Alternative hypothesis \(H_1\) | Decision language |
|---|---|---|---|
| Is the mean Q19 different from the reference 10/20? | \(\mu = 10\) | \(\mu \neq 10\) | Reject or do not reject \(H_0\) using a two-sided Student procedure. |
| Is the Q6 “No” proportion different from 50%? | \(p_6 = 0.50\) | \(p_6 \neq 0.50\) | Reject or do not reject \(H_0\) using the two-sided proportion procedure. |
| Does Q14 define a valid formal comparison in the current sample? | No formal causal claim is made | Descriptive comparison only | Report frequencies and group summaries; do not claim an effect. |
| Do team profiles differ in the ACP? | No inferential null hypothesis is tested | Exploratory profile differences | Describe positions, distances and variable contributions. |
| Are team means robust to one extreme student? | Sensitivity question, not a population test | Recalculate after removing the extreme individual | Requires individual observations; pending with the current CSV. |

### Question 2.4 — What does an interval or a non-rejection mean?

A 95% confidence interval gives a range of parameter values compatible with the sample and the model assumptions used to construct it. If an interval contains the reference value, this does not prove equality; it means that equality cannot be rejected at the corresponding level using that interval procedure. With small groups, wide intervals reflect imprecision and a high risk of a second-kind error.

## Question 3 — Methodological choices

### Question 3.1 — Which statistical tools are retained?

| Objective | Retained tool | Mathematical object | Validity or interpretation rule |
|---|---|---|---|
| Describe Q19 | Mean, standard deviation and other descriptive statistics | Sample estimates | Report the sample size and the measurement scale. |
| Estimate the global Q19 mean | 95% Student confidence interval | \(\bar{x} \pm t_{n-1;0.975}s/\sqrt{n}\) | The population standard deviation is unknown; independence is required. |
| Test \(\mu = 10\) | Two-sided Student conformity test | \(t=(\bar{x}-10)/(s/\sqrt{n})\) | Use \(\alpha=5\%\), with the course conditions. |
| Estimate and test Q6 | Proportion estimate, normal 95% interval and two-sided \(z\) test | \(\hat p \pm 1.96\sqrt{\hat p(1-\hat p)/n}\) | Requires \(n\geq30\), \(np_0\geq5\), and \(n(1-p_0)\geq5\). |
| Describe Q14 | Frequencies, proportion and group summaries for Q19 | Group counts, means and standard deviations | The Q14 complement has only 3 students; use descriptive language only. |
| Compare team profiles without reducing | Centred ACP | Covariance matrix \(\Sigma\) | Original units and variances are preserved; high-variance variables may dominate. |
| Compare team profiles with equalized scales | Centred-reduced ACP | Correlation matrix \(R\) | Each variable is divided by its sample standard deviation. |
| Compare average team profiles | Euclidean distances in standardized space | Distance between team vectors | A small distance means similar averages, not identical students. |
| Show the fragility of team means | Leave-one-extreme-out sensitivity analysis | Recomputed team mean | Requires the individual clean file; cannot be done from team means alone. |

### Question 3.2 — How is the centred ACP computed?

Let \(X\) be the matrix whose rows are the eight teams and whose columns are Q4, Q5, Q13, Q15 and Q19. The centred matrix is obtained by subtracting the mean of each column:

\[
X_c = X - \mathbf{1}\bar{x}^{\mathsf{T}}.
\]

The sample covariance matrix is:

\[
\Sigma = \frac{1}{K-1}X_c^{\mathsf{T}}X_c,
\]

where \(K=8\) is the number of teams. The eigenvalues \(\lambda_j\) are ordered from largest to smallest. The explained inertia of axis \(j\) is:

\[
\operatorname{oqe}_j = \frac{\lambda_j}{\operatorname{tr}(\Sigma)}.
\]

Because the ACP is based on eight team observations, at most seven axes can be non-zero. The centred ACP preserves the original units. Consequently, Q4, which has the largest variance in the current table, can exert a strong influence on the first axes.

### Question 3.3 — How is the centred-reduced ACP used for comparison?

The centred-reduced matrix is:

\[
X_s = \frac{X-\bar{x}}{s},
\]

where each column is divided by its sample standard deviation. The diagonal of the resulting correlation matrix \(R\) is equal to one. The centred-reduced ACP therefore compares the variables on a common standardized scale instead of allowing the largest original variance to dominate.

| ACP | Axis 1 | Axis 2 | Scientific reading |
|---|---:|---:|---|
| Centred, based on \(\Sigma\) | 80.12% | 13.28% | The first axis is strongly affected by original variances and units, especially Q4. |
| Centred-reduced, based on \(R\) | 47.96% | 31.50% | The five variables have comparable initial variance, so the profile comparison is more balanced. |

### Question 3.4 — How should the ACP map and distances be interpreted?

The ACP coordinates and the standardized Euclidean distance matrix describe proximity between the eight average team profiles. Teams close to one another have similar means on the five selected quantitative variables. Teams far apart differ more strongly in their average profiles. This interpretation concerns teams, not the individual students inside them. Since the sample has only eight team observations, the map is exploratory and sensitive to the definition of the team means.

### Question 3.5 — Why is the chi-square test not interpreted?

An independence chi-square test requires, according to the course reference, at least 50 observations and theoretical cell counts of at least 5. The eligible sample contains 32 students, not 50. In addition, the Q14 “No” group is very small, so a Q14 × Q6 table can contain theoretical counts below 5. The table may be displayed as a validity check in an appendix, but no chi-square statistic or decision is interpreted.

### Question 3.6 — Which methods are deliberately excluded?

Welch tests, ANOVA, Mann–Whitney tests, Spearman tests and formal significance tests for correlations are excluded from this block because they are not part of the retained course toolkit or are not required for the assigned analysis. A descriptive association must not be described as “significant” without a valid course-supported test. The project also avoids causal wording: an association between a habit and Q19 does not prove that changing the habit would change the grade.

### Question 3.7 — What cannot be calculated from the current input file?

The requested sensitivity analysis removes the most extreme student from each team and recomputes the team mean. That calculation requires the individual observations. The current Nancy CSV contains only eight team means and team sizes, so it cannot produce:

- individual Q14 frequencies or the Q14 group means of Q19;
- the Q14 × Q6 contingency table and its theoretical counts;
- within-team standard deviations;
- the shift in a team mean after removing one extreme student.

These quantities must remain explicitly marked as pending until the individual clean CSV is supplied. No individual-level result is reconstructed or invented from the aggregate file.

### Data and reproducibility note

The calculations described in this report are produced by `analyse_m4.py` from `Données/student-performance-analysis-main/moyennes_equipes_v1.csv`. The script exports:

| Output | Purpose |
|---|---|
| `resultats/coordonnees_centree.csv` | Team coordinates and quality of representation for the centred ACP. |
| `resultats/coordonnees_centree_reduite.csv` | Team coordinates and quality of representation for the centred-reduced ACP. |
| `resultats/acp_equipes_centree.svg` | Centred ACP map of the teams. |
| `resultats/acp_equipes_centree_reduite.svg` | Centred-reduced ACP map of the teams. |
| `resultats/distances_equipes_standardisees.csv` | Pairwise distances between standardized team profiles. |
| `resultats/resultats_M4.json` | Structured numerical results and explicit data limitations. |

The report sections, the calculations and the figures must be kept synchronized if a new individual clean CSV becomes available.
