---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 569
---

# Describe the steps of Chi square test with example

### **Chi-Square ($\chi^2$) Test**

The **Chi-Square ($\chi^2$) test**, developed by Karl Pearson, is a non-parametric test of significance used to evaluate the association between two or more qualitative characteristics or categorical variables. It helps to rule out chance and estimates the probability that an observed difference or association occurred by chance.

---

### **Steps of Chi-Square Test**

Here is a funny and useful mnemonic to remember the steps in chronological order:
**"<u>N</u>aughty <u>C</u>ats <u>E</u>at <u>C</u>heese <u>D</u>uring <u>P</u>ublic <u>I</u>nterviews"**

1. **<u>N</u>**ull Hypothesis ($H_0$) Formulation
2. **<u>C</u>**ontingency Table Construction
3. **<u>E</u>**xpected Values Calculation
4. **<u>C</u>**alculate $\chi^2$ Value
5. **<u>D</u>**egrees of Freedom Determination
6. **<u>P</u>**robability (P-value) Table Lookup
7. **<u>I</u>**nterpretation and Conclusion

#### **1. Setting up the Null Hypothesis ($H_0$)**
*   The first step is to establish a hypothesis of "no difference" or "no association" between the events or variables being studied. 
*   *Alternative Hypothesis ($H_1$):* Assumes there is a significant difference or association.

#### **2. Construction of a Contingency Table**
*   The observed frequencies (qualitative data) are arranged in rows and columns. 
*   The simplest format is a **2x2 contingency table** (four-cell table), but it can be applied to larger matrices (e.g., 3x4, 4x4).
*   *Note:* The test is applied only to actual absolute numbers, *never* to percentages or rates.

#### **3. Calculation of Expected Frequencies ($E$)**
*   Expected values are calculated based on the assumption that the null hypothesis is true (i.e., events are independent).
*   **Formula:** $E = \frac{\text{Row Total} \times \text{Column Total}}{\text{Grand Total}}$.
*   *Yates' Correction:* If the expected frequency in any cell of a 2x2 table is less than 5, Yates' correction (subtracting 0.5 from the absolute difference of $O-E$) must be applied to avoid overestimating significance.

#### **4. Calculation of $\chi^2$ Value**
*   Calculate the difference between Observed ($O$) and Expected ($E$) frequencies for each cell, square it, and divide by the Expected frequency.
*   **Formula:** $\chi^2 = \sum \frac{(O-E)^2}{E}$.

#### **5. Determination of Degrees of Freedom (df)**
*   Degrees of freedom indicate the number of independent variables that can freely vary.
*   **Formula:** $df = (c - 1)(r - 1)$, where $c$ = number of columns, and $r$ = number of rows.

#### **6. Probability Table Lookup**
*   The calculated $\chi^2$ value is compared against Fisher's published $\chi^2$ probability tables at the calculated degree of freedom to find the $P$-value.

#### **7. Interpretation and Conclusion**
*   **If Calculated $\chi^2$ < Table Value:** The difference is due to chance ($P > 0.05$). The Null Hypothesis is *accepted* (Not significant).
*   **If Calculated $\chi^2$ > Table Value:** The difference is real ($P < 0.05$). The Null Hypothesis is *rejected* (Statistically significant).

> [!warning] Diagram Alert
> A bell-shaped Chi-Square distribution curve skewed to the right, showing the "Zone of Acceptance" (Null Hypothesis accepted) in the main body and the shaded "Zone of Rejection / Critical Region" (Null hypothesis rejected, P < 0.05) in the right tail

---

### **Worked Example of Chi-Square Test**

**Scenario:** A field trial was conducted to evaluate the efficacy of two whooping cough vaccines (Vaccine A and Vaccine B). The goal is to find out if Vaccine B is significantly superior to Vaccine A.

**Step 1: Null Hypothesis ($H_0$)**
*   There is no significant difference between the protective effects of Vaccine A and Vaccine B.

**Step 2: Contingency Table (Observed Values - $O$)**
| Vaccine Type | Attacked (Disease Present) | Not Attacked (Disease Absent) | Total (Row) |
| :--- | :--- | :--- | :--- |
| **Vaccine A** | 22 | 68 | **90** |
| **Vaccine B** | 14 | 72 | **86** |
| **Total (Column)** | **36** | **140** | **Grand Total = 176** |

**Step 3: Expected Values Calculation ($E$)**
Using the formula $E = \frac{\text{Row Total} \times \text{Column Total}}{\text{Grand Total}}$:
*   **Cell 1 (Vaccine A, Attacked):** $\frac{90 \times 36}{176} = 18.36$.
*   **Cell 2 (Vaccine A, Not Attacked):** $\frac{90 \times 140}{176} = 71.55$.
*   **Cell 3 (Vaccine B, Attacked):** $\frac{86 \times 36}{176} = 17.54$.
*   **Cell 4 (Vaccine B, Not Attacked):** $\frac{86 \times 140}{176} = 68.37$.

**Step 4: Calculate $\chi^2$ Value**
$\chi^2 = \sum \frac{(O-E)^2}{E}$

*   Cell 1: $\frac{(22 - 18.36)^2}{18.36} = 0.72$.
*   Cell 2: $\frac{(68 - 71.55)^2}{71.55} = 0.17$.
*   Cell 3: $\frac{(14 - 17.54)^2}{17.54} = 0.71$.
*   Cell 4: $\frac{(72 - 68.37)^2}{68.37} = 0.19$.

**Total $\chi^2$** = $0.72 + 0.17 + 0.71 + 0.19 = 1.79$.

**Step 5: Degrees of Freedom (df)**
*   $df = (c - 1)(r - 1) = (2 - 1) \times (2 - 1) = 1$.

**Step 6 & 7: Probability Lookup & Interpretation**
*   Referring to the $\chi^2$ table at **$1$ degree of freedom**, the critical value for a probability of **$0.05$ (5% level of significance)** is **$3.84$**.
*   Since our calculated value ($1.79$) is *much lower* than the table value ($3.84$), we **accept the Null Hypothesis**.
*   *Conclusion:* The observed difference is merely due to chance. Vaccine B is not statistically superior to Vaccine A.

---

### **Clinical Relevance & Applications**
1. **Test of Proportion:** To compare differences in disease prevalence or treatment success between two or more groups (e.g., comparing cure rates of a new drug vs. placebo).
2. **Test of Association:** Essential for establishing causal relationships in case-control studies. It verifies if two events are independent or associated (e.g., establishing the link between smoking and lung cancer, or socioeconomic class and disease incidence). 
3. **Test of Goodness of Fit:** To determine whether an observed frequency distribution fits a hypothetical, theoretical, or assumed distribution (e.g., testing if birth ratios of males and females in a community significantly deviate from the natural 1:1 ratio).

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
