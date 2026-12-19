---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 33
---

# What are the types of analytical epidemiological study

### **Types of Analytical Epidemiological Studies**

Analytical epidemiology aims to test etiological hypotheses to identify the underlying causes or risk factors of a disease. The unit of study in these investigations can be either individuals or entire populations. 

The four major types of analytical epidemiological studies are:
1. **Ecological (or Correlational) Study:** The unit of study is an aggregate population (e.g., a village, town, or country).
2. **Cross-Sectional (or Prevalence) Study:** The unit of study is the individual. Exposure and outcome are assessed simultaneously, providing a snapshot of the population at a single point in time.
3. **Case-Control (or Retrospective) Study:** The unit of study is the individual. The inquiry proceeds backward from *effect to cause*.
4. **Cohort (or Prospective) Study:** The unit of study is the individual. The inquiry proceeds forward from *cause to effect*.

> **💡 Mnemonic to remember the types of Analytical Studies:**
> **E**very **C**at **C**onsumes **C**heese
> * **E**cological
> * **C**ross-sectional
> * **C**ase-Control
> * **C**ohort

---

### **Steps of a Case-Control Study**

A case-control study is a retrospective study that involves two populations—cases (diseased) and controls (healthy). It looks backward in time to determine if the proportion of individuals exposed to a specific risk factor was higher in cases than in controls.

> [!warning] Diagram Alert
> Flowchart depicting the design of a Case-Control Study, showing the backward direction of inquiry starting from Cases (Disease present) and Controls (Disease absent) tracing back to past Exposure status

There are **four basic steps** in conducting a case-control study:

#### **1. Selection of Cases and Controls**
*   **Selection of Cases:**
    *   *Diagnostic Criteria:* A rigid and precise diagnostic definition of the disease and its specific stage must be established before the study begins.
    *   *Eligibility Criteria:* Usually, only newly diagnosed (*incident*) cases within a specified time frame are included, rather than old (*prevalent*) cases.
    *   *Sources:* Cases are predominantly drawn from hospitals or the general population.
*   **Selection of Controls:**
    *   Controls must be completely free from the disease under study and should be as similar to the cases as possible in all other respects.
    *   *Sources:* Hospitals (admitted for a different illness), relatives (avoid siblings for genetic studies), neighbourhood, or the general population.
    *   *Sample Size:* Usually a **1:1 ratio** is used for large studies. For rare diseases with a small number of cases, up to **4 controls per case (1:4 ratio)** can be selected to increase statistical power.

#### **2. Matching**
*   Matching is the active process of selecting controls so they are similar to cases regarding pertinent variables (e.g., age, sex, occupation) that might independently influence the disease outcome.
*   **Purpose:** The primary goal of matching is to eliminate the distorting effect of **confounding factors**.
*   *Crucial Rule:* The suspected etiological risk factor (exposure) must *never* be matched; if it is, its etiological role cannot be investigated.
*   Common methods include group matching and pair matching.

#### **3. Measurement of Exposure**
*   Information about past exposure should be obtained in *precisely the same manner* for both cases and controls to ensure comparability.
*   Methods include structured interviews, questionnaires, or reviewing past records (e.g., hospital, employment, or birth records).
*   Researchers must be highly vigilant to prevent **Bias**, particularly *Recall Bias* (where diseased cases remember past exposures more vividly than healthy controls) and *Interviewer Bias*.

#### **4. Analysis and Interpretation**
The final step evaluates the collected data to find the exposure rates and estimate the disease risk:
*   **Exposure Rates:** Comparing the frequency of exposure to the suspected factor in the case group versus the control group.
*   **Estimation of Risk:** Because a case-control study lacks a denominator of the total population at risk, it *cannot* calculate true incidence or Relative Risk directly. Instead, it uses the **Odds Ratio (Cross-Product Ratio)** as an estimate of Relative Risk.

| | Disease Present (Cases) | Disease Absent (Controls) |
| :--- | :---: | :---: |
| **Exposure Present** | a | b |
| **Exposure Absent** | c | d |

*   **Formula:** **Odds Ratio = ad / bc**

> **💡 Mnemonic to remember the steps of a Case-Control Study:**
> **S**mart **M**onkeys **M**unch **A**pples
> * **S**election of cases & controls
> * **M**atching
> * **M**easurement of exposure
> * **A**nalysis and interpretation

---

### **Clinical Relevance**
Case-control studies are highly relevant in clinical and public health research because they are exceptionally well-suited to investigate **rare diseases** (e.g., adenocarcinoma of the vagina following maternal DES exposure, or phocomelia after thalidomide use). Because they do not require following a large population forward in time, they are rapid, relatively inexpensive, and allow clinicians to investigate *multiple risk factors simultaneously* for a single clinical outcome without major ethical concerns.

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
