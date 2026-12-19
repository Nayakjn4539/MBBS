---
status: pending
tags: []
subject:
topic:
up: 206
Date: 2026-04-27
Time: 22:12
video link:
---
# Skewed/Asymmetrical Distributions
In biostatistics and probability, the term **skew** refers to the degree of asymmetry in a frequency distribution. While a normal (Gaussian) distribution is perfectly symmetrical and bell-shaped with the mean, median, and mode coinciding at the center, skewed distributions deviate from this ideal. 

When a dataset is skewed, it means that the data is not distributed evenly around the center, and there is a noticeable disagreement between the mean, median, and mode values. 

### Types of Skewed Distributions
Distributions can be asymmetrical in two primary directions, depending on where the long tail of the curve extends in relation to the peak points:

*   **Right Skewed (Positively Skewed) Distribution:**
    *   **Shape:** The long tail of the distribution graph extends towards the right (higher values). 
    *   **Function and Relationship:** Because the extreme outlier values are on the higher end of the scale, they pull the arithmetic mean upward. As a result, the relationship between the measures of central tendency is: **$Mean > Median > Mode$**.
    *   **Example:** C-reactive protein (CRP) levels in a population often display a large amount of rightward skew, with most people having very low levels and a decreasingly small number having progressively higher levels. Binomial distributions are also positively skewed when the probability of success ($p$) is smaller than 0.5.
*   **Left Skewed (Negatively Skewed) Distribution:**
    *   **Shape:** The long tail of the distribution graph extends towards the left (lower values).
    *   **Function and Relationship:** The extreme outlier values are on the lower end of the scale, pulling the arithmetic mean downward. Consequently, the relationship between the measures of central tendency is: **$Mean < Median < Mode$**.
    *   **Example:** Binomial probability distributions become negatively skewed when the probability of success ($p$) is larger than 0.5.

### How Skewed Distributions Function
Skewed distributions function differently from normal distributions, particularly regarding how their "typical" values are measured and analyzed:

*   **Sensitivity to Extreme Values:** In a skewed distribution, the arithmetic mean is highly sensitive to extreme outlying values, making it a poor representation of the center or "typical" value. 
*   **Better Measures of Central Tendency:** The median and the geometric mean are significantly better options for describing the center of highly skewed distributions because they are less sensitive to extreme outliers. 

### Measuring Skewness 

Biostatisticians use specific mathematical formulas to calculate the exact measure of asymmetry (skewness) in a probability distribution. You can quantify skewness using the following coefficients:

*   **Pearson's Mode or First Skewness Coefficient:** 
    $$Skewness = \frac{Mean - Mode}{Standard\ Deviation\ (SD)}$$
*   **Pearson's Median or Second Skewness Coefficient:** 
    $$Skewness = \frac{3(Mean - Median)}{Standard\ Deviation\ (SD)}$$
*   **Quartile Skewness:** 
    $$Skewness = \frac{Q_3 - 2Q_2 + Q_1}{Q_3 - Q_1}$$

### What Skewed Distributions are Used For

In clinical research and biostatistics, identifying and understanding skewed distributions is used for several critical purposes:

*   **Determining the Appropriate Statistical Tests:** Recognizing skewness alerts researchers that their data is not normally distributed. Since parametric tests (like the Student's t-test or ANOVA) assume a normal distribution, skewed data often requires the use of non-parametric tests (such as the Wilcoxon rank test or Mann-Whitney U test) which do not assume normalcy and are based on the median or ranks.
*   **Data Transformation:** Identifying skewness allows researchers to apply mathematical transformations to the data. For instance, creating quantiles (like tertiles or quartiles) or calculating the geometric mean involves taking the log-transformed data to mitigate the influence of a skewed long tail.
*   **Accurate Clinical Representation:** It ensures accurate clinical interpretation of physiological variables. For example, if an investigator relies strictly on the mean for a highly right-skewed variable (like medical expenses or specific biomarker concentrations), they might mistakenly conclude the "average" patient behaves a certain way, whereas the median would provide a much more truthful representation of the general population.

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
