---
status: pending
tags: []
subject:
topic:
up: 213
Date: 2026-05-03
Time: 19:34
video link:
---
# P-Values

## What is a P-Value?

In statistical hypothesis testing, a **P-value** (probability value) is defined as the probability of observing a particular sample result, or a more extreme result, assuming that the null hypothesis regarding the underlying population is entirely true, and that any observed differences are due to sampling variation (chance) alone. 

Simply put, the P-value relates the findings obtained from a specific sample of people back to a theoretically infinite population, helping you determine how likely your observed results are if there is actually no real effect or difference in the real world.

## How P-Values Function

The function and calculation of a P-value rely on the principles of proof by contradiction in statistics:
*   **Formulating Hypotheses:** The process requires constructing a preconceived **null hypothesis** ($H_0$), which typically assumes there is no true difference, effect, or association in the population. Alongside this, an **alternative hypothesis** ($H_1$ or $H_A$) is formulated, proposing that a real difference or association does exist.
*   **Probability Calculation:** You conduct the experiment and calculate the P-value using known mathematical properties of sampling, without needing to know the true population value. The P-value essentially asks: *"If the null hypothesis is true, what is the probability of getting these sample data, or data more extreme?"*.
*   **Factors Influencing the Score:** The size of the P-value is mathematically influenced by two main characteristics of your sample:
    1.  **Sample Size ($N$):** A larger sample size will generate a lower P-value, assuming the effect remains the same.
    2.  **Variance ($\sigma^2$):** A smaller variance (tighter clustering of data) will also generate a lower P-value.

## What P-Values are Used For

P-values are primarily used to determine **statistical significance**—whether an observed association or difference should lead to the rejection of the null hypothesis:
*   **Testing Significance against a Threshold ($\alpha$):** A threshold value, known as the level of significance (commonly set at $0.05$), is used to judge the validity of experimental results. 
*   **Rejecting the Null Hypothesis:** If the calculated P-value is less than or equal to this threshold (e.g., $P \le 0.05$), the null hypothesis is rejected, and the alternative hypothesis is declared to likely be true. This implies that the result is "statistically significant" and unlikely to have occurred by chance alone.
*   **Accepting the Null Hypothesis:** If the P-value is larger than the threshold (e.g., $P > 0.05$), it suggests that the observed results could easily occur by chance alone under the null hypothesis, so the null hypothesis cannot be rejected.

## Types of P-Values (Hypothesis Tests)

P-values are categorized based on whether the alternative hypothesis specifies a *direction* of the expected difference.

*   **Two-Sided (Two-Tailed) P-Values:**
    *   Almost all P-values reported in standard literature are two-sided. 
    *   A two-tailed test evaluates whether a sample mean or proportion is significantly different from another, *without specifying whether it is higher or lower*. 
    *   The phrase "more extreme values" refers to values that are either greater than the sample result *or* less than the opposite result, meaning the 5% rejection region ($\alpha = 0.05$) is split across both ends (tails) of the distribution curve (2.5% at each extreme).
*   **One-Sided (One-Tailed) P-Values:**
    *   A one-tailed test specifically evaluates whether a result is strictly larger *or* strictly smaller than what can occur by chance. 
    *   Because it excludes one end of the statistical scale based on theoretical grounds, the entire significance level (e.g., 5%) is placed in a single tail of the distribution. 
    *   If you specifically want to know if one drug is strictly *better* than another (rather than just *different*), a one-tailed test might be used. 

## Limitations to Keep in Mind

While highly useful, P-values must be interpreted with caution:
*   **No Information on Effect Size:** A P-value provides no direct information regarding the actual size, magnitude, or clinical importance of an association. A very small P-value might be found for a clinically irrelevant difference if the sample size is extremely large.
*   **No Special Meaning to $0.05$:** The $0.05$ threshold is merely a convention indicating a 5% chance of falsely rejecting a true null hypothesis (a Type I error). It does not inherently prove that a treatment works.
*   **Cannot Evaluate Confounding:** P-values and confidence intervals relate only to sampling error; they are not useful for assessing whether a study's results are influenced by confounding characteristics.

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
