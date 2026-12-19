---
status: pending
tags: []
subject: Community medicine
topic: Screening For Disease
up: 98
---

# Define Screening. Enumerate the criteria of screening test

### **<u>Definition of Screening</u>**

**Screening** is defined as the *"search for unrecognized disease or defect by means of rapidly applied tests, examinations, or other procedures in apparently healthy individuals"*. 

It is a core component of secondary prevention, aimed at identifying "apparently abnormal" individuals from a large group of "apparently healthy" individuals, so they can be brought under medical supervision and treated early.

---

### **<u>Criteria for Screening</u>**

Before initiating any screening program, it must be scientifically, ethically, and financially justified. According to the WHO, the principles of screening are broadly classified into two categories: **Criteria for the Disease** and **Criteria for the Screening Test**.

#### **1. Criteria for the Disease**
Not all diseases are suitable for screening. A disease must fulfill the following criteria to be considered for a mass screening program:

*   **I**mportant health problem: The condition should have a high prevalence and be a recognized public health issue.
*   **L**atent or early asymptomatic stage: There must be a recognizable preclinical phase.
*   **N**atural history understood: The progression from latent to declared disease must be adequately understood to know when the process ceases to be reversible.
*   **T**est availability: A suitable test must exist to detect the disease prior to the onset of signs and symptoms.
*   **T**reatment availability: An effective and acceptable treatment must be available for the disease.
*   **F**acilities available: There must be adequate facilities for the confirmation of diagnosis and subsequent treatment.
*   **P**olicy agreed upon: There must be a clear consensus on whom to treat as patients (e.g., borderline diabetes or lower ranges of hypertension).
*   **B**enefits exceed risks: The expected benefits (e.g., lives saved) must outweigh the risks and costs of early detection.

> **💡 Funny Mnemonic to remember Disease Criteria:**
> **"I L**ike **N**o **T**est **T**hat **F**ails **P**atients **B**adly**"**
> *   **I** = **I**mportant health problem
> *   **L** = **L**atent stage present
> *   **N** = **N**atural history understood
> *   **T** = **T**est available
> *   **T** = **T**reatment available
> *   **F** = **F**acilities available
> *   **P** = **P**olicy agreed upon
> *   **B** = **B**enefits exceed risks

#### **2. Criteria for the Screening Test**
The screening test itself must possess specific qualities to be applied to a large, apparently healthy population:

*   **Acceptability:** The test must be highly acceptable to the people. Tests that are painful, discomforting, or embarrassing (e.g., routine mass vaginal or rectal examinations) will have poor compliance.
*   **Repeatability (Reliability / Precision / Reproducibility):** The test must give consistent results when repeated more than once on the same individual under the same conditions. Repeatability depends on three major factors:
    1.  *Observer Variation:* Includes *intra-observer* (same observer getting different results) and *inter-observer* (different observers getting different results) variations.
    2.  *Biological (Subject) Variation:* Fluctuation in the parameter measured, changes in patient perception, or regression to the mean.
    3.  *Errors relating to Technical Methods:* Defective instruments, faulty reagents, or erroneous calibration.
*   **Validity (Accuracy):** This is the extent to which the test accurately measures what it purports to measure. It must effectively separate those who have the disease from those who do not. It has two main components:
    *   *Sensitivity:* Ability to correctly identify all those who *have* the disease (True Positives).
    *   *Specificity:* Ability to correctly identify all those who *do not have* the disease (True Negatives).
*   **Simplicity and Rapidity:** The test should be easy to administer by paramedical staff and yield quick results.
*   **Safety:** The procedure must not harm the individual undergoing the screening.
*   **Low Cost:** It must be economically viable to apply on a mass scale.
*   **Yield:** The amount of previously unrecognized disease that is diagnosed as a result of the screening effort. High yield is often achieved by doing *High-Risk/Selective Screening* rather than mass screening.

> **💡 Mnemonic to remember Test Criteria:**
> **"A R**eally **V**alid **S**creening **S**aves **C**ost & **Y**ields**"**
> *   **A** = **A**cceptability
> *   **R** = **R**epeatability (Reliability)
> *   **V** = **V**alidity (Accuracy)
> *   **S** = **S**implicity
> *   **S** = **S**afety
> *   **C** = **C**ost (Low)
> *   **Y** = **Y**ield

---

### **<u>Differences Between Screening and Diagnostic Tests</u>**

For exam purposes, it is crucial to differentiate between a screening test and a diagnostic test:

| Feature | Screening Test | Diagnostic Test |
| :--- | :--- | :--- |
| **Done on** | Apparently healthy or asymptomatic individuals | Sick individuals or those with indications/symptoms |
| **Applied to** | Groups or populations | Single patients/individuals |
| **Test results** | Arbitrary and final | Not final; modified in light of new clinical evidence |
| **Based on** | One criterion or cut-off point | Evaluation of symptoms, signs, and lab findings |
| **Accuracy** | Relatively less accurate | More accurate |
| **Cost** | Less expensive | More expensive |
| **Time taken** | Relatively rapid | Time-consuming |
| **Basis for treatment**| Cannot be used as a definitive basis for treatment | Used as a firm basis for treatment |
| **Initiative from** | Investigator or healthcare agency | Patient presenting with a complaint |

---

### **<u>Clinical Relevance</u>**

**Lead Time & Lead Time Bias:** 
When screening for a chronic disease (e.g., Cervical Cancer via Pap smear or Breast Cancer via Mammography), the goal is to utilize the **Lead Time**. 
*   *Lead time* is the advantage gained by screening—it is the period between diagnosis by early detection (screening) and diagnosis by other means (when symptoms finally appear). 
*   Clinically, early detection is only beneficial if treating the disease early alters its natural history, preventing the patient from reaching a "final critical point" beyond which treatment is useless. 
*   *Lead Time Bias* occurs when survival appears to be prolonged simply because the disease was detected earlier, but the actual course of the disease and age at death remain unchanged.

> [!warning] Diagram Alert
> Flowchart illustrating the concepts of Lead Time and Screening Time in the natural history of a disease, showing the progression from Disease Onset -> First Possible Point of Detection -> Final Critical Point -> Usual Time of Diagnosis.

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
