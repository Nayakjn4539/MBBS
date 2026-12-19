---
status: pending
tags: []
subject:
topic:
up: 218
Date: 2026-05-03
Time: 21:59
video link:
---
# CHI Square Test
The Chi-Square ($\chi^2$) test is an essential non-parametric test of statistical significance, meaning it is not based on any specific assumption or distribution of a variable. Developed by Karl Pearson, it is widely used to evaluate non-Normal (non-Gaussian) distributions. The primary function of this test is to assess the significance of the association between two or more qualitative (categorical) characteristics, or to compare proportions across multiple groups. 

### Types and Applications of the Chi-Square Test
The Chi-Square test has three very important applications in medical statistics and research:
*   **Test of Proportions:** It is used as an alternative method to test the statistical significance of differences between two or more proportions. It is particularly advantageous because it can compare values of two binomial samples even if they are small (less than 30), provided a correction factor is applied, and it is also useful for comparing frequencies of multinomial samples.
*   **Test of Association:** This is the most important and common application of the test. It measures the probability of an association between two discrete attributes, such as smoking and cancer, or social class and disease prevalence. The test operates on the assumption of independence (null hypothesis) and evaluates whether the two events are dependent on each other.
*   **Test of Goodness of Fit:** The test is utilized to determine whether observed or actual numbers fit expected or theoretical numbers (goodness of fit to a theory). It establishes whether an observed frequency distribution significantly differs from a hypothetical distribution, such as a normal, binomial, or Poisson distribution.

### Prerequisites for Application
To reliably apply the Chi-Square test, the following essential requirements must be met:
*   The data must be obtained from a randomly selected sample.
*   The data must be qualitative in nature (discrete categorical data).
*   The lowest expected frequency in any individual cell of the data table must not be less than 5. 

### How the Chi-Square Test Functions
The mathematical and logical functioning of the test involves comparing what is actually observed in a study against what would be expected if there were no real difference or association. The step-by-step function is as follows:

*   **1. Setting the Null Hypothesis:** The test begins by formulating a "Null Hypothesis" ($H_0$), which assumes that there is no difference between proportions or no association between the events being studied. 
*   **2. Creating a Contingency Table:** The observed frequencies ($O$) are organized into horizontal rows and vertical columns to form an association or "contingency table". For two events divided into two classes each, this forms a $2 \times 2$ (fourfold) contingency table.
*   **3. Calculating Expected Frequencies ($E$):** Assuming the null hypothesis is true, the expected frequency for each cell is calculated. The formula for calculating the expected value in any cell is:
    $E = \frac{\text{row total} \times \text{column total}}{\text{total no. in the sample}}$.
*   **4. Calculating the $\chi^2$ Value:** The difference between the observed frequency and the expected frequency is found for each cell, squared, and then divided by the expected frequency. The sum of these values across all cells provides the total Chi-Square value. The formula is:
    $\chi^2 = \sum \frac{(O - E)^2}{E}$.
*   **5. Determining Degrees of Freedom (df):** The degrees of freedom dictate which probability distribution table to use and depend on the number of columns ($c$) and rows ($r$) in the contingency table. For a contingency table, the formula is:
    $df = (c - 1)(r - 1)$.
    For a "Goodness of Fit" test, the degrees of freedom are calculated as $df = k - 1$, where $k$ represents the number of classes.
*   **6. Interpretation and Finding Probability:** The calculated $\chi^2$ value is compared against Fisher's published $\chi^2$ probability tables using the appropriate degrees of freedom. If the calculated value is higher than the tabulated value at the chosen level of significance (usually a probability of 0.05), the null hypothesis is rejected, meaning the difference or association is real and statistically significant. If the calculated value is much lower than the table value, the null hypothesis is accepted, indicating the observed difference occurred merely by chance.

### Yates' Correction (Correction for Continuity)

When applying the Chi-Square test to a $2 \times 2$ table, the standard formula will not give reliable results if the expected frequency in any cell is less than 5. In such instances, "Yates' correction" must be applied. 
*   This correction involves reducing the absolute difference between the observed and expected values by 0.5 (half) before squaring it. 
*   The modified formula is:
    $\chi^2 = \sum \frac{(|O - E| - 0.5)^2}{E}$.
*   Alternatively, using the observed frequencies $a, b, c, d$ from the four cells and sample total $n$, the corrected formula is:
    $\chi^2 = \frac{n(|ad - bc| - n/2)^2}{(a + b)(c + d)(a + c)(b + d)}$.

### Restrictions and Limitations
While highly useful, the Chi-Square test has several limitations to keep in mind:
*   The test only indicates the presence or absence of an association; it does *not* measure the strength or magnitude of that association.
*   A statistically significant Chi-Square result does not imply cause and effect; the conclusion of causality depends entirely on the study's design and logic.
*   The test must be applied to the actual observed numbers (frequencies), and never to percentages or proportions directly.
*   The results should be interpreted with extreme caution if the total sample size across all cells is less than 50.
*   In tables larger than $2 \times 2$, Yates' correction cannot be applied. If a cell frequency is less than 5 in a larger table, the small frequency should be pooled (combined) with an adjacent group to make the test valid.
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
