---
status: pending
tags: []
subject:
topic:
up: 193
Date: 2026-04-23
Time: 11:06
video link:
---
# Median

In biostatistics, the median is a highly valuable measure of central tendency used to identify the center of a data distribution. 

#### What is the Median?
*   The median represents the middlemost value, or midvalue, of a dataset when all observations are arranged in either ascending or descending order of magnitude.
*   It functions as a dividing line that splits a complete dataset into two equal parts: exactly 50% of the observations fall above the median, and 50% of the observations fall below it.
*   In statistical terms, the median is equivalent to the **50th percentile ($P_{50}$)**, the **second quartile ($Q_2$)**, and the **5th decile ($D_5$)**.

#### How it Functions (Calculation and Types)
The method for calculating the median depends on how the data is structured, specifically whether it is ungrouped or grouped.

**1. Median for Ungrouped Data**
To find the median for raw, ungrouped data, the values must first be arranged in an ordered sequence. The calculation then depends on whether the total number of observations ($n$) is odd or even:
*   **For an Odd Number of Observations:** There is a single middle value. Its position is found using the formula:
    $$\text{Median Position} = \frac{n + 1}{2}\text{th value}$$.
*   **For an Even Number of Observations:** There is no single middle value. Instead, the median is calculated by taking the arithmetic average (mean) of the two centrally placed observations. Specifically, it is the average of the $(n/2)$th value and the $(n/2 + 1)$th value.

**2. Median for Grouped (Continuous) Data**
When data is organized into continuous class intervals in a frequency distribution, the exact middle value cannot be directly counted. Instead, the median is located using mathematical or graphical methods:
*   **Arithmetical Method (Formula):** First, the total frequency ($N$) is divided by 2 to locate the median class. Then, the following formula is applied:
    $$Median = L + \left( \frac{\frac{N}{2} - c.f.}{f} \right) \times h$$
    *Where:*
    *   $L$ = Lower limit of the median class
    *   $N = \sum f$ = Sum of all frequencies (total number of observations)
    *   $c.f.$ = Cumulative frequency of the class strictly preceding the median class
    *   $f$ = Frequency of the median class
    *   $h$ = Class size or class interval

*   **Graphical Method:** The median can also be pinpointed using a **Cumulative Frequency Diagram (Ogive)**. To do this, you locate the midpoint of the total cumulative frequency ($N/2$) on the vertical y-axis, draw a horizontal line to intersect the ogive curve, and then drop a perpendicular line down to the horizontal x-axis. The point where it hits the x-axis is the median value.

#### What is the Median Used For? (Advantages and Applications)
*   **Handling Extreme Values (Outliers):** The greatest advantage of the median is that it is not distorted or affected by extreme high or low values (outliers). If a dataset contains a stray value that is biologically impossible or unduly large, the mean will be heavily skewed, but the median remains a more representative and truthful central value.
*   **Describing Skewed Distributions:** For non-normal, skewed, or asymmetrical distributions, the median is the preferred measure to convey the central tendency. 
*   **Small Samples:** For datasets with a small number of samples, the median is often considered a better, safer measure of central tendency than the mean.
*   **Clinical and Epidemiological Variables:** The median is frequently used for specific public health variables that are prone to extreme outliers, such as the duration of a patient's stay in a hospital or the incubation period of a disease. 
*   **Survival Analysis:** In clinical trials, the median is used to calculate **median survival time**, which is the exact elapsed time at which 50% of the study population has incurred the outcome (e.g., survival or death). This is highly useful because it requires observing only half of the deaths rather than waiting for the entire group, and it is immune to extreme survivor outliers.

#### Disadvantages and Limitations
*   **Requires Arrangement:** Unlike the mean, the median cannot be calculated directly from raw, unorganized data; the data must always be arranged in an ascending or descending order first.
*   **Limited Analytical Application:** The median is not widely used in advanced analytical or inferential statistics. For instance, it cannot be used to calculate standard deviation or variance.
*   **Inability to Combine Data:** You cannot combine the medians of different, separate datasets to find an overall average. In other words, a "median of medians" is not mathematically valid for combined analysis.

# Quartiles
While averages like the mean and median measure the central tendency or midpoint of a distribution, percentiles and partition values help locate other specific points across the entire range of a variable. **Quartiles** are the most commonly used partition values in biostatistics.

#### What are Quartiles?
- Quartiles are specific points or values that divide a complete dataset into **four equal parts** or segments, provided the data has been arranged in an ascending or descending order of magnitude.
- Because they divide the data into four equal sections, exactly **three intercepts (cut-off points)** are required to establish these divisions.

#### Types of Quartiles
There are three quartiles that act as dividing lines for any given dataset:

- **First Quartile ($Q_1$) or Lower Quartile:** This value divides the distribution in a ratio of 1:3. Exactly 25% of the observations fall below (to the left of) $Q_1$, and 75% of the observations fall above (to the right of) it. It is equivalent to the 25th percentile ($P_{25}$).
- **Second Quartile ($Q_2$) or Median:** This value divides the distribution in a ratio of 1:1 (or 50:50). Exactly 50% of the observations fall below it, and 50% fall above it. The second quartile is mathematically and conceptually identical to the **Median** or the 50th percentile ($P_{50}$).
- **Third Quartile ($Q_3$) or Upper Quartile:** This value divides the distribution in a ratio of 3:1. Exactly 75% of the observations fall below (to the left of) $Q_3$, and 25% of the observations fall above (to the right of) it. It is equivalent to the 75th percentile ($P_{75}$).

#### How do they Function? (Calculation Methods)

Quartiles can be determined through arithmetic formulas or localized graphically.

**1. Arithmetical Method for Grouped (Continuous) Data** When dealing with data organized into continuous class intervals, the quartiles are located by finding the quartile class and then applying the following formulas:

- **Formula for the First Quartile ($Q_1$):** First, find the class containing the $(N/4)$th observation. Then apply: $$Q_1 = L + \left( \frac{\frac{N}{4} - c.f.}{f} \right) \times h$$
    
- **Formula for the Third Quartile ($Q_3$):** First, find the class containing the $(3N/4)$th observation. Then apply: $$Q_3 = L + \left( \frac{\frac{3N}{4} - c.f.}{f} \right) \times h$$
    

_Where:_

- $L$ = Lower limit of the respective quartile class ($Q_1$ or $Q_3$ class).
- $N = \sum f$ = Total sum of the frequencies (total number of observations).
- $c.f.$ = Cumulative frequency of the class strictly preceding the quartile class.
- $f$ = Frequency of the respective quartile class.
- $h$ = Class size or class interval.

**2. Graphical Method** Quartiles can be located using a **Cumulative Frequency Diagram**, also known as an **Ogive**.

- To find $Q_1$, you locate $N/4$ on the vertical (cumulative frequency) axis, draw a horizontal line to intersect the ogive curve, and drop a perpendicular line to the horizontal axis. The intersecting point on the x-axis is the $Q_1$ value.
- The same process is repeated by locating $3N/4$ on the vertical axis to graphically find $Q_3$.

#### What are Quartiles Used For?

- **Calculating the Interquartile Range (IQR):** Quartiles are primarily used to find the interquartile range ($Q_3 - Q_1$), which describes the spread of the middle 50% of the data. This helps researchers understand the central concentration of a dataset while entirely ignoring extreme outlying values on both ends.
- **Calculating the Semi-Interquartile Range:** Also known as quartile deviation, this is calculated as $\frac{Q_3 - Q_1}{2}$. It serves as a valuable measure of data dispersion around the median, particularly for skewed distributions.
- **Assessing Skewness:** By evaluating the distance of $Q_1$ and $Q_3$ from the median ($Q_2$), one can determine the symmetry of the data. If the distribution is perfectly symmetrical, the distance from $Q_1$ to $Q_2$ will exactly equal the distance from $Q_2$ to $Q_3$. Unequal distances indicate that the data is skewed. Quartiles are directly used in calculating Quartile Skewness using the formula: $\frac{(Q_3 - 2Q_2 + Q_1)}{(Q_3 - Q_1)}$.
- **Constructing Box and Whisker Plots:** Quartiles are the foundation of box plots. The central "box" represents the Interquartile Range (spanning from $Q_1$ to $Q_3$), while a line inside the box marks the median ($Q_2$). The "whiskers" extend outward to demonstrate the full data range, allowing for a highly visual and immediate identification of outliers (extreme values).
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
