---
status: pending
tags: []
subject: Community medicine
topic: Screening For Disease
up: 100
---

# Define Screening. Add a note on different types

### DEFINITION OF SCREENING

**Screening** is defined as the active search for unrecognized disease or defect by means of rapidly applied tests, examinations, or other procedures in *apparently healthy individuals*. 

Screening is essentially a **Secondary Level of Prevention**. It is important to note that a screening test is *not* a diagnostic test; it is an initial examination that sorts out apparently healthy people from those who probably have the disease.

> [!warning] Diagram Alert
> Flowchart depicting the iceberg phenomenon of disease, showing the "floating tip" as clinical cases and the "submerged portion" as the latent or pre-symptomatic cases which are the target of screening programmes.

---

### TYPES OF SCREENING

**Mnemonic to remember the types of screening:**
👉 ***M*y *H*uge *M*onkey *M*akes *O*utstanding *P*ancakes** 
(*M*ass, *H*igh-risk, *M*ultiphasic, *M*ultipurpose, *O*pportunistic, *P*rescriptive/Prospective)

1. **<u>M</u>ass Screening:** 
   This involves screening the *whole population* or a major subgroup, irrespective of the particular risk an individual may run of contracting the disease. 
   * *Example:* Universal neonatal screening for phenylketonuria (PKU).

2. **<u>H</u>igh-Risk (Selective) Screening:**
   Screening is applied selectively to high-risk groups based on epidemiological research. It is the most productive and economically viable method of screening.
   * *Example:* Screening for HIV among commercial sex workers or Pap smears for cervical cancer in lower socio-economic groups.

3. **<u>M</u>ultiphasic Screening:**
   The application of two or more screening tests in combination to a large number of people at one time. 
   * *Example:* A panel of chemical and hematological blood tests, urine examination, and audiometry done together.

4. **<u>M</u>ultipurpose Screening:**
   The application of two or more tests at one time to detect *more than one disease*.
   * *Example:* Military recruits undergoing physical, ocular, audiometric, and laboratory tests all at once.

5. **<u>O</u>pportunistic (Case-Finding) Screening:**
   Screening a patient who reports to the health system for some other unrelated purpose.
   * *Example:* Checking random blood sugar for Diabetes Mellitus in a 40-year-old male who comes to the clinic for a sprained ankle.

6. **<u>P</u>rescriptive vs. <u>P</u>rospective Screening:**
   * **Prescriptive (Case Detection):** People are screened primarily for their *own benefit* (e.g., Pap smear, Neonatal screening).
   * **Prospective (Disease Control):** People are examined for the *benefit of others* to protect the home population (e.g., screening immigrants for Tuberculosis or Syphilis).

---

### EVALUATION OF A SCREENING TEST

To properly evaluate a screening test, it must be compared against a "Gold Standard" diagnostic test. The evaluation is done using a **2 × 2 Contingency Table**.

#### The 2 × 2 Contingency Table

| Screening Test Result | Disease Present (Cases) | Disease Absent (Healthy) | Total |
| :--- | :--- | :--- | :--- |
| **Positive** | **a** *(True Positive)* | **b** *(False Positive)* | **a + b** |
| **Negative** | **c** *(False Negative)* | **d** *(True Negative)* | **c + d** |
| **Total** | **a + c** | **b + d** | **a + b + c + d** |

*   **True Positives (a):** Individuals who have the disease and test positive.
*   **False Positives (b):** Individuals who do *not* have the disease but erroneously test positive.
*   **False Negatives (c):** Individuals who have the disease but erroneously test negative.
*   **True Negatives (d):** Individuals who do *not* have the disease and test negative.

#### Key Evaluation Metrics

**1. Sensitivity (True Positive Rate)**
The ability of a test to identify correctly *all those who have the disease*. 
*   **Formula:** $\frac{a}{a+c} \times 100$
*   *Mnemonic Note:* **S**e**N**sitivity has an '**N**' — therefore, a highly sensitive test with a **N**egative result rules OUT the disease (**SNOUT**).

**2. Specificity (True Negative Rate)**
The ability of a test to identify correctly *all those who do not have the disease*.
*   **Formula:** $\frac{d}{b+d} \times 100$
*   *Mnemonic Note:* **S**p**IN** — a highly **S**pecific test with a **P**ositive result rules **IN** the disease.

**3. Positive Predictive Value (PPV)**
The probability that a patient with a positive test result *actually has the disease*.
*   **Formula:** $\frac{a}{a+b} \times 100$
*   *Crucial Rule:* PPV is directly proportional to the **prevalence** of the disease. As disease prevalence increases, the PPV of the screening test increases.

**4. Negative Predictive Value (NPV)**
The probability that a patient with a negative test result is *truly free of the disease*.
*   **Formula:** $\frac{d}{c+d} \times 100$

**5. Yield**
The amount of previously unrecognized disease that is newly diagnosed as a result of the screening effort. Yield depends heavily on the sensitivity, specificity, and disease prevalence.

---

### CLINICAL RELEVANCE 🩺
Understanding screening evaluation is essential for deciding public health policies. For highly lethal diseases where early treatment drastically improves prognosis (e.g., Cervical Cancer), we demand a screening test with **high sensitivity** so no cases are missed, even if we get some false positives. Conversely, for diseases where treatment has a high side-effect profile or cost, we demand **high specificity** so we do not overburden the health system with false positives. This gives the patient the **Lead Time** advantage—the time gained between early screening detection and the usual time of clinical diagnosis.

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
