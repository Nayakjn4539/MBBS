---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 565
---

# Tests of significance

### <u>**Definition**</u>
Tests of significance are statistical tests or mathematical methods used to measure the **probability of a chance occurrence** of a difference. They help determine if the observed difference between two samples, or between a sample and a population, is real (due to an external factor or intervention) or merely apparent (due to inherent biological or sampling chance variation).

### <u>**Key Concepts**</u>
*   **Null Hypothesis ($H_0$):** An assumption that there is *no real difference* between the groups being compared. It dictates that any observed difference is solely due to chance (sampling variation). 
*   **Alternative Hypothesis ($H_1$):** States that the sample result is *significantly different* from the hypothetical value, meaning a real effect or association exists.
*   **P-value (Probability value):** The probability of observing a particular sample result (or a more extreme one) due to chance alone, assuming the null hypothesis is true. If **$P < 0.05$**, the result is *statistically significant*, meaning the null hypothesis is rejected.
*   **Degrees of Freedom (dof):** The number of observations in a dataset that can freely vary once the parameters have been estimated.

### <u>**Statistical Errors in Hypothesis Testing**</u>
When testing hypotheses, two main types of errors can occur:

| Condition | Null Hypothesis ($H_0$) Rejected | Null Hypothesis ($H_0$) Not Rejected (Accepted) |
| :--- | :--- | :--- |
| **$H_0$ is True in Reality** | **Type I Error ($\alpha$)** | No error |
| **$H_0$ is False in Reality** | No error | **Type II Error ($\beta$)** |

*   **Type I Error ($\alpha$):** Rejecting the null hypothesis when it is actually true. The maximum tolerable probability of committing this error is called the **level of significance** (usually set at 5% or 0.05). 
*   **Type II Error ($\beta$):** Accepting the null hypothesis when it is actually false. Type I error is generally considered far more serious than Type II error.

> **💡 Funny Mnemonic to remember Errors:**
> *   **Type I** Error = **I** reject the truth! (Being overly skeptical)
> *   **Type II** Error = **II** (I) blindly accept a lie! (Being overly gullible)

> [!warning] Diagram Alert
> Standard normal distribution curve showing the zone of acceptance in the center covering 95% of the area, and the shaded zones of rejection ($\alpha$) at the two extreme tails representing 5%

### <u>**Stages of Performing a Test of Significance**</u>
1.  **<u>S</u>tate** the null hypothesis ($H_0$) of no difference and the alternative hypothesis ($H_1$).
2.  **<u>C</u>alculate** the appropriate test statistic (e.g., Z, t, $\chi^2$), which is often the ratio between the observed difference and the standard error (SE).
3.  **<u>A</u>ssess** the P-value by referring to the specific statistical table (Z-table, t-table, $\chi^2$-table) corresponding to the degrees of freedom.
4.  **<u>R</u>eject** or accept the null hypothesis based on the critical level of significance (usually 5% or $P = 0.05$).

> **💡 Mnemonic for the steps:** **SCAR** (**S**tate, **C**alculate, **A**ssess, **R**eject)

### <u>**Classification of Tests of Significance**</u>
Broadly, tests of significance are divided based on data distribution into Parametric and Non-parametric tests.

| Features | Parametric Tests | Non-Parametric Tests |
| :--- | :--- | :--- |
| **Data Distribution** | Gaussian/Normal distribution | Non-normal (skewed) distributions |
| **Data Type** | Quantitative (continuous) data | Qualitative (discrete/categorical) data |
| **Parameter Compared** | Means ($\pm$ SD) | Percentages, proportions, and fractions |
| **Examples** | Z-test, Student's t-test, ANOVA | Chi-square test, Sign test, Wilcoxon tests |

### <u>**Important Tests of Significance in Detail**</u>

#### **1. Parametric Tests**
*   **Z-Test:**
    *   Used for comparing means of **large samples ($n > 30$)**.
    *   It compares a sample mean with a known population mean, or compares the means of two large independent samples.
*   **Student’s t-Test:**
    *   Used for comparing means of **small samples ($n < 30$)**.
    *   *Unpaired t-test:* Compares means in two *independent/different* groups (e.g., Mean Hb levels in patients with hookworm vs. normal patients).
    *   *Paired t-test:* Compares means in *paired* data, meaning the same group of individuals is observed *before and after* an intervention (e.g., Blood pressure measured before and after giving an antihypertensive drug).
*   **ANOVA (Analysis of Variance / F-test):**
    *   Used for comparing means ($\pm$ SD) in **more than two** different groups of individuals (e.g., mean weight of students in Class A vs. Class B vs. Class C).

#### **2. Non-Parametric Tests**
*   **Chi-square ($\chi^2$) Test:**
    *   Used to test the significance of **association** between two or more qualitative characteristics.
    *   Compares percentages, proportions, or fractions in two or more groups (e.g., proportions of lung cancer among smokers vs. non-smokers).
    *   Also used as a test of "goodness of fit" to an assumed theoretical distribution.
    *   *Essential Conditions:* Random sample, qualitative data, and the lowest expected frequency in any cell of the contingency table must not be $< 5$.
*   **Fischer’s Exact Test:** A variant of the Chi-square test used when the sample size is extremely small ($n < 30$) or the expected frequency in a cell is $< 5$.
*   **Sign Test:** Compares proportions/percentages in paired data (in the same group of individuals before and after an intervention).
*   **Wilcoxon (Rank Sum) / Mann-Whitney U Test:** Used for comparing proportions and assessing whether two set of observations come from the same distribution in two *unpaired* samples.

### <u>**Clinical Relevance**</u>
Tests of significance form the absolute backbone of **Evidence-Based Medicine** and **Clinical Trials**. For instance, if a pharmaceutical company develops a new drug to lower serum cholesterol, they conduct a randomized controlled trial (RCT) comparing it to a placebo. To prove the new drug's efficacy is *real* and not just a fluke (chance variation), the investigator applies a test of significance (e.g., an Unpaired t-test). If the resulting $P$-value is $< 0.05$, the drug's cholesterol-lowering effect is statistically validated, forming the basis for its approval and real-world clinical use.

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
