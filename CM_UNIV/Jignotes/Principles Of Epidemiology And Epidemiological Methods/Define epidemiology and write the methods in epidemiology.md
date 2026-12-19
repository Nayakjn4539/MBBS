---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 38
---

# Define epidemiology and write the methods in epidemiology

### Definition of Epidemiology

Epidemiology is defined as **"The study of the distribution and determinants of health-related states or events in specified populations, and the application of this study to the control of health problems"** (John M. Last, 1988).

<u>Key Components:</u>
*   **Distribution:** Refers to the analysis of the disease pattern by *time, place, and person* (Descriptive Epidemiology).
*   **Determinants:** Identifies the underlying causes or risk factors of the disease (Analytical Epidemiology).
*   **Health-related states:** Includes not only diseases but also events like accidents, physiological states, and healthcare utilization.
*   **Specified populations:** The unit of study is a defined population, unlike clinical medicine where the unit is an individual patient.

---

### Methods in Epidemiology

> [!warning] Diagram Alert
> Flowchart classifying Epidemiological Methods into Observational (Descriptive, Analytical) and Experimental (Randomized, Non-randomized)

Epidemiological methods are broadly classified into two main categories: **Observational** and **Experimental**. 

**💡 Mnemonic:** To remember the main study designs, use **"O DAE!"** 
*   **O**bservational
*   **D**escriptive 
*   **A**nalytical
*   **E**xperimental

| Broad Category | Sub-type | Unit of Study | Main Purpose |
| :--- | :--- | :--- | :--- |
| **1. Observational Studies** | **A. Descriptive Studies** | Populations | *Hypothesis Formulation* by describing disease distribution (Time, Place, Person). |
| | **B. Analytical Studies** | | *Hypothesis Testing* to determine association. |
| | *i. Ecological/Correlational* | Population | Compares groups rather than individuals. |
| | *ii. Cross-sectional (Prevalence)*| Individual | Snapshot of population at a single point in time. |
| | *iii. Case-control (Retrospective)*| Individual | Proceeds from *Effect to Cause*. |
| | *iv. Cohort (Prospective)* | Individual | Proceeds from *Cause to Effect*. |
| **2. Experimental Studies** | **A. Randomized Controlled Trial (RCT)**| Patients | *Hypothesis Confirmation* via clinical intervention. |
| | **B. Field Trial** | Healthy people | Preventive interventions (e.g., vaccine trials). |
| | **C. Community Trial** | Communities | Interventions applied to whole communities (e.g., water fluoridation). |

---

### Associated Factor vs. Causative Factor

It is a fundamental rule in epidemiology that *correlation does not imply causation*. Events are considered associated when they occur together more frequently than expected by chance, but this does not always mean one caused the other.

| Feature | Associated Factor | Causative Factor |
| :--- | :--- | :--- |
| **Definition** | A variable that occurs together with a disease more often than expected by chance (statistical dependence). | An agent, substance, or force whose presence, lack, or alteration directly produces the disease. |
| **Relationship** | May be spurious, indirect, or direct. | A direct, often biologically plausible, cause-and-effect relationship. |
| **Reversibility** | Removing the associated factor may *not* prevent the disease if it is just a confounding variable. | Removing or controlling the causative factor significantly reduces or eliminates the disease. |

**Examples for Clarity:**
1.  *Indirect Association:* **Altitude and Endemic Goiter**. 
    Endemic goiter is commonly seen in people living at high altitudes (an *associated factor*). However, altitude itself does not cause goiter. The true *causative factor* is the environmental **deficiency of iodine** in the soil and water at those altitudes.
2.  *Direct Causation:* **Smoking and Lung Cancer**. 
    Smoking is directly linked to cellular damage that leads to neoplasia, making it a *causative factor* for lung cancer, fulfilling Hill's criteria of causality like temporality and dose-response relationship.

---

### Relative Risk (RR) and Attributable Risk (AR)

Both are measures used to estimate the risk of a disease in an exposed population compared to an unexposed population, typically derived from **Cohort Studies**.

#### 1. Relative Risk (RR)
Also known as the *Risk Ratio*, it is the ratio of the incidence of the disease among the exposed to the incidence among the non-exposed. 

*   **Formula:** $RR = \frac{\text{Incidence of disease among exposed}}{\text{Incidence of disease among non-exposed}}$
*   **Interpretation:** It is a direct measure of the **strength of the association** between a suspected cause and effect. 
    *   *RR > 1:* Positive association (Exposure increases disease risk).
    *   *RR = 1:* No association.
    *   *RR < 1:* Negative/Protective association.
*   **Application in Public Health:** RR is vital for *etiological inquiries*. It helps clinicians and epidemiologists confirm whether a suspected risk factor actually causes a disease. The larger the RR, the stronger the causal link.

#### 2. Attributable Risk (AR)
Also known as the *Risk Difference*, it is the difference in incidence rates of disease between an exposed group and a non-exposed group, usually expressed as a percentage.

*   **Formula:** $AR = \frac{\text{Incidence among exposed} - \text{Incidence among non-exposed}}{\text{Incidence among exposed}} \times 100$
*   **Interpretation:** It indicates the extent to which the disease in the exposed cohort can be *attributed* directly to the exposure.
*   **Application in Public Health:** AR highlights the **potential public health impact**. It provides a clear estimate of the amount of disease that could be successfully eliminated if the specific risk factor were removed. This helps public health administrators allocate funds and prioritize preventive health actions.

**💡 Mnemonic to Differentiate RR & AR:**
*   **R**elative **R**isk = **R**elationship (**Strength** of etiology)
*   **A**ttributable **R**isk = **A**ction (Public health **Impact**)

**🩺 Clinical Relevance:**
If a patient asks a doctor, *"How much higher is my chance of getting lung cancer because I smoke?"*, the doctor uses **Relative Risk (RR)** to answer (e.g., "You are 10 times more likely"). However, if a health minister asks, *"How many lung cancer cases will we prevent nationwide if we ban smoking?"*, the epidemiologist uses **Attributable Risk (AR) / Population Attributable Risk (PAR)** to answer (e.g., "We can prevent 90% of cases").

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
