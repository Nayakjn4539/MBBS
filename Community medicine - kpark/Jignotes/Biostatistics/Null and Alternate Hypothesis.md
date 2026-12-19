---
status: pending
tags: []
subject:
topic:
up: 212
Date: 2026-05-03
Time: 19:30
video link:
---
# Hypothesis Testing
Hypothesis testing is a statistical procedure for performing inference testing based on a predefined conjecture about a characteristic of interest in an underlying population. It is fundamentally used to rule out chance or to estimate the probability that an observed difference occurred by chance alone. By employing statistical tests, researchers can determine whether observed variations in sample estimates reflect a real difference in the population or merely sampling variability.

Hypothesis testing is established on proof by contradiction. The process involves setting up two mutually exclusive hypotheses—the Null Hypothesis and the Alternate Hypothesis—and then using statistical formulas to choose between them. 

## The Null and Alternate Hypotheses

**1. Null Hypothesis ($H_0$)**
*   **Definition:** The null hypothesis is a negative hypothesis regarding an experimental result among an underlying population. 
*   **Function:** It functions on the assumption that there is no real difference between the statistic of a sample and the parameter of a population, or between the statistics of two distinct samples. It assumes that any observed difference is solely due to sampling variation or chance.
*   **Application:** When evaluating treatments, it assumes that an intervention or drug has no effect and that outcomes are identical between experimental and control groups. If the calculated test result falls within the zone of acceptance (usually $95\%$ confidence limits), the null hypothesis is accepted.

**2. Alternate Hypothesis ($H_1$ or Study Hypothesis)**
*   **Definition:** The alternate hypothesis is an affirmative hypothesis regarding an experimental result.
*   **Function:** It states that the sample result is significantly different (greater, smaller, or unequal) from the hypothetical value of the population. 
*   **Application:** It is accepted when the null hypothesis is rejected. If the probability of the null hypothesis being true is extremely low (typically $p < 0.05$), the alternate hypothesis is declared likely to be true, meaning the treatment or risk factor has a definitive action or association.

## Errors in Hypothesis Testing

Because hypothesis testing relies on sample data to make inferences about an entire population, it is not flawless and can lead to two main types of errors:
*   **Type I Error ($\alpha$):** Occurs when a hypothesis test declares a study result to be statistically significant, yet the null hypothesis is actually true (i.e., there is no true difference in the population). The significance level (usually $0.05$) represents the maximum tolerable probability of making a Type I error. This error is considered more serious in medical research.
*   **Type II Error ($\beta$):** Occurs when a hypothesis test declares a study result to be statistically non-significant, yet the null hypothesis is actually false (i.e., a true difference exists in the population). 
*   **Power of a Test ($1-\beta$):** This is the probability of rejecting a null hypothesis when a clinically significant difference is indeed present, effectively avoiding a Type II error.

## Types of Hypothesis Tests

Hypothesis tests are broadly categorized based on the type of data (quantitative vs. qualitative), sample size, and whether the data follows a normal (Gaussian) distribution (parametric tests) or not (non-parametric tests).

**1. Z-test**
*   **Use:** Applied to quantitative data for large samples ($N > 30$). 
*   **Function:** Used to test the significance of the difference between a sample mean and a known population mean, or the difference between two independent sample means. 
*   **Formula:** $Z = \frac{\bar{X} - \mu}{SE}$ where $\bar{X}$ is the sample mean, $\mu$ is the population mean, and $SE$ is the standard error. 

**2. Student's t-test**
*   **Use:** Applied to quantitative, normally distributed data for small samples ($N < 30$) because the normal distribution gives biased results for small sample sizes. 
*   **Unpaired t-test:** Compares the means ($\pm$ SD) between two independent groups of individuals. Formula: $t = \frac{\bar{X}_1 - \bar{X}_2}{SE(\bar{X}_1 - \bar{X}_2)}$.
*   **Paired t-test:** Compares the means ($\pm$ SD) of paired data, such as measurements taken on the same group of individuals before and after an intervention. Formula: $t = \frac{\bar{d}}{SE(\bar{d})}$ where $\bar{d}$ is the mean of differences.

**3. Chi-Square Test ($\chi^2$)**
*   **Use:** A non-parametric test used for qualitative, categorical data.
*   **Function:** It has three major applications: testing the significance of proportions, testing the association between two or more qualitative characteristics, and testing the "goodness of fit" of an observed distribution to a theoretical one.
*   **Formula:** $\chi^2 = \sum \frac{(O - E)^2}{E}$ where $O$ is the observed frequency and $E$ is the expected frequency.

**4. Analysis of Variance (ANOVA / F-test)**
*   **Use:** A parametric test used when dealing with more than two sets of quantitative data.
*   **Function:** Compares the mean values ($\pm$ SD) among multiple distinct groups to determine if at least one mean is significantly different from the others. 

**5. Logrank Test**
*   **Use:** Used for censored survival data.
*   **Function:** Compares entire survival curves among different groups (e.g., treatment vs. control) to assess if overall survival in one group is statistically better or worse than the other.

**6. Non-Parametric Tests (Alternative Tests)**
*   **Function:** Used when data is qualitative (percentages, proportions, fractions) or the distribution is not normal.
*   **Sign Test:** Compares proportions in paired data (before and after an intervention).
*   **Wilcoxon Signed Rank Test:** Compares proportions in matched paired data.
*   **Wilcoxon Rank Sum (Mann-Whitney U) Test:** Compares proportions between two unpaired/independent samples.
*   **Kruskal-Wallis Test:** A non-parametric alternative to ANOVA used for testing $\ge 3$ groups.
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
