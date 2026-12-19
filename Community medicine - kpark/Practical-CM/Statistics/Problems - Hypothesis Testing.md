# Problem 1
The mean Hb level of 81 women was 10.9 gm%, with an SD of 2.2 gm %. The population mean was 11.4gm %. Test the Hypothesis that there is no difference between the sample mean and the population mean. (Z = 1.96 , at 5% level of significance).
<u>ANSWER:</u>
**Given Data:**
- Sample mean ($\bar{x}$) = 10.9 gm%
- Population mean ($\mu$) = 11.4 gm%
- Sample standard deviation ($s$) = 2.2 gm%
- Sample size ($n$) = 81
- Critical Z-value at 5% level of significance = 1.96
### Step 1: State the Hypotheses
To draw an inference regarding the population mean from the sample mean, we must first construct our hypotheses:
- **Null Hypothesis ($H_0$):** There is no significant difference between the sample mean and the population mean ($\bar{x} = \mu$). Any observed difference is solely due to chance or sampling variation.
- **Alternative Hypothesis ($H_1$):** There is a statistically significant difference between the sample mean and the population mean ($\bar{x} \neq \mu$).
### Step 2: Calculate the Standard Error of Mean (SE)
The Standard Error (SE) measures the chance variation of sample means around the population mean. It is calculated by dividing the sample standard deviation by the square root of the sample size:

$$ SE = \frac{s}{\sqrt{n}} $$

Substituting the given values:

$$ SE = \frac{2.2}{\sqrt{81}} $$

$$ SE = \frac{2.2}{9} $$

$$ SE \approx 0.2444 $$

### Step 3: Calculate the Z-statistic

Since the sample size is large ($n > 30$), we apply the Z-test to evaluate the significance of the difference. The Z-value is the ratio of the observed difference between the sample mean and the population mean to the standard error.

$$ Z = \frac{\vert \bar{x} - \mu \vert}{SE} $$

Substituting the calculated SE and the given means:

$$ Z = \frac{\vert 10.9 - 11.4 \vert}{0.2444} $$

$$ Z = \frac{0.5}{0.2444} $$

$$ Z \approx 2.045 $$

### Step 4: Compare with the Critical Value and Interpret the Result
- Calculated Z-value = 2.045
- Critical Z-value at 5% level of significance = 1.96

The calculated Z-value (2.045) is greater than the critical Z-value (1.96).
Because the calculated Z-score exceeds the 1.96 threshold, it falls into the zone of rejection. Therefore, the probability of this difference occurring by chance alone is less than 5% ($P < 0.05$).
### Conclusion
**Reject the Null Hypothesis ($H_0$).** There is a statistically significant difference between the sample mean (10.9 gm%) and the population mean (11.4 gm%) at the 5% level of significance. This implies that the sample is unlikely to have been drawn from this specific population without the influence of some external factor, or that the true population mean is different from 11.4 gm%.

# Problem 2
In a health survey of Anganwadi children, it is found that the mean mid-upper arm circumference of 55 children is 10.2 cm with a standard deviation of 2.1cm. Can we consider this group as taken from a population with a mean of 11.0 cm? (Z=1.96, at 5% level of significance).
<u>ANSWER:</u>
To determine whether the sample of Anganwadi children belongs to a population with a mean mid-upper arm circumference of 11.0 cm, we must perform a one-sample Z-test. This statistical test is appropriate for determining the significance of the difference between a sample mean and a known population mean when the sample size is large ($n > 30$).
### Given Data

| Parameter                 | Symbol    | Value   |
| :------------------------ | :-------- | :------ |
| Sample Size               | $n$       | 55      |
| Sample Mean               | $\bar{x}$ | 10.2 cm |
| Sample Standard Deviation | $s$       | 2.1 cm  |
| Population Mean           | $\mu$     | 11.0 cm |
| Level of Significance     | $\alpha$  | 5%      |
| Critical Z-value          | $Z$       | 1.96    |

### Step 1: Formulate the Hypotheses
The first step in hypothesis testing is to construct two mutually exclusive hypotheses regarding the underlying population.
- **Null Hypothesis ($H_0$):** There is no significant difference between the sample mean and the population mean. The sample of children is drawn from a population with a mean mid-upper arm circumference of 11.0 cm ($\mu = 11.0$).
- **Alternative Hypothesis ($H_1$):** There is a significant difference between the sample mean and the population mean. The sample is _not_ drawn from a population with a mean of 11.0 cm ($\mu \neq 11.0$).
### Step 2: Calculate the Standard Error of Mean
The Standard Error (SE) of the mean measures the chance variation or dispersion of sample means around the population mean. Because the population standard deviation ($\sigma$) is unknown but the sample size is sufficiently large ($n > 30$), we can use the sample standard deviation ($s$) as a valid estimate for the population standard deviation.
The formula for the Standard Error of the mean is:

$$ SE = \frac{s}{\sqrt{n}} $$

Substituting the given values into the formula:

$$ SE = \frac{2.1}{\sqrt{55}} $$

$$ SE = \frac{2.1}{7.416} $$

$$ SE = 0.283 $$

The standard error is 0.283 cm.

### Step 3: Calculate the Z-score

The Z-score (also known as the standard normal deviate) is the ratio of the observed absolute difference between the sample mean and the population mean to the standard error.

The formula to calculate the Z-score is:

$$ Z = \frac{\vert \bar{x} - \mu \vert}{SE} $$

Substituting the values:

$$ Z = \frac{\vert 10.2 - 11.0 \vert}{0.283} $$

$$ Z = \frac{0.8}{0.283} $$

$$ Z = 2.82 $$

### Step 4: Compare and Conclude

At a 5% level of significance, the critical table value of $Z$ is 1.96, which establishes the 95% confidence limits (the zone of acceptance). If the calculated Z-score exceeds 1.96, the result falls into the zone of rejection, meaning the observed difference is too large to be attributed to mere biological chance or sampling variability.
- **Calculated Z-value:** 2.82
- **Critical Z-value:** 1.96
Since 2.82 > 1.96, the calculated Z-value is significantly higher than the critical threshold.

**Conclusion:** We reject the null hypothesis ($H_0$) and accept the alternative hypothesis ($H_1$). The difference of 0.8 cm between the sample mean and the population mean is statistically significant at the 5% level. Therefore, we **cannot** consider this group of Anganwadi children as having been taken from a population with a mean mid-upper arm circumference of 11.0 cm.

# Problem 3
In a study undertaken by the department of community medicine to find out the factors associated with hypertension; the following data was collected. The data gives the details of mean anxiety scores among hypertensive's and normal.

| Group        | No(n) | Mean | SD   |
| ------------ | ----- | ---- | ---- |
| Hypertension | 219   | 5.8  | 0.46 |
| Normotensive | 550   | 3.8  | 0.34 |
Test the difference of mean anxiety scores between hypertensive and normal at 5% level of significance. (Given that the table value Z = 1.96 s at 5% level of significance)
<u>ANSWER:</u>
To determine whether there is a significant difference in the mean anxiety scores between the hypertensive and normotensive groups, we apply the two-sample Z-test for the difference between means. This test is highly appropriate because the sample sizes for both groups are large ($n > 30$), which ensures the sampling distribution of the difference between means follows a normal distribution.
### Step 1: State the Hypotheses
**Null Hypothesis ($H_0$):** There is no significant difference in the mean anxiety scores between hypertensive and normotensive individuals. $$ H_0 : \mu_1 = \mu_2 $$

**Alternative Hypothesis ($H_1$):** There is a significant difference in the mean anxiety scores between hypertensive and normotensive individuals (Two-tailed test). $$ H_1 : \mu_1 \neq \mu_2 $$

### Step 2: Tabulate the Given Data

|Group|Sample Size ($n$)|Mean ($\bar{x}$)|Standard Deviation ($s$)|
|---|---|---|---|
|Hypertension (1)|219|5.8|0.46|
|Normotensive (2)|550|3.8|0.34|

Significance level ($\alpha$) = 5%
### Step 3: State the Formula

The formula to calculate the Z-statistic for the difference between two means of large samples is: $$ Z = \frac{\bar{x}_1 - \bar{x}_2}{SE} $$

The Standard Error (SE) of the difference between the two sample means is calculated using the variances and sample sizes of both groups: $$ SE = \sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}} $$

### Step 4: Calculate the Standard Error (SE)
First, calculate the variance divided by the sample size for each group:

For the hypertensive group: $$ \frac{s_1^2}{n_1} = \frac{0.46^2}{219} = \frac{0.2116}{219} \approx 0.000966 $$

For the normotensive group: $$ \frac{s_2^2}{n_2} = \frac{0.34^2}{550} = \frac{0.1156}{550} \approx 0.000210 $$

Now, sum these values and take the square root to find the SE: $$ SE = \sqrt{0.000966 + 0.000210} $$ $$ SE = \sqrt{0.001176} $$ $$ SE \approx 0.03429 $$

### Step 5: Calculate the Z-Statistic
Substitute the observed means and the calculated SE into the Z-test formula: $$ Z = \frac{5.8 - 3.8}{0.03429} $$ $$ Z = \frac{2.0}{0.03429} $$ $$ Z \approx 58.32 $$

### Step 6: Interpret the Result and Draw a Conclusion

The calculated value of $Z$ is 58.32. The critical table value of $Z$ at the 5% level of significance ($\alpha = 0.05$) is 1.96.
Because the calculated $Z$ value of 58.32 is substantially greater than the critical table value of 1.96, the result falls far beyond the 95% confidence limits into the zone of rejection. Therefore, we decisively reject the null hypothesis ($H_0$) and accept the alternative hypothesis ($H_1$).
**Conclusion:** There is a highly statistically significant difference in the mean anxiety scores between hypertensive and normotensive individuals. Based on the group means, hypertensive patients demonstrate significantly higher anxiety levels compared to their normotensive counterparts.

# Problem 4
In a trial to study the effect of Yoga on breath holding times, it was seen that the study group of 80 individuals showed a mean breath holding time of 50 seconds with SD of 5 seconds. In the control group of 120 individuals, the mean breath holding time was 40 seconds with SD of 5 seconds. Can we say that Yoga increases breath-holding time significantly? (Given that the table value Z = 1.96 at 5% level of significance)
<u>ANSWER:</u>
To determine whether the practice of Yoga significantly increases breath-holding time, we must compare the means of the two independent groups. Since the sample sizes for both the study group and the control group are large (both are greater than 30), we apply the Z-test for the difference between two means.
Here is the structured summary of the data provided:

| Parameter | Study Group (Yoga) | Control Group |
| --- | --- | --- |
| Sample Size ($n$) | $n_1 = 80$ | $n_2 = 120$ |
| Mean ($\bar{X}$) | $\bar{X}_1 = 50$ seconds | $\bar{X}_2 = 40$ seconds |
| Standard Deviation ($s$) | $s_1 = 5$ seconds | $s_2 = 5$ seconds |

### Step 1: Formulate the Hypotheses
*   **Null Hypothesis ($H_0$):** There is no true difference between the mean breath-holding times of the two groups. Any observed difference is merely due to chance or sampling variability ($\mu_1 = \mu_2$).
*   **Alternative Hypothesis ($H_1$):** There is a significant difference between the two groups; specifically, Yoga increases the breath-holding time ($\mu_1 > \mu_2$).
### Step 2: State the Formulas
To find the Z-score, we must first calculate the Standard Error (SE) of the difference between the two means. The formula for the SE when comparing two large, independent samples is:

$$
SE = \sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}
$$

Once the Standard Error is found, the Z-score (normal deviate) is calculated using the following formula:

$$
Z = \frac{\bar{X}_1 - \bar{X}_2}{SE}
$$

### Step 3: Calculate the Standard Error (SE)
Substitute the given values into the SE formula:

$$
SE = \sqrt{\frac{5^2}{80} + \frac{5^2}{120}}
$$

$$
SE = \sqrt{\frac{25}{80} + \frac{25}{120}}
$$

$$
SE = \sqrt{0.3125 + 0.2083}
$$

$$
SE = \sqrt{0.5208}
$$

$$
SE \approx 0.7217
$$

### Step 4: Calculate the Z-score
First, determine the observed difference between the two means:

$$
\bar{X}_1 - \bar{X}_2 = 50 - 40 = 10
$$

Now, substitute the difference and the calculated SE into the Z-score formula:

$$
Z = \frac{10}{0.7217}
$$

$$
Z \approx 13.85
$$

### Step 5: Interpretation and Conclusion
The calculated value of $Z$ is 13.85. 

As per the normal distribution limits, the critical table value of $Z$ at the 5\% level of significance is 1.96. 

If the observed difference between the two means is greater than 1.96 times the standard error, it falls into the zone of rejection and is considered statistically significant. Because our calculated $Z$ value (13.85) is vastly greater than the critical value of 1.96, the probability of this difference occurring purely by chance is virtually zero.

**Conclusion:** We reject the null hypothesis ($H_0$). The difference in the mean breath-holding time is highly significant. We can confidently conclude that Yoga significantly increases breath-holding time.

# Problem 5
In a sample of 1000 people in Maharashtra, 540 are rice eaters and the rest are wheat eaters. Can we assume that both rice and wheat are equally popular in this state at 1% level of significance? (Given that the table value Z = 2.58 at 1% level of significance)
<u>ANSWER:</u>
This problem requires testing the significance of the difference between a sample proportion and a hypothesized population proportion using the Z-test for single proportions. 

## Step 1: Extract Given Data
We first identify the key parameters from the given sample. 

| Parameter | Value |
| :--- | :--- |
| Sample size ($n$) | 1000 |
| Number of rice eaters ($x$) | 540 |
| Sample proportion of rice eaters ($p$) | 54\% |
| Hypothesized population proportion ($P$) | 50\% |
| Hypothesized alternate proportion ($Q$) | 50\% |
| Level of significance ($\alpha$) | 1\% |
| Critical table value ($Z$) | 2.58 |

*Note: The hypothesized population proportion ($P$) is taken as 50\% because the claim to be tested is whether both rice and wheat are "equally popular", implying a 50-50 chance.*

## Step 2: State the Hypotheses
*   **Null Hypothesis ($H_0$):** Both rice and wheat are equally popular in Maharashtra. This means there is no true difference between the sample proportion and the hypothesized population proportion ($P = 50\%$). Any observed difference is merely due to sampling fluctuations.
*   **Alternative Hypothesis ($H_1$):** Rice and wheat are not equally popular ($P \neq 50\%$). Since the direction of the difference (greater than or less than) is not specified, this acts as a two-tailed test.

## Step 3: Calculate the Standard Error of Proportion (SEP)
The standard error of proportion (SEP) measures the chance variation of sample proportions from the population proportion. When evaluating against a known or hypothesized population proportion, the formula is:

$$
SEP = \sqrt{\frac{P \times Q}{n}}
$$

Substituting the values into the formula (using percentages for ease of calculation):

$$
SEP = \sqrt{\frac{50 \times 50}{1000}}
$$

$$
SEP = \sqrt{\frac{2500}{1000}}
$$

$$
SEP = \sqrt{2.5}
$$

$$
SEP \approx 1.581\%
$$

## Step 4: Calculate the Z-Statistic (Normal Deviate)
The Z-statistic measures the difference between the observed sample proportion and the hypothesized population proportion in terms of the standard error.

$$
Z = \frac{\vert p - P \vert}{SEP}
$$

Substituting our calculated values:

$$
Z = \frac{\vert 54 - 50 \vert}{1.581}
$$

$$
Z = \frac{4}{1.581}
$$

$$
Z \approx 2.53
$$

## Step 5: Interpretation and Conclusion
We compare our calculated Z-statistic with the given critical table value at the designated 1% level of significance.

*   **Calculated Z value:** 2.53
*   **Critical Z table value (at 1\% level of significance):** 2.58

Since the calculated Z value (2.53) is less than the critical table value (2.58), the test statistic falls strictly within the zone of acceptance. 

**Final Conclusion:**
We **fail to reject the null hypothesis** at the 1% level of significance. Therefore, the observed difference between the sample proportion (54%) and the hypothesized population proportion (50%) is not statistically significant and can be comfortably attributed to random sampling variation. We can safely assume that both rice and wheat are equally popular in the state at the 1% level of significance.

# Problem 6
In an eye examination of school children, out of 146 children examined 21 were found to have some type of refractive error problem. Does it conform with the statement that 20% of the school children have refractive error problems?
    Note: Given that the table value Z = 1.96 at 5% level of significance.
<u>ANSWER:</u>
To determine whether the observed sample of school children conforms to the stated population percentage, we must apply the **Z-test for a single proportion**. This test evaluates the significance of the difference between an observed sample proportion and a known population proportion.
### 1. Given Data

| Parameter | Value |
| :--- | :--- |
| Total number of children examined ($n$) | 146 |
| Children with refractive error ($x$) | 21 |
| Stated population proportion ($P$) | 20% |
| Level of significance ($\alpha$) | 5% |
| Critical Z-value ($Z_{table}$) | 1.96 |

### 2. Hypothesis Formulation
*   **Null Hypothesis ($H_0$):** There is no significant difference between the sample proportion and the stated population proportion. Any observed difference is merely due to chance or sampling variation. The sample conforms to the statement.
*   **Alternative Hypothesis ($H_1$):** There is a statistically significant difference between the sample proportion and the stated population proportion. The sample does not conform to the statement.
### 3. Step-by-Step Calculation
**Step A: Calculate the sample proportion ($p$)**
The observed percentage of children with a refractive error in the sample is calculated by dividing the number of affected children by the total sample size:

$$
p = \frac{x}{n} \times 100
$$

$$
p = \frac{21}{146} \times 100
$$

$$
p = 14.38\%
$$

**Step B: Define the population parameters**
Since the population percentage of the positive character ($P$) is given, we use it to find the percentage of the alternate character ($Q$):
*   $P = 20\%$
*   $Q = 100\% - 20\% = 80\%$

**Step C: Calculate the Standard Error of Proportion (SEP)**
The standard error of proportion measures the limits of chance variation for sample proportions derived from a specific population. Using the known population parameters:

$$
SEP = \sqrt{\frac{P \times Q}{n}}
$$

$$
SEP = \sqrt{\frac{20 \times 80}{146}}
$$

$$
SEP = \sqrt{\frac{1600}{146}}
$$

$$
SEP = \sqrt{10.9589}
$$

$$
SEP = 3.31\%
$$

**Step D: Calculate the Z-score (Normal Deviate)**
The Z-score represents the ratio of the observed difference between the sample and population proportions to the Standard Error of Proportion. We use the absolute difference to find the magnitude of deviation:

$$
Z = \frac{\vert p - P \vert}{SEP}
$$

$$
Z = \frac{\vert 14.38 - 20 \vert}{3.31}
$$

$$
Z = \frac{5.62}{3.31}
$$

$$
Z = 1.697
$$

### 4. Interpretation and Conclusion
*   **Calculated Z-value:** $Z = 1.697$
*   **Table Z-value:** $Z = 1.96$ (at 5% level of significance)

Because the calculated value of $Z$ (1.697) is strictly less than the critical table value (1.96), the observed difference falls within the 95% confidence limits (the zone of acceptance). 

Therefore, we **accept the Null Hypothesis ($H_0$)**. The observed difference of 5.62% between the sample and the stated population is statistically insignificant and is highly likely to have occurred simply due to chance (sampling variation).

**Conclusion:** Yes, the findings from the eye examination perfectly conform with the statement that 20% of the school children have refractive error problems.

# Problem 7
Before an increase in excise duty on tea, 800 persons out of a sample of 1000 persons were found to be tea drinkers. After the increase in duty, 800 people were tea drinkers in a sample of 1200 people. Using standard error of proportion, state whether there is a significant decrease in the consumption of tea after the increase in excise duty
    Note: Given that the table value Z=1.96, at 5% level of significance.
<u>ANSWER:</u>
To determine if there is a significant decrease in the consumption of tea after the increase in excise duty, we first establish our hypotheses for the test of significance of difference between two proportions:
*   **Null Hypothesis ($H_0$):** There is no significant difference in the proportion of tea drinkers before and after the increase in excise duty ($p_1 = p_2$). Any observed difference is merely due to chance.
*   **Alternative Hypothesis ($H_1$):** There is a significant decrease in the proportion of tea drinkers after the increase in excise duty ($p_1 > p_2$). 
## Given Data
The data provided can be summarized in the following table:

| Sample Status | Sample Size ($n$) | Number of Tea Drinkers ($x$) | Sample Proportion ($p = \frac{x}{n}$) |
| :--- | :--- | :--- | :--- |
| **Before Increase (1)** | 1000 | 800 | 0.8000 |
| **After Increase (2)** | 1200 | 800 | 0.6667 |

*Level of significance:* 5\% (corresponding to a critical Z-value of 1.96).

## Step-by-Step Calculation
### Step 1: Calculate the proportions for both samples
Let $p_1$ be the proportion of tea drinkers before the duty increase, and $p_2$ be the proportion after the duty increase.

$$
p_1 = \frac{800}{1000} = 0.80
$$

$$
p_2 = \frac{800}{1200} = 0.6667
$$

The observed difference between the two proportions is:

$$
p_1 - p_2 = 0.80 - 0.6667 = 0.1333
$$

### Step 2: Calculate the pooled proportion ($P$) and its complement ($Q$)
Under the null hypothesis, we assume that the population proportions are equal. Therefore, we calculate a combined or pooled proportion ($P$) of tea drinkers for both groups combined:

$$
P = \frac{x_1 + x_2}{n_1 + n_2}
$$

$$
P = \frac{800 + 800}{1000 + 1200} = \frac{1600}{2200} \approx 0.7273
$$

Next, calculate $Q$, which is the probability of non-occurrence (non-tea drinkers):

$$
Q = 1 - P
$$

$$
Q = 1 - 0.7273 = 0.2727
$$

### Step 3: Calculate the Standard Error (SE) of the difference between proportions
The standard error of the difference between two proportions using the pooled variance method is given by the formula:

$$
SE = \sqrt{P \times Q \times \left( \frac{1}{n_1} + \frac{1}{n_2} \right)}
$$

Substitute the values into the formula:

$$
SE = \sqrt{0.7273 \times 0.2727 \times \left( \frac{1}{1000} + \frac{1}{1200} \right)}
$$

$$
SE = \sqrt{0.1983 \times (0.001 + 0.0008333)}
$$

$$
SE = \sqrt{0.1983 \times 0.0018333}
$$

$$
SE = \sqrt{0.0003635} \approx 0.01907
$$

### Step 4: Calculate the Z-score (Standard Normal Deviate)
The Z-score is the ratio of the observed difference between the two sample proportions to the standard error of the difference:

$$
Z = \frac{p_1 - p_2}{SE}
$$

$$
Z = \frac{0.1333}{0.01907} \approx 6.99
$$

## Conclusion
The calculated Z-value is $6.99$. We are given that the critical table value of Z at a 5\% level of significance is $1.96$. 

Since the calculated Z-value ($6.99$) is vastly greater than the critical table value ($1.96$), the result falls well into the zone of rejection. Therefore, we **reject the null hypothesis**. 

**Final Inference:** There is a statistically highly significant decrease in the consumption of tea after the increase in the excise duty.

# Problem 8
In a survey among 246 town school children 36 were found with micronutrient deficiency and among 349 village school children 61 were found with micronutrient deficiency. Does. this present any evidence that micronutrient deficiency is as common among town children as among village children?
    Note: Given that the table value Z-1.96, at 5% level of significance.
<u>ANSWER:</u>
To determine whether micronutrient deficiency is as common among town children as it is among village children, we must apply the Z-test for the standard error of difference between two proportions for large samples. 
## 1. Data Representation
The given data can be summarized in the following table:

| Group | Sample Size ($n$) | Cases of Deficiency ($x$) | Sample Proportion ($p$) |
| :--- | :--- | :--- | :--- |
| Town Children | $n_1 = 246$ | $x_1 = 36$ | $p_1 = 14.63\%$ |
| Village Children | $n_2 = 349$ | $x_2 = 61$ | $p_2 = 17.48\%$ |

## 2. Formulation of Hypothesis

*   **Null Hypothesis ($H_0$):** There is no true difference between the two proportions in the population. Any observed difference is purely due to sampling (chance) variation. This implies that micronutrient deficiency is as common in town children as in village children.
*   **Alternative Hypothesis ($H_1$):** There is a real and significant difference between the two proportions in the population. 

## 3. Step-by-Step Calculation

**Step A: Calculate the proportions for both samples in percentages**
For town children ($p_1$):
$$
p_1 = \frac{36}{246} \times 100 = 14.63\%
$$

For village children ($p_2$):
$$
p_2 = \frac{61}{349} \times 100 = 17.48\%
$$

**Step B: Calculate the pooled (combined) proportion of the attribute ($P$)**
Since the null hypothesis assumes both samples come from the same population, we combine them to find the overall population proportion.

$$
P = \frac{x_1 + x_2}{n_1 + n_2} \times 100
$$

$$
P = \frac{36 + 61}{246 + 349} \times 100 = \frac{97}{595} \times 100 = 16.30\%
$$

**Step C: Calculate the probability of non-occurrence ($Q$)**
$$
Q = 100 - P
$$

$$
Q = 100 - 16.30 = 83.70\%
$$

**Step D: Calculate the Standard Error of Difference ($SE$)**
The formula for the standard error of difference between two proportions is:

$$
SE = \sqrt{P \times Q \times \left(\frac{1}{n_1} + \frac{1}{n_2}\right)}
$$

Substituting the values:
$$
SE = \sqrt{16.30 \times 83.70 \times \left(\frac{1}{246} + \frac{1}{349}\right)}
$$

$$
SE = \sqrt{1364.31 \times (0.004065 + 0.002865)}
$$

$$
SE = \sqrt{1364.31 \times 0.00693}
$$

$$
SE = \sqrt{9.4546} = 3.075\%
$$

**Step E: Calculate the Z-statistic**
The Z-test compares the observed difference between the two proportions against the standard error of the difference. 

$$
Z = \frac{\vert p_1 - p_2 \vert}{SE}
$$

$$
Z = \frac{\vert 14.63 - 17.48 \vert}{3.075}
$$

$$
Z = \frac{2.85}{3.075} = 0.926
$$

## 4. Interpretation and Conclusion

*   **Calculated Z-value:** $0.926$
*   **Table Critical Z-value:** $1.96$ at the 5% level of significance.

Because the calculated Z-value ($0.926$) is much less than the critical table value of $1.96$, it falls well within the zone of acceptance. 

**Conclusion:** We accept the Null Hypothesis ($H_0$). The observed difference of 2.85% is not statistically significant and is highly likely to have occurred merely by chance. Therefore, the data strongly provides evidence that micronutrient deficiency is just as common among town school children as it is among village school children.

# Problem 8
In a survey among 246 town school children 36 were found with micronutrient deficiency and among 349 village school children 61 were found with micronutrient deficiency. Does. this present any evidence that micronutrient deficiency is as common among town children as among village children?
    Note: Given that the table value Z-1.96, at 5% level of significance.
<u>ANSWER:</u>
To determine if micronutrient deficiency is as common among town children as among village children, we must apply the **normal deviate (Z) test for the significance of difference between two proportions of large samples**. 

**1. State the Hypotheses:**
*   **Null Hypothesis ($H_0$):** There is no real difference between the proportion of micronutrient deficiency in town children and village children, meaning the rates are essentially the same and any observed difference is due to chance.
*   **Alternative Hypothesis ($H_1$):** There is a significant difference between the two proportions, meaning the sample result is significantly different from the theoretical population value.

**2. Analyze the Sample Data:**
The proportion ($p$) of a positive characteristic is typically expressed as a percentage by multiplying the ratio by 100, while $q$ represents the percentage of the alternate or negative characteristic ($q = 100 - p$).
*   **Sample 1 (Town children):**
    *   Total size ($n_1$) = 246
    *   Deficient cases = 36
    *   Proportion of deficiency ($p_1$) = $(36 / 246) \times 100 = 14.63\%$
    *   Proportion without deficiency ($q_1$) = $100 - 14.63 = 85.37\%$
*   **Sample 2 (Village children):**
    *   Total size ($n_2$) = 349
    *   Deficient cases = 61
    *   Proportion of deficiency ($p_2$) = $(61 / 349) \times 100 = 17.48\%$
    *   Proportion without deficiency ($q_2$) = $100 - 17.48 = 82.52\%$
*   **Observed Difference:** $p_2 - p_1 = 17.48\% - 14.63\% = 2.85\%$

**3. Calculate the Standard Error of Difference:**
To find if the difference is significant, we calculate the Standard Error (SE) using the combined variance of both samples, where $P$ is the pooled proportion of the positive characteristic and $Q$ is the pooled proportion of the negative characteristic ($Q = 100 - P$).
*   Total sample size = $n_1 + n_2 = 246 + 349 = 595$
*   Total deficient cases = $36 + 61 = 97$
*   Pooled percentage ($P$) = $(97 / 595) \times 100 = 16.30\%$
*   Combined negative percentage ($Q$) = $100 - 16.30 = 83.70\%$

The formula for the standard error of difference between two proportions is:
**$SE(p_1 - p_2) = \sqrt{P \times Q \times (\frac{1}{n_1} + \frac{1}{n_2})}$**
*   $SE = \sqrt{16.30 \times 83.70 \times (\frac{1}{246} + \frac{1}{349})}$
*   $SE = \sqrt{1364.31 \times (0.004065 + 0.002865)}$
*   $SE = \sqrt{1364.31 \times 0.00693}$
*   $SE = \sqrt{9.45} = 3.07\%$

**4. Perform the Z-Test and Interpret:**
The significance of the difference is determined by calculating the normal deviate, or Z-score, which represents the ratio of the observed difference to the standard error of difference. 
*   **$Z = \frac{\text{Observed Difference}}{SE} = \frac{2.85\%}{3.07\%} = 0.928$**

To draw a conclusion, we compare the calculated Z-value against the critical table value at the 5% level of significance, which is given as 1.96. If the observed difference between the two proportions is greater than 1.96 times the standard error of difference, it is considered statistically significant at 95% confidence limits. 

Because our calculated **Z-value of 0.928 is substantially lower than 1.96, the difference is statistically insignificant**. 

**Conclusion:**
The minor discrepancy of 2.85% between the two groups falls well within the limits of biological chance variation. Therefore, the null hypothesis is accepted, which presents strong evidence that **micronutrient deficiency is statistically as common among town children as it is among village children**.

# Problem 9
The following table represents the results of a study undertaken by the community medicine department to determine association between hypertension and obesity.

| Obesity   | Disease (Yes) | Disease (No) | Total |
| :-------- | :-----------: | :----------: | :---: |
| **Yes**   |      110      |     198      |  308  |
| **No**    |      102      |     399      |  501  |
| **Total** |      212      |     597      |  809  |
<u>ANSWER:</u>
The data is arranged in a classic **2 × 2 (four-fold or four-cell) contingency table**. This format is universally used in epidemiology and biostatistics to test the association between an exposure or risk factor (Obesity) and a disease outcome (Hypertension). 

From this data, we can calculate several key epidemiological measures to determine the strength and statistical significance of the association between obesity and hypertension. 
### 1. Measures of Association
Depending on whether this study was conducted as a case-control or cohort study, we can estimate the risk using the Odds Ratio or Relative Risk.

**A. Odds Ratio (Cross-Product Ratio)**
If we approach this as a case-control or cross-sectional study, the **Odds Ratio (OR)** is the principal measure used to estimate the strength of the association. It calculates the odds that the diseased group was exposed to the risk factor compared to the healthy group.
*   **Formula:** $OR = \frac{ad}{bc}$
    *   $a$ (Exposed, Diseased) = 110
    *   $b$ (Exposed, Not Diseased) = 198
    *   $c$ (Not Exposed, Diseased) = 102
    *   $d$ (Not Exposed, Not Diseased) = 399
*   **Calculation:** $OR = \frac{110 \times 399}{198 \times 102} = \frac{43890}{20196} \approx 2.17$
*   **Interpretation:** An Odds Ratio of 2.17 means that individuals with hypertension have approximately 2.17 times higher odds of being obese compared to those without hypertension.

**B. Relative Risk (Risk Ratio)**
If the study was a cohort (follow-up) study, we can calculate the exact incidence of the disease and determine the **Relative Risk (RR)**. Relative risk is the ratio of the incidence of the disease among exposed persons to the incidence among non-exposed persons.
*   **Formula:** $RR = \frac{\text{Incidence among exposed}}{\text{Incidence among non-exposed}}$
*   **Incidence in Exposed (Obese):** $110 / 308 = 0.3571$ (or 35.71%)
*   **Incidence in Non-Exposed (Non-Obese):** $102 / 501 = 0.2036$ (or 20.36%)
*   **Calculation:** $RR = \frac{0.3571}{0.2036} \approx 1.75$
*   **Interpretation:** A Relative Risk greater than 1 indicates a positive association. In this case, obese individuals are 1.75 times more likely to develop hypertension compared to non-obese individuals.

**C. Attributable Risk (Risk Difference)**
**Attributable risk (AR)** determines the excess risk of disease in the exposed group and predicts how much disease could be reduced if the exposure were removed.
*   **Formula:** $AR = \frac{\text{Incidence among exposed} - \text{Incidence among non-exposed}}{\text{Incidence among exposed}} \times 100$
*   **Calculation:** $\frac{0.3571 - 0.2036}{0.3571} \times 100 = \frac{0.1535}{0.3571} \times 100 \approx 42.98\%$
*   **Interpretation:** Approximately 43% of hypertension cases among the obese group can be directly attributed to their obesity. 
### 2. Test of Statistical Significance
To determine whether this observed association is real or simply due to chance, we must apply a test of statistical significance. The **Chi-Square ($\chi^2$) test** is a non-parametric test used specifically to test the significance of association between two or more qualitative characteristics (like "Obese/Not Obese" and "Disease/No Disease").

*   **Null Hypothesis:** We start with the assumption that there is no association or independence between obesity and hypertension.
*   **Formula (without Yates' correction for a 2x2 table):** 
    $\chi^2 = \frac{n(ad - bc)^2}{(a+b)(c+d)(a+c)(b+d)}$
*   **Calculation:**
    *   $n$ (Total) = 809
    *   $(ad - bc) = (110 \times 399) - (198 \times 102) = 43890 - 20196 = 23694$
    *   $(ad - bc)^2 = 561,405,636$
    *   Numerator: $809 \times 561,405,636 = 454,177,159,524$
    *   Denominator: $308 \times 501 \times 212 \times 597 = 19,528,028,784$
    *   $\chi^2 = \frac{454,177,159,524}{19,528,028,784} \approx 23.26$
*   **Degrees of Freedom (dof):** In a 2x2 contingency table, $dof = (columns - 1)(rows - 1)$, which is $(2 - 1)(2 - 1) = 1$.
*   **Interpretation:** By referring to the standard Chi-Square probability tables, the critical maximum value of $\chi^2$ at 1 degree of freedom for a 5% level of significance ($P = 0.05$) is 3.841, and at a 1% level ($P = 0.01$) is 6.64. Since the calculated value of 23.26 is vastly higher than 3.841, the null hypothesis is firmly rejected.

**Conclusion:** 
The epidemiological data conclusively demonstrates that there is a **highly statistically significant, positive association between obesity and hypertension**. Obesity significantly increases both the relative risk (1.75 times) and the odds (2.17 times) of an individual experiencing hypertension.

# Problem 10
In a cohort study among 200 alcoholics, 50 have developed cirrhosis. Among 300 non alcoholics, 40 have developed cinhosis. Find out if there is any association between alcohol and cirrhosis. (Table value of xat 0.05 level of significance with 1 degree of freedom is 3.84)
<u>ANSWER:</u>
To find out if there is an association between alcohol consumption and the development of cirrhosis, we must use the **Chi-square ($\chi^2$) test**. This non-parametric test evaluates the significance of association between two qualitative characteristics by comparing observed frequencies with expected frequencies.

**Step 1: Formulate the Hypotheses**
*   **Null Hypothesis ($H_0$):** There is no association between alcohol consumption and cirrhosis (they are independent of each other).
*   **Alternative Hypothesis ($H_1$):** There is a significant association between alcohol consumption and cirrhosis.

**Step 2: Construct a $2 \times 2$ Contingency Table of Observed Frequencies (O)**
A four-cell contingency table is prepared using the actual numbers (not percentages) of the joint occurrence of the two events. 
*   **Total Alcoholics (Exposed):** 200 (50 with cirrhosis + 150 without cirrhosis)
*   **Total Non-Alcoholics (Unexposed):** 300 (40 with cirrhosis + 260 without cirrhosis)

| | Cirrhosis Present | Cirrhosis Absent | Row Total |
| :--- | :--- | :--- | :--- |
| **Alcoholics** | 50 (a) | 150 (b) | 200 (a+b) |
| **Non-alcoholics**| 40 (c) | 260 (d) | 300 (c+d) |
| **Column Total**| 90 (a+c) | 410 (b+d) | **500 (Grand Total)** |

**Step 3: Calculate the Expected Frequencies (E)**
The expected frequency (E) for each cell, assuming there is no association, is calculated using the formula: 
**$E = \frac{\text{Row Total} \times \text{Column Total}}{\text{Grand Total}}$**

*   Expected Cirrhosis in Alcoholics ($E_a$): $\frac{200 \times 90}{500} = 36$
*   Expected No Cirrhosis in Alcoholics ($E_b$): $\frac{200 \times 410}{500} = 164$
*   Expected Cirrhosis in Non-alcoholics ($E_c$): $\frac{300 \times 90}{500} = 54$
*   Expected No Cirrhosis in Non-alcoholics ($E_d$): $\frac{300 \times 410}{500} = 246$

**Step 4: Calculate the Chi-square ($\chi^2$) Value**
The formula for each cell is **$\chi^2 = \frac{(O - E)^2}{E}$**. We then sum the values for all four cells to get the total $\chi^2$ value.

*   Cell a: $\frac{(50 - 36)^2}{36} = \frac{196}{36} = 5.444$
*   Cell b: $\frac{(150 - 164)^2}{164} = \frac{196}{164} = 1.195$
*   Cell c: $\frac{(40 - 54)^2}{54} = \frac{196}{54} = 3.630$
*   Cell d: $\frac{(260 - 246)^2}{246} = \frac{196}{246} = 0.797$

**Total $\chi^2$** = $5.444 + 1.195 + 3.630 + 0.797 =$ **$11.066$**

*(Note: Alternatively, since this is a $2 \times 2$ table, the quick formula $\chi^2 = \frac{n(ad - bc)^2}{(a+b)(c+d)(a+c)(b+d)}$ can be used, which yields $\frac{500(50 \times 260 - 150 \times 40)^2}{200 \times 300 \times 90 \times 410} = \frac{500(7000)^2}{2214000000} \approx 11.066$)*.

**Step 5: Determine Degrees of Freedom and Compare**
The degrees of freedom (DF) for a contingency table are calculated using the formula:
**$DF = (\text{columns} - 1) \times (\text{rows} - 1)$**.
*   $DF = (2 - 1) \times (2 - 1) = 1$

**Conclusion**
We are given that the table value of $\chi^2$ at the 0.05 level of significance with 1 degree of freedom is **3.84**. 

Because our calculated $\chi^2$ value (**11.066**) is much higher than the tabulated value (3.84), **the null hypothesis is rejected**. This means the difference between observed and expected frequencies is highly unlikely to have occurred merely by chance. Therefore, we conclude that **there is a statistically significant association between alcohol consumption and the development of cirrhosis**.