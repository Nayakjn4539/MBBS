---
status: pending
tags: []
subject:
topic:
up: 205
Date: 2026-04-26
Time: 21:09
video link:
---
# Z Score
A Z-score, also known as a standard score, relative deviate, or standard normal variate, is a statistical measure utilized in normal probability distributions. It indicates how much a specific observation or value deviates from the mean of the group, measured in units of standard deviation (SD). By converting raw data into Z-scores, a random variable is standardized—meaning it is adjusted so that the mean of the distribution becomes exactly zero and its standard deviation becomes 1.
### How Z-Scores Function
Z-scores function by transforming a normal distribution into a Standard Normal Distribution, represented mathematically as $Z \sim N(0, 1^2)$. The Standard Normal Curve has a total area of 1, a mean of 0, and a standard deviation of 1. 

The Z-score calculates the exact distance of an individual value ($X$) from the mean ($\mu$ or $\bar{X}$) by dividing that distance by the standard deviation ($\sigma$ or $SD$). 

The formulas to calculate a Z-score are:
*   For a population: $Z = \frac{X - \mu}{\sigma}$
*   For a sample: $Z = \frac{X - \bar{X}}{SD}$

Where:
*   $X$ = The continuous normal random variable (the individual observation)
*   $\mu$ (or $\bar{X}$) = The mean value of the distribution
*   $\sigma$ (or $SD$) = The standard deviation

### Types of Z-Scores
Z-scores are classified based on their placement relative to the mean of the curve. There are three types of Z-scores based on their mathematical sign:

*   **Positive Z-score (+Z):** A positive Z-score indicates that the observed value ($X$) is larger (more) than the mean ($\mu$). The value is positioned to the right of the mean on the normal curve by the amount of $Z\sigma$.
*   **Negative Z-score (-Z):** A negative Z-score indicates that the observed value ($X$) is smaller (less) than the mean ($\mu$). The value is positioned to the left of the mean on the normal curve.
*   **Zero Z-score ($Z = 0$):** A Z-score of exactly zero indicates that the observed value ($X$) is exactly equal to the mean ($\mu$).

### What Z-Scores are Used For
Z-scores have several practical and critical applications in biostatistics, epidemiology, and clinical medicine:

*   **Calculating Probabilities and Percentiles:** Z-scores are used in conjunction with the Unit Normal Distribution (UND) table to find the percentage of an area or the probability of observations falling beyond or within certain limits. For example, you can calculate what percentage of a population will exceed a certain biological measurement. Conversely, standard normal distributions can be used to compute specific percentiles using the rearranged formula: $X = \mu + Z\sigma$ (where $Z$ is the value from the normal distribution for the desired percentile).
*   **Assessing Child Growth and Nutritional Status:** Z-scores are heavily utilized in pediatrics to assess how far a child's growth is relative to a standard. Under the World Health Organization (WHO) Child Growth Standards, an underweight or stunted child is diagnosed if their weight-for-age or height-for-age Z-score is at least two standard deviations ($-2$ SD) below the median. Furthermore, a cut-off of $-3$ Z-scores for weight-for-height is used to formally diagnose severe acute malnutrition (SAM). Any measurement at least 2 SD away from the mean is considered too far away to be normal.
*   **Hypothesis Testing (The Z-Test):** Z-scores are the foundation of the Z-test, a statistical significance test used for large samples (usually where the sample size $n > 30$). When testing hypotheses about sampling variability, the Z-score does not use the standard deviation; instead, it uses the Standard Error (SE). The Z-score formula for testing becomes: $Z = \frac{\text{Observed difference}}{SE}$. This allows researchers to test the significance of the difference between a sample mean and a known population mean, or between two independent sample means (or proportions).
*   **Defining the Limits of Normalcy:** In medicine, the normal range of a biological characteristic (like blood pressure or pulse rate) is generally defined as the mean $\pm 2$ SD, which corresponds to a Z-score of $\pm 1.96$ and covers roughly 95% of the values. Z-scores beyond $\pm 3$ (covering 99.73% of values) are considered extremely rare and may denote pathological variation.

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
