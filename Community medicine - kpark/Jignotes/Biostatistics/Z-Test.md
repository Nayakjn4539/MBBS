---
status: pending
tags: []
subject:
topic:
up: 216
Date: 2026-05-03
Time: 21:08
video link:
---
# Z Test
A Z-test is a statistical test of significance used to determine if the observed difference between a sample estimate and a population parameter (or between two different sample estimates) is real or simply due to chance. In a Z-test, the magnitude of the deviation is measured in terms of the Standard Error (SE) rather than the Standard Deviation (SD), and the resulting ratio is called the Z-score or standard normal deviate. Because the test is based on the standard normal distribution, it relies on the properties of the normal curve, which assumes data is bilaterally symmetrical and bell-shaped with the mean, median, and mode coinciding at the center.

### Prerequisites for Applying a Z-Test

Before you can appropriately apply a Z-test, four essential prerequisites must be met:
*   **Random Sampling:** The sample or samples must be randomly selected from the population.
*   **Quantitative or Qualitative Data:** The test can be applied to quantitative data (using means) or qualitative, binomial data (using proportions).
*   **Normal Distribution:** The variable under study is assumed to follow a normal distribution within the population.
*   **Large Sample Size:** The sample size must generally be larger than 30 ($n > 30$) because the distribution of sample means closely approximates a normal curve for large samples. However, a Z-test can still be applied to a sample smaller than 30 if the standard deviation ($\sigma$) of the population is already known.

### How the Z-Test Functions

*   **Establishing the Null Hypothesis ($H_0$):** The test begins with the assumption that there is no real difference between the values being compared, meaning any observed difference is purely due to sampling variability (chance).
*   **Calculating the Z-score:** The Z-score represents the distance of your observed value from the hypothetical mean, measured in units of Standard Error. The basic mathematical premise is:
    $Z = \frac{\text{Observed Difference}}{\text{Standard Error (SE)}}$
*   **Comparing with Critical Values:** Once calculated, the Z-score is compared against established probabilities in the standard normal distribution table. 
    *   If the Z-score falls between $-1.96$ and $+1.96$, the difference is within the 95% confidence limit; the difference is deemed insignificant (due to chance), and the null hypothesis is accepted.
    *   If the Z-score exceeds $+1.96$ or is less than $-1.96$, the probability of such a difference occurring by chance is less than 5% ($P < 0.05$). The difference is considered statistically significant, and the null hypothesis is rejected.
    *   A Z-score exceeding $\pm 2.58$ indicates a highly significant difference ($P < 0.01$), meaning the result would occur by chance less than 1 time in 100.

### Types of Z-Tests
Z-tests can be broadly categorized into tests for means, tests for proportions, and by their directionality (tails).
#### 1. Z-Tests for Means
These are used for continuous, quantitative variables (like weight, height, or blood pressure).
*   **Z-Test for a Single Mean:** Evaluates whether a sample mean ($\bar{X}$) is significantly different from a known population mean ($\mu$).
    *   **Formula:** $Z = \frac{\bar{X} - \mu}{SE_{\bar{X}}}$.
    *   Where the Standard Error of Mean ($SE_{\bar{X}}$) is computed as $\frac{\sigma}{\sqrt{n}}$ or $\frac{s}{\sqrt{n}}$.
*   **Z-Test for Difference Between Two Means:** Evaluates whether the means of two large, independent samples ($\bar{X}_1$ and $\bar{X}_2$) differ significantly from each other, or if they could be from the same population.
    *   **Formula:** $Z = \frac{\bar{X}_1 - \bar{X}_2}{SE_{(\bar{X}_1 - \bar{X}_2)}}$.
    *   Where the Standard Error of Difference is calculated as $SE_{(\bar{X}_1 - \bar{X}_2)} = \sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}$ (using sample standard deviations $s_1$ and $s_2$).
#### 2. Z-Tests for Proportions
These are used for qualitative data where an attribute is present or absent (e.g., success/failure, diseased/healthy), expressed as percentages or proportions.
*   **Z-Test for a Single Proportion:** Tests the significance of the difference between an observed sample proportion ($p$) and a known population proportion ($P$).
    *   **Formula:** $Z = \frac{p - P}{SE_p}$.
    *   Where the Standard Error of Proportion is $SE_p = \sqrt{\frac{PQ}{n}}$ ($Q$ being $1 - P$).
*   **Z-Test for Difference Between Two Proportions:** Used to test if the observed difference between the proportions of two separate samples ($p_1$ and $p_2$) is statistically significant.
    *   **Formula:** $Z = \frac{p_1 - p_2}{SE_{(p_1 - p_2)}}$.
    *   Where the Standard Error of Difference is $SE_{(p_1 - p_2)} = \sqrt{\frac{p_1 q_1}{n_1} + \frac{p_2 q_2}{n_2}}$.
#### 3. Classification by Tails (Directionality)
*   **Two-Tailed Z-Test:** Applied when you want to determine if there is *any* significant difference—whether it is higher or lower—without specifying the direction. In this test, the 5% rejection region (level of significance) is divided equally at both extremes of the normal curve (2.5% on each tail), corresponding to $\pm 1.96$ SE.
*   **One-Tailed Z-Test:** Applied when the investigator specifically hypothesizes that a result will be exclusively *larger* or exclusively *smaller* than what can occur by chance. Because one end of the scale is excluded on theoretical grounds, the entire 5% level of significance is concentrated on a single tail of the distribution.

---
## Why 1.96?
In statistics, and particularly when performing a Z-test, the number **1.96** is the exact critical value or Z-score that corresponds to the **95% confidence level** or the **5% level of significance ($P = 0.05$)**. 

When evaluating the results of a study, researchers typically set a 5% threshold (or maximum tolerable probability) for a Type I error, meaning they are willing to accept a 5% probability that an observed difference happened purely by chance. In a standard normal distribution, exactly 95% of the sample values will fall within $\pm 1.96$ standard errors of the mean. Therefore, any observed value that lies beyond $\pm 1.96$ standard errors is considered statistically significant because it has less than a 5% chance of occurring naturally.
### Why 1.96 and Not 2?
You will frequently see textbooks or instructors use the number "2" as a simplified rule of thumb, stating that 95% of normally distributed data falls within $\pm 2$ standard deviations from the mean. However, **2 is an approximation, whereas 1.96 is mathematically exact**. 

*   **If you use exactly 1.96:** The limits of $\text{Mean} \pm 1.96 \text{ SD}$ capture precisely **95.00%** of the observations. This leaves exactly 5% of the observations in the extreme tails.
*   **If you use exactly 2.00:** The limits of $\text{Mean} \pm 2 \text{ SD}$ actually capture **95.44% to 95.45%** of the observations. This leaves only about 4.55% of the values in the extremes, which does not perfectly align with the standard 5% significance level. 

In everyday clinical practice and rough manual calculations, the approximate value of 2 is often used for ease. However, for precise statistical analysis and hypothesis testing, 1.96 must be used to maintain exactly a 5% level of significance. 
### How is 1.96 Derived?
The value of 1.96 is derived directly from the mathematical properties of the **Standard Normal Distribution** (also known as the Gaussian curve). 

A standard normal curve is perfectly bell-shaped and bilaterally symmetrical, meaning that 50% of the values lie above the mean and 50% lie below the mean. The total area under the entire curve is considered to be 1 (or 100%). To find the exact Z-score that bounds the middle 95% of the data, statisticians use the **Unit Normal Distribution (UND) Table**, which calculates the area under the curve beyond specific standard deviations. 

Here is how the derivation works mathematically:
1.  **Setting the Goal:** We want to find the Z-score that keeps exactly 95% ($0.95$) of the area in the middle of the curve. 
2.  **Splitting the Difference:** Because the curve is symmetrical, the remaining 5% ($0.05$) that falls outside this middle section must be divided equally into the two extreme ends (tails) of the curve. Therefore, we need 2.5% ($0.025$) of the area in the far right tail and 2.5% ($0.025$) in the far left tail.
3.  **Using the Unit Normal Distribution Table:** We look at the UND table to find which Z-score corresponds to a single-tail area of $0.0250$. 
4.  **Finding the Intersect:** If you look at the Z-score row for **1.9** on the extreme left of the table and read across to the column headed by **0.06**, the precise area given is **0.0250**.
5.  **The Conclusion:** A Z-score of exactly $1.96$ leaves $0.0250$ (2.5%) of the distribution's area in the right tail beyond $+1.96$. By symmetry, a Z-score of $-1.96$ leaves $0.0250$ (2.5%) in the left tail. Adding these two tails together ($2.5\% + 2.5\%$) equals 5%. Therefore, the area trapped between $-1.96$ and $+1.96$ is exactly 95%.

### Summary in the Context of Hypothesis Testing
When you perform a Z-test, you calculate a Z-score for your data. You then compare your calculated Z-score to the critical threshold of $1.96$. 
*   **Zone of Acceptance:** If your calculated Z-score falls between $-1.96$ and $+1.96$, your result is considered part of the expected 95% variation. The null hypothesis is accepted because the difference is likely just due to chance.
*   **Zone of Rejection:** If your calculated Z-score is greater than $+1.96$ or less than $-1.96$, your result falls into the rare 5% zone. The null hypothesis is rejected, and your finding is declared **statistically significant** at the 5% level ($P < 0.05$).
---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
