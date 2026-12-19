---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 72
---

# Explain “Bias” in research with an example

### **Bias in Epidemiological Research**

**Bias** is defined as any *systematic error* in an epidemiological study occurring during data collection, compilation, analysis, or interpretation, which results in an incorrect estimation of the association between exposure and the risk of disease. 

Unlike random errors (sampling errors) which occur due to chance and can be minimized by increasing the sample size, bias produces results that differ in a systematic manner from the true values and *cannot* be completely eliminated merely by increasing the number of study subjects.

> [!warning] Diagram Alert
> A flowchart showing the classification of Potential Errors in Epidemiological Studies branching into Random Errors (Chance) and Systematic Errors (Bias), with Bias further branching into Selection Bias, Information Bias, and Analyzer Bias.

---

### **Classification and Types of Bias**

Biases are predominantly grouped into three major categories based on the source of the error: **Subject bias**, **Investigator bias**, and **Analyzer bias**.

| Type of Bias | Description | Example / Characteristics |
| :--- | :--- | :--- |
| **Selection Bias** | The groups to be compared are differentially susceptible to the outcome of interest even before the experimental maneuver is performed. | Arises when using different criteria for selecting cases and controls, making the sample unrepresentative of the parent population. |
| **Recall Bias (Memory Bias)** | Cases are more likely to remember past exposures correctly or distinctly than healthy controls. | A mother of a child with a congenital anomaly will remember minor illnesses or mild drug use during pregnancy much better than a mother with a healthy baby. |
| **Berksonian Bias (Admission Rate Bias)** | A specific type of selection bias seen in hospital-based case-control studies due to different rates of admission to hospitals for people with different diseases. | Comparing lung cancer patients to bladder cancer patients in a hospital setting, where admission rates for these two conditions drastically differ. |
| **Interviewer Bias** | The interviewer consciously or subconsciously gathers selective data, often devoting more time to interviewing cases than controls. | Knowing the hypothesis, an interviewer probes much deeper into the smoking history of a lung cancer patient than a healthy control. |
| **Hawthorne Effect (Attention Bias)** | Study subjects systematically alter their behavior simply because they know they are being observed. | Workers improving their hygiene practices only when the health inspector is present in the factory. |
| **Neyman Bias (Prevalence-Incidence Bias)** | Bias due to missing out on fatal cases, very mild/silent cases, or cases of extremely short duration from a study. | Studying myocardial infarction in a clinic but missing patients who died instantly before reaching the hospital. |
| **Lead Time Bias** | Over-estimation of survival time due to the backward shift in the starting point of diagnosis, usually introduced by screening procedures. | Early screening detects cancer 2 years earlier, making it look like the patient lived 2 years longer, even if the actual time of death remains unchanged. |

---

### **Real-World Example of Bias: Recall Bias**
Imagine a **Case-Control Study** examining the association between prenatal alcohol use and major structural birth defects. 
*   **The Scenario:** Researchers interview mothers of 30 newborns with birth defects (Cases) and 90 healthy newborns (Controls) about their alcohol consumption during pregnancy.
*   **The Bias:** Mothers of infants with birth defects, searching for a reason for their child's condition and perhaps feeling guilt, might consciously or subconsciously withhold or distort information about their alcohol use. Conversely, mothers of healthy infants might answer casually.
*   **The Result:** The systematic underreporting by the "Cases" group artificially distorts the data, potentially creating a false *protective* association (e.g., suggesting alcohol prevents birth defects), completely opposing the true biological facts.

---

### **💡 Mnemonic to Remember Important Biases**
**B**ad **R**esearchers **I**nvent **S**illy **H**ypotheses
*   **B**erksonian Bias
*   **R**ecall Bias
*   **I**nterviewer Bias
*   **S**election Bias
*   **H**awthorne Effect

---

### **Clinical Relevance & Prevention of Bias**

If left unchecked, bias can exaggerate an observed association, dilute it, or even create entirely false associations between a risk factor and a disease. 

*To eliminate or minimize bias, the following epidemiological techniques are employed:*

1.  **Blinding (Masking):** Best used to eliminate information/observation bias.
    *   *Single Blinding:* Study subjects are unaware of the treatment they are receiving (Minimizes **Subject Bias**).
    *   *Double Blinding:* Both study subjects and investigators are unaware of the treatment allocation (Minimizes **Subject Bias + Investigator Bias**).
    *   *Triple Blinding:* Subjects, investigators, and data analyzers are all unaware (Minimizes **Subject Bias + Investigator Bias + Analyzer Bias**).
2.  **Randomization:** Ensures that both known and unknown confounding factors are distributed equally among the study and control groups. This is the ultimate method to eliminate **Selection Bias**.
3.  **Standardized Protocols:** Using clearly written protocols, highly objective close-ended questions, and training observers helps minimize interviewer bias. Allowing strictly equal interview time for both cases and controls reduces interviewer bias.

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
