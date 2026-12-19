---
status: pending
tags: []
subject:
topic:
up: 197
Date: 2026-04-24
Time: 23:25
video link:
---
# Variance
Variance is a fundamental measure of variability or dispersion in biostatistics that estimates how far apart the data points in a distribution are located from the "typical" or mean value. It is technically defined as the "mean-squared deviation," which represents the average of the squared differences of individual measurements from the mean. 

Because it squares the deviations, variance ensures that positive and negative variations from the mean do not cancel each other out, while also giving proportionally greater weight to extreme values (outliers). 

### How Variance Functions

The process of calculating variance involves the following steps:
*   First, calculate the arithmetic mean of the distribution.
*   Go through each individual value and compute its deviation (distance) from the mean.
*   Square each of these deviations to eliminate negative signs.
*   Sum up all the squared deviations to get the "sum of squares".
*   Divide this sum by the total number of observations (or the number of observations minus one, depending on the type) to find the average squared deviation, which is the variance.

### Types of Variance

Variance is primarily categorized based on whether the data represents an entire population or just a sample. The formulas and notations differ slightly between the two:

*   **Population Variance ($\sigma^2$):** This is calculated when you have data for the entire target universe or population. It is denoted by the Greek letter sigma squared ($\sigma^2$). Here, the sum of squared deviations is divided by the total number of items in the population ($N$).
*   **Sample Variance ($s^2$ or Var):** This is used when you are dealing with a smaller sample drawn from a larger population. The sum of squared deviations is divided by $n - 1$ (the total number of observations minus one). The denominator $n - 1$ is known as the "degrees of freedom," and dividing by it provides an unbiased estimate of the true population variance. 

Additionally, variance calculation methods differ depending on whether the data is grouped or ungrouped:
*   **Ungrouped Data Variance:** Used for raw, individual data points.
*   **Grouped Data Variance:** Used when data is compiled into a frequency distribution table. It incorporates the class frequency ($f$) and the midpoint of the class ($m$).

### Mathematical Formulas for Variance

**For Ungrouped Data:**
*   Population Variance: $\sigma^2 = \frac{\sum (X - \mu)^2}{N}$
*   Sample Variance: $s^2 = \frac{\sum (X - \bar{X})^2}{n-1}$

**For Grouped Data:**
*   Population Variance: $\sigma^2 = \frac{\sum f(m - \mu)^2}{N}$
*   Sample Variance: $s^2 = \frac{\sum f(m - \bar{X})^2}{n-1}$

*(Where $X$ = individual value, $\mu$ = population mean, $\bar{X}$ = sample mean, $N$ = total population size, $n$ = sample size, $f$ = frequency, and $m$ = midpoint of the class).*

**For Binomial Probability Distributions:**
*   Variance is defined by its parameters $n$ and $p$, calculated as $\sigma^2 = npq$ (where $p$ is the probability of success, and $q = 1 - p$ is the probability of failure). In a binomial probability distribution, the variance is a unique characteristic because it is always less than the mean.

### What is Variance Used For?

Variance is a critical stepping stone and underlying parameter for many biostatistical methods:
*   **Deriving Standard Deviation (SD):** The most direct use of variance is to calculate the standard deviation, which is simply the positive square root of the variance ($SD = |\sqrt{Variance}|$). The SD is more easily interpretable because it returns the dispersion to the same units as the original measurements. 
*   **Analysis of Variance (ANOVA):** Variance is the foundational concept behind the ANOVA test, which is used to determine if there is a statistically significant difference among the means of three or more groups. ANOVA splits the data into "variance between the classes" and "variance within the classes".
*   **Testing Homogeneity (F-test):** Variance is used in Fisher's F-test (Variance Ratio test) to compare the variances of two samples. This checks whether two samples have homogeneous variances, which is a required assumption before performing other tests like the Student's t-test.
*   **Calculating Standard Error:** In sampling distributions, the variance of sample values helps to determine the standard error, highlighting how far a sample mean is likely to differ from the true population mean by chance.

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
