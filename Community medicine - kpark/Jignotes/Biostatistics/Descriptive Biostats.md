---
status: pending
tags: []
subject:
topic:
up: 221
Date: 2026-05-04
Time: 08:03
video link:
---
# Descriptive Biostats
Descriptive biostatistics encompasses the mathematical tools and methods used to organize, summarize, and present large, unsorted masses of biological or medical data into a meaningful and concise form. 

**How they function:** They function by transforming a multitude of individual raw observations into compact, structured formats. This is achieved through frequency distribution tables, graphical illustrations, and single-number summary indices that describe the center, spread, and shape of the data.

**What they are used for:**
*   **Condensing Data:** They make large datasets concise without losing critical details, making the information easily comprehensible at a glance.
*   **Defining "Normalcy":** They are used in anatomy and physiology to define what is "normal" or healthy in a population and to find the natural limits of variables (e.g., normal range of pulse rate, weight, or blood pressure).
*   **Problem Identification:** They help to define health problems and provide a clear dimension to issues within public health and community medicine.
*   **Foundation for Inference:** They serve as the essential first step before carrying out complex inferential statistical analyses (like hypothesis testing).

---

### **Types of Descriptive Biostatistics**

Descriptive statistics can be broadly categorized into data presentation techniques, univariate statistics (analyzing a single variable), and bivariate statistics (analyzing two variables together).

#### **1. Methods of Data Presentation**
Data presentation involves arranging data visually so that trends and frequencies can be understood quickly. 
*   **Tabulation:** The most important step is creating a **Frequency Distribution Table**, which groups large amounts of data into convenient class intervals and records how frequently an event occurs.
*   **Graphical Representation of Quantitative (Continuous) Data:** 
    *   **Histogram:** A series of blocks where the area of each block is proportional to the frequency of a continuous variable.
    *   **Frequency Polygon & Curve:** Formed by joining the mid-points of histogram blocks. When the sample is very large and the class interval is small, the polygon smooths into a continuous frequency curve (like a normal bell-shaped curve).
    *   **Cumulative Frequency Diagram (Ogive):** Plots cumulative frequencies to help locate percentiles or the median graphically.
    *   **Line Chart/Graph:** Shows the trend of events over a period of time.
*   **Graphical Representation of Qualitative (Discrete) Data:**
    *   **Bar Diagram:** Distantly placed columns representing relative values of different categories. It is the most versatile diagram for visual comparison.
    *   **Pie/Sector Chart:** A circle divided into sectors, where the area of each sector represents the percentage or frequency of mutually exclusive categories (totaling 100%).
    *   **Pictogram & Spot Map:** Pictograms use symbols to impress the frequency of events to the common person, while spot maps show the geographical distribution of a disease.

#### **2. Measures of Central Tendency (Location)**
These measures function to find the typical, central point of a distribution around which other values are scattered.
*   **Mean (Arithmetic Average):** Calculated by summing all observations and dividing by the total number of observations. It is the best and most widely used measure but has the disadvantage of being heavily distorted by extreme values (outliers). 
    *   *Formula:* $\bar{X} = \frac{\sum x_i}{n}$
*   **Median:** The exact middle value when data is arranged in ascending or descending order. It divides the dataset into two equal halves. It is the preferred measure of central tendency for skewed distributions because it is entirely unaffected by extreme values.
*   **Mode:** The value that occurs most frequently in a series of observations. While easy to understand, its exact location can be uncertain, and a dataset might have multiple modes or no mode at all.

#### **3. Measures of Dispersion (Variability/Spread)**
Measures of dispersion describe how far apart data points are from the central value. They indicate whether the data is tightly grouped or widely spread out.
*   **Range:** The simplest measure, defined as the difference between the highest and lowest values. It is generally unsatisfactory because it completely ignores the distribution of all values situated between the two extremes.
*   **Standard Deviation (SD):** The most frequently used measure of dispersion. It is the "Root-Mean-Square Deviation". A small SD means values are clustered close to the mean, while a large SD means they are widely spread. 
    *   *Formula (Sample SD):* $SD = \sqrt{\frac{\sum(x - \bar{x})^2}{n-1}}$
*   **Variance:** The square of the standard deviation ($SD^2$). It is heavily used in further statistical techniques, though it is expressed in squared units.
*   **Coefficient of Variation (CV):** This is the standard deviation expressed as a percentage of the mean. Because it is unit-free, it is exceptionally useful for comparing the relative variability of two entirely different characteristics (e.g., comparing variation in height vs. variation in blood pressure). 
    *   *Formula:* $CV = \left( \frac{SD}{\bar{X}} \right) \times 100\%$
*   **Quantiles (Percentiles and Quartiles):** These are values that divide the distribution into equal groups. For example, the 25th percentile ($Q_1$) and 75th percentile ($Q_3$) form the interquartile range, which describes the middle 50% of the data and is very useful for non-normally distributed data.

#### **4. Bivariate Descriptive Statistics**
These statistics describe the joint distribution or relationship between two different variables simultaneously.
*   **Scatter Plot / Dot Diagram:** A graphical presentation that plots two quantitative variables (like height and weight) on the X and Y axes to visually check if they are correlated.
*   **Correlation Coefficient ($r$):** A numerical summary measure that describes the strength and direction of the linear agreement between two continuous variables. A value of $+1$ indicates perfect positive agreement, $-1$ implies perfect negative agreement, and $0$ indicates no linear agreement.
*   **Quantile-Continuous Variable Plots:** Used for plotting continuous variables against quantiles, typically seen in pediatric growth charts where weight percentiles (e.g., 5th, 50th, 95th) are mapped as a function of age.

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
