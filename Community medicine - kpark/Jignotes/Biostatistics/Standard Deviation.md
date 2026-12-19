---
status: pending
tags: []
subject:
topic:
up: 199
Date: 2026-04-24
Time: 23:46
video link:
---
# **Standard Deviation**

Standard deviation (SD) is the most frequently used and statistically appropriate measure of dispersion or variability in biostatistics. It provides a single quantitative value that describes how widely the individual observations in a dataset are spread out or dispersed around their arithmetic mean. 

Technically defined as the **"Root-Mean-Square Deviation,"** standard deviation is the square root of the variance. 

### **How Standard Deviation Functions**

The standard deviation functions by quantifying the average distance of each data point from the mean of the dataset:
*   **Small Standard Deviation:** Indicates that the data points are clustered closely around the mean, showing high consistency and low variability.
*   **Large Standard Deviation:** Indicates that the measurements are widely spread out from the mean, showing high biological or experimental variability.

To calculate the standard deviation, the following steps are systematically applied:
1. Calculate the arithmetic mean of the series.
2. Find the deviation (difference) of each individual observation from the mean.
3. Square each of these deviations (to overcome the issue of positive and negative signs canceling each other out).
4. Add all the squared deviations together to obtain the "sum of squares."
5. Divide this sum of squares by the number of observations (or $n-1$) to find the average squared deviation, known as the **variance**.
6. Take the positive square root of the variance to obtain the standard deviation in the original units of measurement.

### **Types of Standard Deviation and Their Formulas**

Standard deviation is categorized based on whether the data represents an entire population or a sample drawn from that population, as well as how the data is grouped.

**1. Population Standard Deviation ($\sigma$)**
When data is collected from every single member of a defined universe or population, the population standard deviation is calculated. 
*   **Formula:** $\sigma = \sqrt{\frac{\sum (x - \mu)^2}{N}}$
    *   $x$ = individual observation
    *   $\mu$ = population mean
    *   $N$ = total number of observations in the population

**2. Sample Standard Deviation ($s$ or $SD$)**
In medical statistics, it is rarely possible to measure an entire population, so researchers rely on a randomly selected sample. For samples, the sum of squares is divided by $n - 1$ instead of $n$. This denominator ($n - 1$) is known as the "degrees of freedom" and provides an unbiased estimate of the true population variance.
*   **Formula for Ungrouped Data:** 
$$s = \sqrt{\frac{\sum (x - \bar{x})^2}{n - 1}}$$ above formula if n>30
$$s = \sqrt{\frac{\sum (x - \bar{x})^2}n}$$
above formula if n<30
    *   $x$ = individual observation
    *   $\bar{x}$ = sample mean
    *   $n$ = number of observations in the sample

**3. Standard Deviation for Grouped Data**
When dealing with large datasets presented in a frequency distribution table, calculations incorporate the frequency of observations in each class interval and the midpoint of that class.
*   **Formula:** $s = \sqrt{\frac{\sum m^2f - \frac{(\sum mf)^2}{n}}{n - 1}}$
    *   $m$ = midpoint of the class interval
    *   $f$ = frequency of the class
    *   $n$ = total sum of frequencies ($\sum f$)

### **What Standard Deviation is Used For**

Standard deviation serves several critical functions in research, clinical practice, and epidemiology:

*   **Summarizing Variation:** It summarizes the biological or experimental deviation within a large distribution into a single manageable figure.
*   **Defining Normal Limits:** It is used to define the normal limits of biological characteristics (e.g., normal blood pressure, height, or pulse rate ranges).
*   **Identifying Real vs. Chance Differences:** It helps investigators decide whether the deviation of a particular observation from the mean is a natural biological chance or a real (potentially pathological) abnormality.
*   **Calculating Standard Error (SE):** SD is required to calculate the Standard Error of the Mean ($SE = \frac{SD}{\sqrt{n}}$). The SE is then used to determine if the difference between two sample means is statistically significant or merely due to sampling variation.
*   **Determining Sample Size:** SD is a prerequisite for calculating the appropriate sample size needed to achieve valid conclusions in a research study.
*   **Comparing Relative Variability:** It is used to calculate the **Coefficient of Variation (CV)** ($CV = \frac{SD}{Mean} \times 100$). This allows researchers to compare the dispersion of two completely different sets of measurements (e.g., comparing the variability of height in cm to blood pressure in mmHg).
*   **Calculating Z-scores:** SD is used to calculate standard scores ($Z = \frac{x - \mu}{\sigma}$), which indicate exactly how many standard deviations an observation is above or below the mean. 

### **Standard Deviation in the Normal Distribution Curve**

The true meaning and utility of standard deviation are best appreciated when applied to a Gaussian (Normal) Distribution curve—a symmetrical, bell-shaped distribution where the mean, median, and mode coincide. 

Standard deviation acts as a specific unit of distance from the mean on the baseline of this curve, establishing strict probability rules:
*   **Mean $\pm$ 1 SD ($\mu \pm 1\sigma$):** Covers approximately **68.27%** of all observations.
*   **Mean $\pm$ 2 SD ($\mu \pm 2\sigma$):** Covers approximately **95.45%** of all observations (clinically defining the "normal range").
*   **Mean $\pm$ 3 SD ($\mu \pm 3\sigma$):** Covers approximately **99.73%** of all observations.

Therefore, if an individual's measurement falls beyond $\pm 2 SD$, there is less than a 5% probability that the value is a normal biological variation. Values beyond $\pm 3 SD$ are highly unusual (less than 1% probability) and are strongly indicative of a pathological state or a significant external factor.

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
