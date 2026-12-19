---
status: pending
tags: []
subject:
topic:
up: 196
Date: 2026-04-24
Time: 21:40
video link:
---
# Range as a Measure of Variability

**Range** is by far the simplest measure of dispersion (or variability) used in biostatistics to quantify the spread of individual observations around the mean in a given sample. While averages measure the central tendency of data, the range is fundamental in defining the absolute boundaries within which a set of biological or clinical data points falls.

## What is Range and How Does it Function?

The range identifies the total distance or spread between the extreme ends of a dataset. 

*   **Ungrouped Data Calculation:** For a simple series of individual observations, the range is defined as the mathematical difference between the highest (maximum) and lowest (minimum) figures in a given sample.
    *   **Formula:** $Range = X_{max} - X_{min}$
    *   **Example:** If the diastolic blood pressure readings of a sample of 10 individuals are 83, 75, 81, 79, 71, 90, 75, 95, 77, and 94 mmHg, the highest value is 95 and the lowest is 71. The range is calculated as $95 - 71 = 24$ (or expressed simply as 71 to 95).
*   **Grouped Data Calculation:** When data is compiled into frequency distribution tables with class intervals, the range is taken as the difference between the mid-points of the two extreme categories (the highest and lowest classes).

#### Uses of Range in Medical Practice

*   **Defining Normal Biological Limits:** Variability is a natural biological characteristic, meaning no single measurement defines normality. The range is used to define the accepted "normal limits" of physiological characteristics. For instance, it establishes that normal systolic blood pressure is bounded between 100 and 140 mmHg, fasting blood sugar between 80 and 120 mg/dL, and the normal menstrual cycle between 21 and 34 days.
*   **Clinical Diagnostics:** Observations that fall within the defined range are typically considered normal, while measurements falling outside these extreme limits are flagged as abnormal or pathological, prompting physicians to investigate the underlying causes.
*   **Simplicity of Application:** Because it is highly intuitive and easy to calculate, the range is usually employed as a quick measure of variability in everyday medical practice, particularly by those who may have limited knowledge of complex statistical methods.

#### Limitations of the Range

Despite its usefulness in defining physiological limits, the range is considered statistically weak and **not a very satisfactory measure of dispersion** for research data. 
*   **Ignores Data Distribution:** It relies exclusively on the two extreme values (the absolute highest and lowest observations) and completely ignores the distribution, frequency, and concentration of all other observations lying between those extremes. 
*   **Highly Sensitive to Outliers:** A single unusual observation (e.g., one exceptionally tall individual in a sample) can artificially inflate the range, making it misrepresentative of the true spread of the group.
*   **Lacks Probability Insights:** The range does not provide statistical probability. For example, knowing the range of blood pressure does not inform a physician about the exact statistical chances or probability of a specific blood pressure reading (like 135 mmHg) being normal for a specific population.

---

### Types of Range

To overcome the limitations of the simple range, statisticians use variations of the range that focus on specific quantiles (percentiles) of the data, which are much less affected by extreme outliers. 

#### 1. Interquartile Range (IQR)

The interquartile range isolates the core of the dataset, specifically the middle 50% of the observations. 
*   **Definition:** It is the range between the first quartile ($Q_1$, or the 25th percentile) and the third quartile ($Q_3$, or the 75th percentile) of a distribution. $Q_1$ divides the lower 25% of the data, while $Q_3$ bounds the upper 25%.
*   **Formula:** $IQR = Q_3 - Q_1$
*   **Function:** By cutting off the lowest 25% and highest 25% of the values, the IQR effectively eliminates extreme outliers, providing a much more stable and reliable measure of variability for the bulk of the population.

#### 2. Semi-interquartile Range (Quartile Deviation)

The semi-interquartile range, sometimes referred to as the quartile deviation, is a direct derivative of the interquartile range and serves as a slightly better measure of dispersion around the median than the full range.
*   **Definition:** It is exactly half of the interquartile range. It takes into account only the middle half of the data lying between $Q_1$ and $Q_3$.
*   **Formula:** $Q = \frac{Q_3 - Q_1}{2}$
*   **Function and Interpretation:** This metric describes how densely the central data points are clustered. **If the semi-interquartile range (Q) is large**, it indicates that there is a wide scatter or dispersion in the middle 50% of the data. **If Q is small**, it reveals a strong concentration or clustering of observations close to the median.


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
