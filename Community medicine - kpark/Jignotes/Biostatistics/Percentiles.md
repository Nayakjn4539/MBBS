---
status: pending
tags: []
subject:
topic:
up: 195
Date: 2026-04-24
Time: 15:06
video link:
---
# Percentiles 

While averages (like the mean, median, and mode) are measures of central tendency that locate the center of a data distribution, **percentiles** (also known as quantiles or centiles) are measures of location that help identify other specific points across the entire range of a variable. 
## What are Percentiles?
Percentiles are values within a series of observations (arranged in ascending order of magnitude) that divide the entire distribution into 100 equal parts. Because they divide the data into 100 sections, there are exactly **99 percentiles** in a distribution. 

An $n$th percentile implies that when all values are sorted in ascending order, $n\%$ of the observations fall below this value, and $(100 - n)\%$ fall above it. For example, the 10th percentile divides the total observations by an imaginary line where 10% of the data lies to its left (below it) and 90% lies to its right (above it). 

## Types of Percentiles (Quantiles)
Depending on how many equal parts the distribution is divided into, percentiles can be grouped into several specific types of "quantiles":

*   **Tertiles:** These divide the distribution into **3 equal parts**, requiring 2 intercepts ($T_1, T_2$). The first tertile divides the distribution in a ratio of 33:66.
*   **Quartiles:** These divide the distribution into **4 equal parts**, requiring 3 intercepts ($Q_1, Q_2, Q_3$).
    *   **$Q_1$ (First or Lower Quartile):** 25% of observations fall to its left and 75% to its right.
    *   **$Q_2$ (Second Quartile or Median):** 50% of observations fall on either side.
    *   **$Q_3$ (Third or Upper Quartile):** 75% of observations fall to its left and 25% to its right.
*   **Quintiles (Pentiles):** These divide the distribution into **5 equal parts**, requiring 4 intercepts. For instance, the first quintile divides the data at the 20th percentile.
*   **Deciles:** These divide the distribution into **10 equal parts**, requiring 9 intercepts. The 1st decile is the 10th percentile, the 5th decile is the median, and the 9th decile divides the data into 90% and 10%. 

## How Percentiles Function and Their Formulas
Percentiles can be located using two main methods:

**1. Graphical Method**
Percentiles can be estimated visually using a **Cumulative Frequency Diagram** or **Ogive**. By plotting cumulative frequencies, you can find the desired percentile by drawing a perpendicular line from the required cumulative frequency point on the y-axis (e.g., $N/2$ for the median or 50th percentile) to the Ogive curve, and then dropping it down to the x-axis to find the value.

**2. Arithmetical Method (Formula)**
In general, the position of the $k$th percentile in a discrete dataset can be found using the formula:
**$k$th percentile = $(\frac{k \times n}{100})$th value** (where $n$ is the total number of subjects).

For a grouped or continuous series, specific percentiles like quartiles are calculated using the following mathematical formulas:

**First (Lower) Quartile ($Q_1$):**
$$Q_1 = L + \left[ \frac{\frac{N}{4} - c.f.}{f} \right] \times h$$

**Third (Upper) Quartile ($Q_3$):**
$$Q_3 = L + \left[ \frac{\frac{3N}{4} - c.f.}{f} \right] \times h$$

**Where:**
*   $L$ = Lower limit of the respective quartile class.
*   $N$ = Total sum of the frequencies ($\Sigma f$).
*   $c.f.$ = Cumulative frequency of the class *preceding* the quartile class.
*   $f$ = Frequency of the actual quartile class.
*   $h$ = Class size or class interval.

>[!Warning] **Quartile Class**
>The quartile class is the first class interval where the cumulative frequency is equal to or greater than the calculated $Q_1$, $Q_2$ and $Q_3$
## Uses and Applications of Percentiles
Percentiles are incredibly valuable tools in community medicine, epidemiology, and public health:

*   **Locating Distribution Cut-offs:** They allow statisticians to pinpoint a specific value that divides a frequency distribution into two parts. For example, finding out what exact height makes a boy shorter than 90% of his peers (the 10th percentile).
*   **Child Growth Monitoring:** Standard percentiles are universally used to prepare weight cards and pediatric growth charts. For example, the Integrated Child Development Service (ICDS) in India uses the 50th percentile (median) weight of healthy children as a standard. Lines are then drawn at 80%, 70%, 60%, and 50% of this median to grade levels of malnutrition in children.
*   **Comparing Samples:** Percentiles provide an easy way to compare one sample with another from the same or different populations. For instance, comparing the 50th percentile weight of Indian children to the 50th percentile weight of Harvard children easily demonstrates growth variations.
*   **Studying Growth Rates:** Tracking a child's height or weight along different percentiles over time helps researchers and doctors accurately study physiological growth at different ages.
*   **Measuring Dispersion:** Percentiles are used to calculate the **Interquartile Range (IQR)**, which encompasses the middle 50% of a dataset (the difference between $Q_3$ and $Q_1$). Half of this range is known as the **semi-interquartile range** or quartile deviation, which serves as a highly reliable measure of data dispersion that is completely unaffected by extreme outlier values.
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
