---
status: pending
tags: []
subject:
topic:
up: 220
Date: 2026-05-03
Time: 22:09
video link:
---
# Degrees Of Freedom

**What are Degrees of Freedom?**
* Degrees of freedom (often abbreviated as $df$, $d.f.$, or $dof$) refer to the number of observations in a dataset that can freely vary once the statistical parameters have been estimated. 
* In mathematical terms, it is the quantity in the denominator that is typically one less than the independent number of observations in a sample, and it is used in preference to the raw sample size.
* Fundamentally, they represent the count of independent values within a dataset.

**How they Function and What they are Used For**
* **Providing Unbiased Estimates:** When calculating the variance or standard deviation of a sample, dividing the sum of squared deviations by the degrees of freedom ($n - 1$) rather than the total number of observations ($n$) provides an unbiased estimate of the population variance.
* **Determining Statistical Significance:** Degrees of freedom are essential for interpreting tests of significance, such as the Student's $t$-test, Chi-square ($\chi^2$) test, or correlation tests. The computed $df$ is used to reference published probability tables, allowing you to find the critical value of a test statistic, determine the $p$-value, and establish the level of significance.
* **Compensating for Restrictions:** Degrees of freedom account for mathematical restrictions placed on a dataset. For instance, when attempting to fit an observed frequency distribution to a theoretical normal distribution, degrees of freedom are lost to compensate for restrictions like the total frequency, mean, and standard deviation.

**Types of Degrees of Freedom by Statistical Test**
The formula to calculate degrees of freedom changes depending on the specific statistical test and study design being used:

* **Standard Deviation / Variance:**
  * **Formula:** $df = n - 1$
  * $n$ represents the total number of independent measurements or observations in the series.
* **Paired Student's $t$-test (or single-sample $t$-test):**
  * **Formula:** $df = n - 1$
  * $n$ is the total number of paired observations or the number of units in the single sample.
* **Unpaired Student's $t$-test (two independent samples):**
  * **Formula:** $df = n_1 + n_2 - 2$. *(Note: One source alternately lists this as $df = (n_1 + n_2) - 1$).*
  * $n_1$ and $n_2$ represent the number of observations in each of the two independent series being compared.
* **Chi-square ($\chi^2$) Test for Association (Contingency Tables):**
  * **Formula:** $df = (c - 1)(r - 1)$
  * $c$ represents the number of vertical columns and $r$ represents the number of horizontal rows in the contingency table. 
* **Chi-square ($\chi^2$) Test for Goodness of Fit:**
  * **Formula:** $df = k - 1$
  * $k$ indicates the number of classes or categories in the sample on which the observations are made.
* **Correlation Coefficient:**
  * **Formula:** $df = n - 2$
  * $n$ represents the number of paired measurements of the two continuous variables being evaluated.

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
