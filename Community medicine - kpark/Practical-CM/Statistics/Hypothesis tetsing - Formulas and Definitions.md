---
status: pending
tags: []
subject: 
topic: 
up: 
Date: 2026-02-25
Time: 03:08
video link: 
---
# **Introduction to Hypothesis Testing in Biostatistics**

Hypothesis testing is a statistical procedure that allows us to make inferences or draw conclusions about an entire population based on the data collected from a representative sample.

Here are the core concepts and the mathematical formulas you need to understand.

### 1. The Statistical Hypotheses

Before conducting any test, we must construct two mutually exclusive hypotheses about a population parameter:

- **Null Hypothesis ($H_0$)**: This is the assumption of "no difference" or "no association." It posits that any observed difference between a sample estimate and a population value, or between two sample groups, is solely due to chance or sampling variation.
- **Alternative (or Study) Hypothesis ($H_A$ or $H_1$)**: This is the opposite of the null hypothesis. It states that there is a real, statistically significant difference or association present in the population, often resulting from the intervention or factor being studied.

### 2. Statistical Errors

When we make a decision to accept or reject the null hypothesis, there is always a risk of making an error because we are dealing with sample probabilities rather than absolute certainties.

- **Type I Error ($\alpha$)**: This occurs when we **reject a true null hypothesis** (a "false positive" conclusion). It means we declare a significant difference when, in reality, none exists. The maximum tolerable probability of making a Type I error is called the **Level of Significance** (usually set at $0.05$ or 5%).
- **Type II Error ($\beta$)**: This occurs when we **accept (fail to reject) a false null hypothesis** (a "false negative" conclusion). It means we declare no significant difference when one actually exists.

### 3. Power of a Test

The **Power of a test** is defined mathematically as $1 - \beta$. It represents the probability of correctly rejecting a null hypothesis when a true, clinically significant difference is indeed present. Statistical power can be increased by increasing the sample size, reducing the outcome variability, or increasing the significance level.

### 4. The P-Value

The **p-value** is the probability of observing a sample result (or a more extreme result) purely by chance, assuming the null hypothesis is true.

- If **$p < 0.05$**: The result is statistically significant, and we reject $H_0$.
- If **$p > 0.05$**: The result is not statistically significant, and we accept $H_0$.
- **Two-tailed vs. One-tailed tests**: A two-tailed test looks for any difference (higher or lower), splitting the significance level across both extremes of the normal distribution curve. A one-tailed test evaluates a difference in one specific direction only.

---

### 5. Common Statistical Tests and Formulas

#### A. Z-Test (For Large Samples)

The Z-test is a parametric test based on the standard normal distribution. It is used when the **sample size is large ($n > 30$)** or when the population standard deviation is known.

**1. Z-Test for a Single Mean:** Tests if a sample mean significantly differs from a known population mean. $$Z = \frac{\bar{X} - \mu}{SE}$$ _Where:_

- $\bar{X}$ = Sample mean
- $\mu$ = Population mean
- $SE$ = Standard Error of the mean, calculated as $SE = \frac{s}{\sqrt{n}}$
- $s$ = Sample standard deviation
- $n$ = Sample size

**2. Z-Test for Difference Between Two Means:** Tests if two independent large samples come from the same population. $$Z = \frac{\bar{X}_1 - \bar{X}_2}{SE_{\bar{X}_1 - \bar{X}_2}}$$ $$SE_{\bar{X}_1 - \bar{X}_2} = \sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}$$ _Where:_

- $\bar{X}_1, \bar{X}_2$ = Means of sample 1 and sample 2
- $s_1, s_2$ = Standard deviations of sample 1 and sample 2
- $n_1, n_2$ = Sizes of sample 1 and sample 2
- $SE_{\bar{X}_1 - \bar{X}_2}$ = Standard error of the difference between the two means

#### B. Student's t-Test (For Small Samples)

When the **sample size is small ($n < 30$)**, the data follows a 't' distribution rather than a normal distribution. The t-test assumes the data is quantitative, randomly sampled, and has homogeneous variances.

**1. Unpaired t-Test (Independent Samples):** Used to compare the means of two different, independent groups. $$t = \frac{\bar{X}_1 - \bar{X}_2}{SE}$$ $$SE = s \sqrt{\frac{1}{n_1} + \frac{1}{n_2}}$$ _Where:_

- $\bar{X}_1, \bar{X}_2$ = Means of the two independent samples
- $n_1, n_2$ = Sizes of the two samples
- $s$ = Pooled standard deviation, calculated as $s = \sqrt{\frac{(n_1 - 1)s_1^2 + (n_2 - 1)s_2^2}{n_1 + n_2 - 2}}$
- **Degrees of freedom ($df$)**: $df = n_1 + n_2 - 2$

**2. Paired t-Test (Dependent Observations):** Used when two sets of observations are made on the **same individuals** (e.g., blood pressure before and after treatment). $$t = \frac{\bar{x}}{SE_{\bar{x}}}$$ _Where:_

- $\bar{x}$ = The mean of the differences between the paired observations
- $SE_{\bar{x}}$ = Standard error of the differences, calculated as $SE_{\bar{x}} = \frac{s}{\sqrt{n}}$
- $s$ = Standard deviation of the differences
- $n$ = Number of paired observations
- **Degrees of freedom ($df$)**: $df = n - 1$

#### C. Testing Proportions

When dealing with qualitative (categorical) data—like "vaccinated vs. unvaccinated" or "alive vs. dead"—we use proportions instead of means.

**1. Standard Error of Proportion (SEP):** $$SEP = \sqrt{\frac{p q}{n}}$$ _Where:_

- $p$ = Probability (or proportion) of the positive attribute occurring in the sample
- $q$ = Probability of the attribute not occurring, where $q = 1 - p$
- $n$ = Sample size

**2. Standard Error of Difference Between Two Proportions:** $$SE = \sqrt{pq \left(\frac{1}{n_1} + \frac{1}{n_2}\right)}$$ _Where:_

- $p$ = The pooled proportion of both samples combined, calculated as $p = \frac{r_1 + r_2}{n_1 + n_2}$ (where $r_1$ and $r_2$ are the number of events in each sample)
- $q = 1 - p$
- $n_1, n_2$ = Sizes of sample 1 and sample 2

#### D. Chi-Square ($\chi^2$) Test

The Chi-square test is a non-parametric test used to assess the **significance of association between two or more qualitative/categorical variables**, or as a test of "goodness of fit". $$\chi^2 = \sum \frac{(O - E)^2}{E}$$ _Where:_

- $O$ = Observed frequency in each cell of a contingency table
- $E$ = Expected frequency in each cell, assuming the null hypothesis of no association is true
- $\sum$ = Summation across all cells in the table

**Yates' Correction:** If any expected cell frequency in a 2x2 table is less than 5, the standard formula overestimates the $\chi^2$ value. We apply Yates' correction for continuity to ensure accuracy: $$\chi^2 = \sum \frac{(|O - E| - 0.5)^2}{E}$$ _Where:_

- $|O - E|$ = The absolute value (ignoring negative signs) of the difference between observed and expected frequencies.
    
- **Degrees of freedom ($df$)** for a contingency table: $df = (c - 1)(r - 1)$, where $c$ is the number of columns and $r$ is the number of rows.
    

#### E. Analysis of Variance (ANOVA / F-Test)

When you need to compare the means of **more than two groups** (e.g., comparing blood pressure across four different occupations), the t-test is insufficient. We use the ANOVA (F-Test). $$F = \frac{\text{Variance between groups}}{\text{Variance within groups (Error variance)}}$$ _Where:_

- **Variance between groups** = Measures the variation of the group means around the overall grand mean.
- **Variance within groups** = Measures the random variation of individual observations within their respective groups.
- If the F-ratio is significantly greater than 1, it indicates that at least one group mean is significantly different from the others.