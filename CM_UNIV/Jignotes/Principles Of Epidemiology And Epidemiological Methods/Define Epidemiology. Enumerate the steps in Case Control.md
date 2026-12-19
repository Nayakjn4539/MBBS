---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 31
---
# Define Epidemiology. Enumerate the steps in Case Control

### **<u>Definition of Epidemiology</u>**

According to John M. Last (1988), which is the most widely accepted and modern definition, epidemiology is defined as:
*"The study of the distribution and determinants of health-related states or events in specified populations, and the application of this study to the control of health problems."*.

Other notable historical definitions include:
*   **Parkin (1873):** That branch of medical science which treats epidemics.
*   **Lilienfeld:** The study of the distribution of a disease or a physiological condition in human populations and of the factors that influence this distribution.
*   **MacMahon (1960):** The study of the distribution and determinants of disease frequency in man.

### **<u>Steps in a Case-Control Study</u>**

A case-control study is a type of analytical observational study that goes from *effect to cause* (retrospective). Both the exposure and the outcome have already occurred before the start of the study. 

> [!warning] Diagram Alert
> Flowchart showing Case-Control Study Design starting from Cases (Disease Present) and Controls (Disease Absent) on the right side and tracing arrows backward in time to Exposure Present or Absent on the left side

**Mnemonic to remember the steps:** **<u>S</u>**mart **<u>M</u>**edicos **<u>M</u>**easure **<u>A</u>**ccurately! 

1. **<u>S</u>**election of cases and controls
2. **<u>M</u>**atching
3. **<u>M</u>**easurement of exposure
4. **<u>A</u>**nalysis and interpretation

**1. Selection of Cases and Controls**
*   **Cases (Diseased):** Must be selected based on strictly specified diagnostic and eligibility criteria. Newly diagnosed (incident) cases are preferred over old (prevalent) cases. Sources for cases usually include hospitals or the general population.
*   **Controls (Non-diseased):** Must be free from the disease under study and should be as similar to the cases as possible. Possible sources include hospitals, relatives, neighbors, or the general population.

**2. Matching**
*   This is the process by which we select controls in such a way that they are similar to cases with regard to certain pertinent selected variables (e.g., age, sex, occupation). 
*   Matching is done to *eliminate confounding factors* (factors associated with both the exposure and the disease).

**3. Measurement of Exposure**
*   Information about past exposure should be obtained in *precisely the same manner* for both cases and controls to avoid biases. 
*   Data is typically obtained by interviews, questionnaires, or by studying past records (e.g., hospital records, employment records).

**4. Analysis and Interpretation**
The final step is to find out the exposure rates and estimate the disease risk. 
*   **Estimation of Disease Risk:** In a case-control study, incidence cannot be calculated, so we use an estimate of relative risk known as the **Odds Ratio (Cross Product Ratio)**.

| Study Groups | Exposure Present | Exposure Absent | Total |
| :--- | :---: | :---: | :---: |
| **Cases (Disease Present)** | a | c | a + c |
| **Controls (Disease Absent)** | b | d | b + d |

*   **Formula:** *Odds Ratio = ad / bc*.
*   If Odds Ratio > 1, there is a positive association between the exposure and the disease.

### **<u>Examples of Case-Control Studies</u>**

1. **Adenocarcinoma of Vagina:** An unusual cluster of rare vaginal adenocarcinoma in young women was investigated using a case-control study, which successfully linked the cancer to Diethylstilbestrol (DES) exposure *in utero* (their mothers took the drug during the first trimester).
2. **Oral Contraceptives and Thromboembolic Disease:** Established the increased risk of venous thrombosis and pulmonary embolism in women taking oral contraceptive pills.
3. **Thalidomide Tragedy:** Proved the strong association between maternal thalidomide intake during early pregnancy and severe congenital limb abnormalities (phocomelia) in babies.
4. **Smoking and Lung Cancer:** Sir Richard Doll and Austin Bradford Hill’s classic early case-control studies established the link between cigarette smoking and lung cancer.

### **<u>Clinical Relevance</u>**
Case-control studies are highly relevant and practically superior for investigating **rare diseases** or diseases with a very long latent period (e.g., cancers). Because they do not require following a large group of people for decades, they require comparatively fewer subjects, yield relatively quick results, and are highly cost-effective for clinicians and public health workers.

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
