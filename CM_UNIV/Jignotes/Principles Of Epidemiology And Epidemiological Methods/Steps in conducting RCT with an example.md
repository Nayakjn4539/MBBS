---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 58
---

# Steps in conducting RCT with an example

### Steps in Conducting a Randomized Controlled Trial (RCT)

A Randomized Controlled Trial (RCT) is an epidemiological experiment and the gold standard for evaluating the safety and efficacy of new therapeutic or preventive measures. 

> [!warning] Diagram Alert
> A flowchart depicting the 6 sequential steps of a Randomized Controlled Trial, starting from the Protocol and ending at Assessment

*Here is a funny and easy mnemonic to remember the sequential steps of an RCT:*
> 🧠 **Mnemonic:** **P**lease **P**op **R**andom **M**edicine **F**or **A**ssessment
> * **P** - **P**rotocol
> * **P** - **P**opulation selection
> * **R** - **R**andomization
> * **M** - **M**anipulation
> * **F** - **F**ollow-up
> * **A** - **A**ssessment

#### 1. Drawing up a Protocol
One of the essential features of an RCT is that the study is conducted under a strict, written protocol.
*   It specifies the aims, objectives, questions to be answered, criteria for the selection of study and control groups, sample size, allocation procedures, and the exact treatments to be applied.
*   The protocol aims at preventing bias and reducing sources of error.
*   Preliminary test runs (pilot studies) may be conducted beforehand to ensure operational feasibility.

#### 2. Selecting Reference and Experimental Populations
The participants of the trial must be carefully selected to ensure validity.

| **Population Type** | **Description** |
| :--- | :--- |
| **Reference (Target) Population** | The broader population to which the findings of the successful trial will be ultimately applied (e.g., all hypertensive patients globally). |
| **Experimental (Study) Population** | The actual group of individuals that participates in the experimental study, derived from the reference population. |

*   **Criteria for the Experimental Population:**
    *   Must give **_informed consent_** after being fully apprised of the study's purpose, procedures, and potential dangers.
    *   Must be representative of the reference population.
    *   Must be fully qualified/eligible (e.g., fully susceptible to the disease or having the condition under study).

#### 3. Randomization
Randomization is the **_heart_** of a controlled trial.
*   It is a statistical procedure by which participants are allocated into either the "study" (experimental) group or the "control" (reference) group.
*   Every individual gets an equal and known chance of being allocated to either group.
*   **Why is it crucial?** It eliminates selection bias and ensures that *both known and unknown* confounding factors are distributed equally between the two groups. This allows for strict comparability so that "like can be compared with like".

#### 4. Manipulation (Intervention)
Having formed the study and control groups, the investigator deliberately applies, withdraws, or reduces the suspected causal factor or new treatment.
*   The study group receives the intervention (the *independent variable*), while the control group receives a placebo or standard care.

#### 5. Follow-up
Both the experimental and control groups are observed and examined at defined intervals of time.
*   Follow-up must be done in a **standard manner, with equal intensity, and under the same circumstances**.
*   **_Attrition_**: Some losses to follow-up are inevitable due to migration, loss of interest, or death. Every effort must be made to minimize attrition to maintain the trial's validity.

#### 6. Assessment of Outcome
The final step is assessing the outcomes and comparing the incidence of disease, survival, or recovery between the two groups.
*   **Positive results:** Benefits such as reduced incidence, severity of the disease, or cost-effectiveness.
*   **Negative results:** Severity and frequency of side effects, complications, or death.
*   **Blinding:** To remove subjective human bias (subject variation, observer bias, and evaluation bias), blinding techniques are employed. 
    *   *Single-blind:* Patient does not know the group allocation.
    *   *Double-blind:* Neither the patient nor the doctor knows.
    *   *Triple-blind:* The patient, the doctor, and the data analyst are all blinded.

---

### Real-World Example of an RCT

**Hypothesis:** Evaluating the efficacy of a newly developed anti-hypertensive drug.

1.  **Protocol:** The research team drafts a protocol stating that the new drug will be compared to a placebo over a 1-month period to evaluate its blood-pressure-lowering effect.
2.  **Population:** 24 hypertensive patients are selected from the general hypertensive population (reference population) to form the study population. All provide informed consent.
3.  **Randomization:** The 24 patients are randomly allocated into two equal groups of 12 using random number tables.
4.  **Manipulation:** Group A (experimental) receives the new anti-hypertensive drug. Group B (control) receives a placebo that looks exactly like the new drug.
5.  **Follow-up:** All 24 patients are followed strictly for a period of 1 month, with their symptoms and vitals monitored.
6.  **Assessment:** At the end of the month, the blood pressures of all patients are measured. *Double-blinding* is maintained so that neither the patients nor the treating physicians know who received the active drug. The difference in blood pressure reduction between Group A and Group B is statistically analyzed to determine the true efficacy of the drug.

> 🩺 **Clinical Relevance:** RCTs are considered the highest standard of primary clinical research. Whenever a new drug, surgical procedure, or vaccine is introduced, an RCT ensures that the observed benefits are genuinely due to the intervention and not due to chance, bias, or underlying patient characteristics.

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
