---
status: pending
tags: []
subject:
topic:
up: 217
Date: 2026-05-03
Time: 21:54
video link:
---
# Student's T test
The **Student's t-test** (designed by W.S. Gosset, who wrote under the pen name "Student") is a parametric test of statistical significance. It is widely used in medical research and biostatistics to evaluate quantitative data.
#### **What is the T-Test and What is it Used For?**
*   **Definition:** The t-test is a statistical procedure used to compare the mean values of a characteristic between two groups. 
*   **Purpose:** It is primarily used to determine if the observed difference between two sample means is a "real" (statistically significant) difference or simply a result of chance (sampling variability).
*   **Common Applications:** It is utilized when you need to compare averages, such as evaluating the efficacy of a new drug versus a placebo, or measuring blood pressure before and after an intervention.
#### **Criteria for Applying a T-Test**
According to biostatistical principles, the t-test is applied when the following conditions are met:
1.  **Random Samples:** The subjects must be randomly selected from the corresponding populations.
2.  **Quantitative Data:** The data being evaluated must be measurable on an interval or ratio scale (e.g., height, weight, blood pressure).
3.  **Normal Distribution:** The variable under study must be assumed to follow a normal (Gaussian) distribution.
4.  **Small Sample Size:** The sample size should generally be less than 30 (for samples larger than 30, a Z-test is traditionally preferred, although modern statistical software often uses the t-test for all sizes).
5.  **Homogeneity of Variances:** The two samples should have similar variances, which can be verified using Fisher's F-test (variance ratio test).
#### **How the T-Test Functions**
The t-test relies on the formulation of hypotheses and the 't' distribution:
*   **Null Hypothesis ($H_0$):** The test begins with the assumption that there is no real difference between the means of the two populations.
*   **Alternative Hypothesis ($H_1$):** The assumption that there is a significant difference between the means.
*   **The 't' Statistic:** The test calculates a value called 't'. This value is the ratio of the observed difference between the two sample means to the Standard Error (SE) of the difference. 
*   **Degrees of Freedom (df):** The denominator quantity used in calculations, which is typically 1 less than the independent number of observations in a sample.
*   **Interpreting the Result:** The calculated 't' value is compared against Fisher's 't' table at the specific degrees of freedom. If the calculated 't' value is higher than the tabulated critical value (usually at a significance level of $P = 0.05$), the null hypothesis is rejected, and the difference is deemed statistically significant. 

---

### **Types of T-Tests**
There are two main types of Student's t-tests based on the design of the study:
#### **1. Unpaired (Independent) T-Test**
*   **What it is:** This test is applied to unpaired data consisting of independent observations made on two entirely different or separate groups of individuals.
*   **What it is used for:** It tests if the difference between the means of an experimental group and a control group is significant. For example, comparing the mean hemoglobin levels of anemia patients versus hookworm patients.
*   **Formula:**
    $$t = \frac{|\bar{X}_1 - \bar{X}_2|}{SE_{\text{difference}}}$$
    *(Where $\bar{X}_1$ and $\bar{X}_2$ are the means of the two samples)*
*   **Degrees of Freedom (df):** 
    $$df = n_1 + n_2 - 2$$
    *(Where $n_1$ and $n_2$ are the number of observations in each of the two respective samples)*.
#### **2. Paired T-Test**
*   **What it is:** This test is applied to paired data of dependent observations from a *single* sample group. 
*   **What it is used for:** It evaluates changes within the same individuals. Because the same subjects act as their own controls, it eliminates individual sampling variations. It is used in situations such as:
    *   Measuring a variable before and after an intervention (e.g., blood pressure before and after administering a drug).
    *   Comparing the effects of two different drugs given to the same individuals on two different occasions.
    *   Comparing results of two different laboratory techniques on the same sample.
    *   Comparing observations made at two different sites in the same body (e.g., temperature in the axilla vs. mouth).
*   **Formula:**
    $$t = \frac{\bar{d}}{SE_{\bar{d}}}$$
    *(Where $\bar{d}$ is the mean of the differences calculated between each pair of observations, and $SE_{\bar{d}}$ is the standard error of those differences, calculated as $\frac{SD_d}{\sqrt{n}}$)*.
*   **Degrees of Freedom (df):**
    $$df = n - 1$$
    *(Where $n$ is the total number of paired observations)*.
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
