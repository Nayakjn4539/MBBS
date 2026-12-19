---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 41
---

# Bias in case control study

### Definition of Bias
**Bias** is defined as any *systematic error* in an epidemiological study that results in an incorrect estimation of the association between exposure and the risk of disease. It can occur during data collection, compilation, analysis, and interpretation. Because case-control studies look backward from *effect to cause*, they are particularly highly susceptible to various biases.

---

### Common Biases in Case-Control Studies

To remember the major biases seen in case-control studies, use this funny and easy-to-remember mnemonic:
**Mnemonic:** **CRIBS** 
*(Think: "Babies in **CRIBS** are systematically biased towards their mothers!")*

*   **C** – **C**onfounding Bias
*   **R** – **R**ecall Bias
*   **I** – **I**nterviewer Bias
*   **B** – **B**erksonian Bias
*   **S** – **S**election Bias

#### 1. Recall Bias (Memory Bias)
*   **What it is:** When cases and controls are asked about their past history, cases (who are suffering from the disease) are more likely to vividly remember and report certain events or exposures compared to healthy controls.
*   **Example:** A mother who delivered a baby with a congenital anomaly (case) will meticulously recall every single pill she took during pregnancy, whereas a mother with a normal baby (control) might forget.
*   **How to minimize:** Verify exposure history using objective past medical records rather than relying solely on patient memory.

#### 2. Berksonian Bias (Admission Rate Bias)
*   **What it is:** A specific type of selection bias named after Dr. Joseph Berkson. It arises because of the *different rates of admission to hospitals* for people with different diseases.
*   **Example:** If both cases and controls are selected from hospitalized patients, the controls do not represent the general healthy population, creating a false/spurious association.
*   **How to minimize:** Use community-based or neighborhood controls instead of purely hospital-based controls. 

#### 3. Selection Bias (Susceptibility Bias)
*   **What it is:** Occurs when the cases and controls selected for the study are *not truly representative* of cases and controls in the general population. The two groups are differentially susceptible to the outcome of interest from the very beginning.
*   **How to minimize:** Use strict, well-defined eligibility and diagnostic criteria for selecting both cases and controls. 

#### 4. Interviewer Bias
*   **What it is:** A subjective error that occurs when the interviewer already knows the study hypothesis and knows who the cases and controls are. The interviewer may subconsciously or consciously question the cases much more thoroughly than the controls regarding the suspected risk factor.
*   **How to minimize:** Can be eliminated by **blinding** (e.g., Double-blinding where the interviewer does not know the disease status of the subject) and by allocating strictly equal interview time to both cases and controls.

#### 5. Bias due to Confounding
*   **What it is:** Occurs when a third factor is associated with both the exposure and the disease, and is distributed unequally between the study and control groups. 
*   **How to minimize:** The most effective way to remove confounding bias in a case-control study is through **matching** (selecting controls so they are similar to cases in regards to the confounding variable, like age or sex).

---

### Summary of Biases and Prevention Strategies

| **Type of Bias** | **Source of Error** | **Best Preventive Strategy** |
| :--- | :--- | :--- |
| **R**ecall Bias | Patient's memory differential | Use objective medical records |
| **I**nterviewer Bias | Investigator probing | Double blinding, standard interview time |
| **B**erksonian Bias | Hospital admission rates | Choose population/neighborhood controls |
| **S**election Bias | Flawed sampling/recruitment | Strict inclusion/exclusion criteria |
| **C**onfounding Bias | Unequal distribution of 3rd factor | **Matching** cases and controls |

---

> [!warning] Diagram Alert
> Flowchart illustrating the different stages of a case-control study (Selection -> Exposure Ascertainment -> Analysis) and highlighting exactly where specific biases enter the study process (e.g., Selection and Berksonian bias at the "Selection" stage, Recall and Interviewer bias at the "Exposure Ascertainment" stage).

---

### 🩺 Clinical Relevance 
Understanding these biases is the bedrock of **Evidence-Based Medicine (EBM)**. If a medical officer or researcher relies on a deeply biased case-control study, they might establish a false "cause-and-effect" relationship. For example, failing to account for *Berksonian bias* might lead a clinician to falsely believe a common harmless lifestyle habit causes a severe disease simply because hospitalized patients happen to share that habit. Recognizing bias ensures that public health guidelines and clinical protocols are based on true associations, not systematic errors.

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
