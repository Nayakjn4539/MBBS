---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 34
---

# Enumerate the types of analytical epidemiological study. Describe

### Types of Analytical Epidemiological Studies
Analytical epidemiological studies are primarily designed to test aetiological hypotheses and identify the underlying causes or risk factors of a disease. The main types of analytical studies include:
1. **Case-Control Study** (Retrospective / Backward-looking study)
2. **Cohort Study** (Prospective / Forward-looking / Incidence study)
3. **Cross-Sectional Study** (Analytical prevalence survey)
4. **Ecological Study** (Correlational study where the unit of study is a population, not an individual)

---

### Steps Involved in Conducting a Cohort Study
A cohort study proceeds from *cause to effect*. It begins with a group of people (a cohort) free from the disease, classified into exposed and non-exposed groups, and follows them over time.

**Mnemonic to remember the steps:** <u>**S**</u>mart <u>**O**</u>wls <u>**S**</u>eek <u>**F**</u>at <u>**A**</u>nimals 
*   **S** – **S**election of study subjects
*   **O** – **O**btaining data on exposure
*   **S** – **S**election of comparison groups
*   **F** – **F**ollow-up
*   **A** – **A**nalysis

**1. Selection of study subjects**
The cohort must be free from the disease under study at the beginning. Subjects can be drawn from:
*   *General Population:* Used when the exposure is frequent (e.g., Framingham Heart Study).
*   *Special Groups:* Used when the exposure is rare (e.g., radiologists exposed to X-rays, or specific professional groups like doctors).

**2. Obtaining data on exposure**
Information about the exposure must be gathered to classify cohort members by the degree or level of exposure. Data sources include:
*   Interviews or mailed questionnaires from cohort members.
*   Review of medical or employment records.
*   Medical examinations or special tests (e.g., blood pressure, ECG).
*   Environmental surveys.

**3. Selection of comparison groups**
To accurately evaluate the exposed group, a comparable non-exposed group is required.
*   *Internal comparisons:* A single cohort is classified into different levels of exposure (e.g., comparing light, moderate, and heavy smokers).
*   *External comparisons:* Used when degree of exposure is unknown. A separate unexposed cohort is chosen (e.g., comparing radiologists with ophthalmologists).
*   *General population rates:* Comparing the exposed group's disease rate with the general population's disease rate.

**4. Follow-up**
This is the most critical challenge in a cohort study. The cohorts are followed under identical conditions to ascertain the outcome (disease or death). 
*   Methods include periodic medical exams, reviewing hospital records, and routine surveillance of death records. 
*   *Attrition* (loss to follow-up) must be minimized to prevent bias.

**5. Analysis**
The data is analyzed to find:
*   *Incidence Rates:* Calculated directly for both exposed and non-exposed groups.
*   *Estimation of Risk:* 
    *   **Relative Risk (RR):** Incidence among exposed / Incidence among non-exposed. It measures the *strength of association*.
    *   **Attributable Risk (AR):** Difference in incidence rates between the exposed and non-exposed groups. It reflects the extent to which the disease is attributed to the exposure.

> [!warning] Diagram Alert
> Flowchart demonstrating the design and progression of a Cohort Study, starting from a disease-free population, dividing into exposed and non-exposed groups, following them over time, and comparing the incidence of disease in both groups.

---

### Example of a Cohort Study
**The Framingham Heart Study**
*   Initiated in 1948 by the US Public Health Service in Framingham, Massachusetts.
*   **Objective:** To study the relationship of risk factors (like serum cholesterol, blood pressure, weight, and smoking) to the subsequent development of cardiovascular disease.
*   **Method:** A sample of 5,209 healthy individuals (aged 30-59) was followed up every 2 years for over 20 years. 
*   **Outcome:** The study successfully established that elevated blood cholesterol, smoking, hypertension, and obesity are major risk factors for developing Coronary Heart Disease (CHD).

---

### Advantages and Disadvantages of Cohort Study

| **Advantages** | **Disadvantages** |
| :--- | :--- |
| **Direct Calculation of Incidence:** It is the only observational study that can accurately calculate incidence rates. | **Time-Consuming & Expensive:** Requires long follow-up periods (sometimes decades) and substantial funding. |
| **Measures Relative Risk:** Provides a direct estimate of Relative Risk (RR). | **Loss to Follow-up (Attrition):** A major limitation. People may migrate, die of other causes, or lose interest, leading to attrition bias. |
| **Multiple Outcomes:** Several different disease outcomes related to a single exposure can be studied simultaneously (e.g., smoking causing lung cancer, CHD, and peptic ulcers). | **Not for Rare Diseases:** Highly unsuitable for investigating uncommon diseases due to the massive sample size required to catch a few cases. |
| **No Recall Bias:** Exposure is measured *before* the disease occurs, eliminating the memory biases seen in case-control studies. | **Hawthorne Effect:** The study itself may alter people's behavior (e.g., study subjects may quit smoking because they know they are being monitored). |
| **Establishes Temporality:** Clearly demonstrates that the cause (exposure) preceded the effect (disease), fulfilling the most vital criterion of causation. | **Ethical Problems:** If an exposure is proven harmful during the study, researchers are ethically obliged to intervene. |

---

### Clinical Relevance
Cohort studies are the **gold standard of observational epidemiology** for establishing causality. Clinically, they are the backbone of modern preventive medicine. For instance, the guidelines clinicians use today advising patients to stop smoking, manage blood pressure, and control cholesterol are directly derived from the monumental longitudinal tracking done in cohort studies like the Framingham Heart Study. By establishing *temporality*—proving the risk factor came before the disease—cohort studies give physicians the concrete evidence needed to implement primary prevention strategies.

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
