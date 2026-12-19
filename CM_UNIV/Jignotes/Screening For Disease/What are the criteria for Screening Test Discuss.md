---
status: pending
tags: []
subject: Community medicine
topic: Screening For Disease
up: 99
---

# What are the criteria for Screening Test Discuss

### Criteria for an Ideal Screening Test

For a screening test to be effectively utilized in a community, it must satisfy several fundamental criteria. Tests most likely to fulfill one condition may be least likely to fulfill another, making the choice of a test a matter of compromise. 

An ideal screening test should possess the following characteristics:
1. **Acceptability:** The test should be acceptable to the target population. Painful, discomforting, or embarrassing tests (e.g., routine vaginal/rectal exams in mass campaigns) face high refusal rates.
2. **Repeatability (Reliability/Precision):** The test must give consistent results when repeated more than once on the same individual under identical conditions. Repeatability is affected by *intra-observer variation*, *inter-observer variation*, *biological variation*, and *technical errors*.
3. **Validity (Accuracy):** The test must truly measure what it purports to measure, strictly distinguishing the diseased from the non-diseased.
4. **Simplicity:** It should be easy to administer and perform.
5. **Safety:** The procedure must not harm the individual being tested.
6. **Rapidity:** The results should be available quickly.
7. **Cost-effectiveness:** It must be relatively inexpensive, making it viable for mass application.
8. **Yield:** It should efficiently detect previously unrecognized disease.

> **Mnemonic to remember the Criteria for a Screening Test:**
> *<ins>C</ins>ats <ins>A</ins>lways <ins>R</ins>uin <ins>S</ins>ofas <ins>V</ins>ery <ins>R</ins>elentlessly*
> * **C**heap (Cost-effective)
> * **A**cceptable
> * **R**apid
> * **S**afe (and Simple)
> * **V**alid 
> * **R**eliable (Repeatable)

---

### Parameters of Validity of a Screening Test

**Validity** is the ability of a test to accurately separate those who have the disease from those who do not. It is evaluated using several mathematical parameters based on comparing the screening test against a confirmed "Gold Standard" diagnosis. 

> [!warning] Diagram Alert
> A 2x2 contingency table for screening test evaluation showing True Positives, False Positives, False Negatives, and True Negatives mapped against the actual disease status

The core parameters of validity are:

*   **Sensitivity (True Positive Rate):** The ability of a test to correctly identify all those who *have* the disease. A 90% sensitivity means 90% of diseased people give a "true-positive" result, and 10% are missed (false-negatives).
    *   *Formula:* `[ True Positives (a) / Total Diseased (a + c) ] × 100`
*   **Specificity (True Negative Rate):** The ability of a test to correctly identify those who *do not have* the disease. A 90% specificity means 90% of healthy individuals are correctly identified as negative, while 10% are wrongly classified as diseased (false-positives).
    *   *Formula:* `[ True Negatives (d) / Total Not Diseased (b + d) ] × 100`
*   **Positive Predictive Value (PPV):** The probability that a patient with a positive test result actually has the disease in question. It is highly dependent on the disease prevalence.
    *   *Formula:* `[ True Positives (a) / Total Test Positives (a + b) ] × 100`
*   **Negative Predictive Value (NPV):** The probability that a patient with a negative test result is truly free of the disease.
    *   *Formula:* `[ True Negatives (d) / Total Test Negatives (c + d) ] × 100`
*   **False-Negative Rate:** Diseased individuals who are incorrectly assured they are healthy (dangerous as it delays treatment).
    *   *Formula:* `[ False Negatives (c) / Total Diseased (a + c) ] × 100`
*   **False-Positive Rate:** Healthy individuals who are incorrectly diagnosed as diseased (burdens diagnostic facilities and causes immense anxiety).
    *   *Formula:* `[ False Positives (b) / Total Not Diseased (b + d) ] × 100`

---

### Example of a Screening Test and Validity Calculation

**Clinical Example:** The **Pap smear** is a widely used cytological screening test for Cervical Cancer. It aims to detect the prolonged early phase of carcinoma-in-situ.

Let us evaluate a hypothetical screening test on a population of 10,000 individuals,:

| Screening Test Results | Diseased (Gold Standard Positive) | Not Diseased (Gold Standard Negative) | Total |
| :--- | :--- | :--- | :--- |
| **Positive** | 40 *(True Positives, a)* | 20 *(False Positives, b)* | **60 (a+b)** |
| **Negative** | 100 *(False Negatives, c)* | 9,840 *(True Negatives, d)* | **9,940 (c+d)** |
| **Total** | **140 (a+c)** | **9,860 (b+d)** | **10,000** |

**Calculations based on the data:**
1.  **Sensitivity** = `(40 / 140) × 100` = **28.57%**
2.  **Specificity** = `(9840 / 9860) × 100` = **99.79%**,
3.  **Positive Predictive Value (PPV)** = `(40 / 60) × 100` = **66.66%**,
4.  **Negative Predictive Value (NPV)** = `(9840 / 9940) × 100` = **98.9%**,

---

### Difference Between Screening Test and Diagnostic (Gold Standard) Test

Screening and diagnosis are not competing actions; rather, they are complementary sequential steps in preventive medicine. 

| Feature | Screening Test | Diagnostic (Gold Standard) Test |
| :--- | :--- | :--- |
| **Target Population** | Applied to groups/populations, | Applied to single individuals, |
| **Clinical Status** | Done on apparently healthy, asymptomatic people, | Done on those with indications, signs, or symptoms, |
| **Accuracy & Cost** | Relatively inaccurate and cheap, | Highly accurate and expensive, |
| **Basis of Decision** | Based on a single arbitrary cut-off criterion, | Based on a sum of all clinical and laboratory evidence,, |
| **Test Result** | Arbitrary and final,, | Not final; modified in light of new evidence,, |
| **Treatment Initiation** | Cannot be used directly as a basis for treatment,, | Used as a definitive basis for treatment,, |
| **Initiative** | Comes from the investigator or healthcare agency, | Comes from a patient presenting with a complaint, |

---

### Clinical Relevance 

Screening represents the cornerstone of **Secondary Prevention**, which halts the progress of a disease at its incipient (pre-symptomatic) stage to prevent fatal complications. By detecting conditions like breast cancer (via mammography) or cervical cancer (via Pap smear) during their latent phase, we exploit the "lead time" (the advantage gained by early detection). Treating a pre-malignant lesion is highly curative, significantly reducing healthcare costs, patient morbidity, and mortality compared to treating advanced, symptomatic disease.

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
