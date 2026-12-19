---
status: Done
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 32
---

# Define Epidemiology. Classify the various Epidemiological studies. Explain

### Definition of Epidemiology

Epidemiology is defined as **“the study of the distribution and determinants of health-related states or events in specified populations, and the application of this study to the control of health problems”** (John M. Last, 1988). 

It focuses on three core components:
1. **Disease Frequency:** Measuring the magnitude of health problems in the form of rates, ratios, and proportions.
2. **Distribution of Disease:** Identifying patterns of disease occurrence by *time, place, and person* (Descriptive Epidemiology).
3. **Determinants of Disease:** Testing etiological hypotheses and identifying underlying causes or risk factors (Analytical Epidemiology).

---

### Classification of Epidemiological Studies

Epidemiological studies are broadly classified into two main categories: **Observational** (where nature takes its course) and **Experimental** (where the investigator intervenes).

> [!warning] Diagram Alert
> Flowchart classifying Epidemiological Studies into Observational (Descriptive, Analytical) and Experimental (RCT, Field, Community trials)

| Type of Epidemiological Study | Unit of Study | Purpose / Key Feature |
| :--- | :--- | :--- |
| **1. Observational Studies** | | |
| *a. Descriptive Studies* | Populations/Individuals | Hypothesis *formulation*. |
| *b. Analytical Studies* | | Hypothesis *testing*. |
|  i. Ecological (Correlational) | Populations | Compares group data; prone to *ecological fallacy*. |
|  ii. Cross-sectional (Prevalence) | Individuals | Snapshot of a population at a single point in time. |
|  iii. Case-control (Retrospective)| Individuals | Proceeds from *effect to cause*; estimates Odds Ratio. |
|  iv. Cohort (Prospective/Follow-up)| Individuals | Proceeds from *cause to effect*; yields Incidence & Relative Risk. |
| **2. Experimental Studies** | | Hypothesis *confirmation*. |
| *a. Randomized Controlled Trial (RCT)*| Patients | Evaluates clinical therapies/drugs. |
| *b. Field Trial* | Healthy people | Evaluates preventive measures (e.g., vaccines). |
| *c. Community Trial* | Communities | Evaluates community-wide interventions (e.g., water fluoridation). |

---

### Steps in Conducting a Randomized Controlled Trial (RCT)

A Randomized Controlled Trial (RCT) is an epidemiological experiment and is considered the *gold standard* for evaluating the efficacy of new drugs or therapies. 

**Funny Mnemonic for RCT Steps:** 
**<u>P</u>**lease **<u>P</u>**repare **<u>R</u>**eal **<u>M</u>**edicine **<u>F</u>**or **<u>A</u>**ssessment!
1. **<u>P</u>**rotocol drawing
2. **<u>P</u>**opulation selection
3. **<u>R</u>**andomization
4. **<u>M</u>**anipulation
5. **<u>F</u>**ollow-up
6. **<u>A</u>**ssessment

#### 1. Drawing up a Protocol
An RCT is conducted under a strict written protocol that specifies the aims, objectives, sample size, criteria for subject selection, treatment details, and allocation procedures. 
*   **Purpose:** It prevents bias and reduces sources of error. Once agreed upon, the protocol must be strictly adhered to throughout the study. 

#### 2. Selecting Reference and Experimental Populations
*   **Reference (Target) Population:** The broad population to which the findings of the successful trial will be applied (e.g., all patients with coronary artery disease).
*   **Experimental (Study) Population:** The actual group of people participating in the study. They must fulfill three essential criteria:
    1. Give *informed consent*.
    2. Be *representative* of the reference population.
    3. Be *eligible* (qualified) for the trial (e.g., susceptible to the disease under study).

#### 3. Randomization (The "Heart" of the Trial)
Randomization is a statistical procedure where participants are allocated into an "Experimental Group" (receiving the intervention) and a "Control/Reference Group" (receiving placebo or standard care). 
*   **Importance:** It ensures that participants have an *equal and known chance* of falling into either group.
*   **Eliminates Bias:** It entirely eliminates *selection bias*.
*   **Ensures Comparability:** Randomization distributes both *known and unknown confounding factors* equally between the two groups, making them perfectly comparable.

#### 4. Manipulation (Intervention)
The investigator deliberately applies, withdraws, or reduces the suspected causal factor (e.g., a new drug or vaccine) in the experimental group while keeping the control group unchanged. 
*   This creates an *independent variable* whose effect is later measured as the final outcome.

#### 5. Follow-up
Both experimental and control groups are examined at defined intervals of time, in a *standard manner, with equal intensity, and under identical circumstances*. 
*   **Attrition:** Losses to follow-up due to death, migration, or loss of interest. High attrition invalidates the trial, so efforts must be made to minimize it.

#### 6. Assessment of Outcome
The final step is evaluating the trial's outcome, which is measured in terms of:
*   **Positive results:** Benefits like reduced incidence, improved survival, or lower severity of disease.
*   **Negative results:** Side effects, complications, or death. 

To prevent human errors and bias during assessment, **Blinding** is heavily utilized:
*   *Single-blind:* The patient does not know which treatment they are receiving (removes subject bias).
*   *Double-blind:* Neither the patient nor the doctor knows the treatment allocation (removes subject and investigator bias).
*   *Triple-blind:* The patient, the doctor, and the data analyzer are all kept in the dark (removes subject, investigator, and analyzer bias).

> [!warning] Diagram Alert
> Flowchart depicting the 6 sequential steps of an RCT: Protocol -> Population Selection -> Randomization -> Manipulation -> Follow-up -> Assessment

---

### 💡 Clinical Relevance
In **Evidence-Based Medicine (EBM)**, RCTs (specifically systematic reviews and meta-analyses of multiple RCTs) are positioned at the absolute top of the evidence pyramid. Whenever a new drug or vaccine is introduced into clinical practice, it must successfully pass through Phase III clinical trials, which are essentially large-scale, multi-centric RCTs comparing the new intervention against existing gold-standard treatments.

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
