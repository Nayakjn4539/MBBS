---
status: pending
tags: []
subject:
topic:
up: 211
Date: 2026-05-03
Time: 19:17
video link:
---
# Standard Error
If repeated samples are drawn from the same population or universe, the statistical results (such as the mean or proportion) obtained from one sample will naturally differ to some extent from the results of another sample. This natural variation from sample to sample, or between a sample and the total population, is known as "sampling error" or "sampling variation". 

If a frequency distribution of all these sample means is created, they will follow a normal distribution roughly centered around the true population mean. The standard deviation of this distribution of sample means is called the **Standard Error (SE)**. In biostatistics, the standard error is fundamentally a unit that measures chance variation or statistical error. It is important to note that standard error measures natural biological variability of samples and does not imply a "mistake" or an observer error.

## How Standard Error Functions

The magnitude of the standard error depends primarily on two factors:
*   **The natural variability of the observations:** This is measured by the standard deviation ($s$ or $\sigma$) of the sample. A larger standard deviation indicates a greater spread of individual values, which results in a larger standard error.
*   **The size of the sample ($n$):** Standard error varies inversely with the square root of the sample size. As the size of the sample increases, the sampling error will decrease, yielding a more precise estimate of the population parameter. For instance, if the sample size is increased 100 times, the standard error is reduced to one-tenth of its original value.

## Uses of Standard Error

Standard error is widely utilized in medical statistics and research for several critical purposes:
*   **Establishing Confidence Limits:** SE helps define the confidence limits (or confidence intervals) within which the true population mean or proportion is expected to lie. For example, approximately 95% of sample means lie within the range of the sample mean $\pm 1.96 SE$ (often rounded to $\pm 2 SE$).
*   **Testing Null Hypotheses (Significance Testing):** It allows researchers to judge whether an observed difference is merely due to chance or due to some external factor, like a drug's effect. If an observed difference is greater than roughly twice the standard error ($1.96 SE$), it is considered statistically significant at the 5% level ($P < 0.05$).
*   **Comparing Samples to Known Populations:** It helps determine if a drawn sample truly belongs to a known population universe. 
*   **Determining Sample Size:** SE is utilized before conducting an experiment to calculate the appropriate sample size required to reach valid conclusions within a specified allowable error and desired confidence limits.

## Types of Standard Error

Standard error can be calculated for different sample statistics. Below are the primary types and their respective formulas:

*   **Standard Error of the Mean ($SE_{\bar{X}}$):**
    This measures the chance difference between a sample mean and the true population mean. It is the most frequent measure of sampling variability.
    *   **Formula:** $SE_{\bar{X}} = \frac{s}{\sqrt{n}}$ or $\frac{\sigma}{\sqrt{n}}$
    *   *Where:* $s$ or $\sigma$ = standard deviation, and $n$ = sample size.

*   **Standard Error of Proportion ($SEP$):**
    Used for qualitative data (e.g., cured vs. not cured, vaccinated vs. unvaccinated) to measure chance variation in the proportions of a characteristic from sample to sample. 
    *   **Formula:** $SEP = \sqrt{\frac{pq}{n}}$
    *   *Where:* $p$ is the proportion/percentage of the positive attribute, $q = 1 - p$ (the alternate attribute), and $n$ is the sample size.

*   **Standard Error of Difference Between Two Means:**
    This measures the likelihood of chance difference between the means of two distinct samples. It is widely used to compare an experimental group against a control group (e.g., comparing blood pressure reduction between two drugs).
    *   **Formula:** $SE_{\bar{X}_1 - \bar{X}_2} = \sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}$
    *   *Where:* $s_1^2$ and $s_2^2$ are the variances of the two samples, and $n_1$ and $n_2$ are their respective sample sizes.

*   **Standard Error of Difference Between Two Proportions:**
    Applied to qualitative data to test if the observed difference between the proportions of two samples is statistically significant or merely due to chance.
    *   **Formula:** $SE_{p_1 - p_2} = \sqrt{\frac{p_1 q_1}{n_1} + \frac{p_2 q_2}{n_2}}$
    *   *Where:* $p_1, p_2$ are the proportions in the two samples, $q_1, q_2$ are their complements, and $n_1, n_2$ are the sample sizes.

*   **Standard Error of Estimate ($S_e$):**
    Used in linear regression analysis, it summarizes the variability or scatter of the actual measurements around the fitted regression line (the predicted values). 
    *   **Formula:** $S_e = \sqrt{\frac{\sum(Y - Y_c)^2}{n - 2}}$
    *   *Where:* $Y$ is the actual observed value, $Y_c$ is the expected/calculated value from the regression line, and $n$ is the number of paired observations.

*   **Other Types:**
    There are also specific standard errors calculated for other statistical parameters, such as the **Standard Error of Correlation Coefficient** and the **Standard Deviation of Regression Coefficient**, which help measure the significance of relationships between continuous variables.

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
