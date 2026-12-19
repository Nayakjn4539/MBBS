---
status: pending
tags: []
subject:
topic:
up: 194
Date: 2026-04-24
Time: 14:46
video link:
---
# Mode
The mode is one of the three common measures of central tendency or central position, alongside the mean and median. It represents the most frequently occurring observation in a series, meaning it is the most common or most "fashionable" value in a distribution of data.

## How the Mode Functions and Its Formulas
In an ungrouped data series, the mode is determined simply by identifying the number that repeatedly appears the most. For example, in the series of observations (3, 5, 7, 7, 8, 8, 10, 11, 12, 12, 12), the mode is 12 because it occurs more frequently than any other value.

The relationship between the mode, mean, and median shifts depending on the shape of the data's distribution:
*   **Normal (Gaussian) Distribution:** In a perfectly symmetrical, bell-shaped normal curve, all central tendencies perfectly coincide at the center. Thus, $Mean = Median = Mode$.
*   **Asymmetrical (Skewed) Distributions:** The mode is the last parameter to change with variations in data. 
    *   In a **Right (Positive) Skew**, the tail pulls the mean to the right, making the relationship: $Mean > Median > Mode$.
    *   In a **Left (Negative) Skew**, the tail pulls the mean to the left, making the relationship: $Mean < Median < Mode$.
*   **Empirical Formula:** In moderately skewed or bimodal distributions, the mode can be roughly approximated or expressed mathematically as:
    $Mode = 3 \times Median - 2 \times Mean$.

## Types of Modality
Distributions can be classified by the number of modes they exhibit:
*   **Unimodal Distribution:** A distribution that has only one distinct peak or one most frequent value.
*   **Bimodal Distribution:** A distribution that features two separate peaks or two most frequent values. If there are two most frequent values, the mode is technically the average of those two modes. 
*   **No Mode:** It is entirely possible for a data series to have no mode at all if there are no repeatedly occurring values (e.g., 9, 7, 8, 10, 73, 5, 6, 4, 11, 12).

## Uses in Biostatistics and Epidemiology
While it is the least commonly utilized measure of central tendency in biological or medical statistics, the mode does have specific practical applications.
*   **Identifying Heterogeneous Populations:** Bimodality is of special interest to epidemiologists. If an age incidence curve of a disease shows two separate peaks (bimodal) instead of one—such as in Hodgkin's disease or leukemia—it indicates that the study material is not homogeneous. This suggests that two distinct sets of causal factors might be operating at different ages even though the clinical manifestations are the same.
*   **Measuring Incubation Periods:** Mode can be particularly useful in clinical studies for measuring the most common incubation period of a disease.

## Advantages (Merits)
*   **Simplicity:** It is very easy to obtain, calculate, and understand.
*   **Robustness:** It is the most "robust" measure because it is completely unaffected by extreme or outlier values.

## Disadvantages (Demerits)
*   **Lack of Clarity:** Its exact location is often uncertain and it is not always clearly defined, especially when there are multiple modes or no mode.
*   **Not Strictly Central:** Unlike the median, the mode need not actually be a central value within the dataset.
*   **Mathematical Limitations:** There are no advanced analytic or mathematical concepts based on the mode, limiting its usefulness in deeper statistical tests compared to the mean. For this reason, it is rarely used in complex medical statistics.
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
