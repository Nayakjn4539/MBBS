---
status: Exam2
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 319
---

### Neonatal Screening

**Neonatal screening** is primarily a **Secondary Level of Prevention** aimed at the active search for unrecognized diseases or defects in apparently healthy newborns. 

The primary objective is to detect infants with treatable genetic, developmental, and metabolic abnormalities before irreversible damage occurs, and secondarily to provide parents with proper genetic counselling.

> [!warning] Diagram Alert
> Flowchart illustrating the timeline of neonatal screening, from basic Apgar scoring at birth to umbilical cord blood collection for NNH, followed by the heel-prick Guthrie test at 7-10 days.

---

### **1. Routine Basic Screening**
These are the universally applied screening steps for all newborns immediately upon birth:
*   **Apgar Score & Clinical Examination:** Simple, immediate screening tests to estimate the physical condition of the baby.
*   **Cord Blood Collection:** 10 to 15 ml of cord blood is collected at birth and saved in the refrigerator for 7 days for typing, Coombs' testing, and baseline endocrine evaluations.

---

### **2. Major Disorders Screened in Neonates**

| **Disease / Condition** | **Screening Test Used** | **Sample Source** | **Timing** |
| :--- | :--- | :--- | :--- |
| **Neonatal Hypothyroidism** | T4 or TSH radioimmunoassay | Umbilical cord blood | At birth |
| **Phenylketonuria (PKU)** | Guthrie Test (or Tandem Mass Spectrometry) | Heel-prick blood spot | 7–10 days after birth |
| **Sickle Cell / Thalassaemia** | Agar-gel / Hb electrophoresis | Guthrie blood spots / Cord blood | Early neonatal period |
| **Rh-Incompatibility** | Coombs' Test | Cord blood | At birth |
| **Congenital Dislocation of Hip** | Ortolani/Barlow manoeuvres (Hip manipulation) | Physical Examination | 6–14 days, then monthly till 4 months |
| **Cystic Fibrosis** | Immunoreactive trypsin | Guthrie blood spots | 5-10 days after birth |

---

### **3. In-Depth Look at Key Screening Tests**

#### **A. Neonatal Hypothyroidism (NNH)**
*   **Status:** This is the **_most common_** neonatal disorder to be screened, with an incidence of 1 in 4,000 births.
*   **Cause:** The most common cause of congenital hypothyroidism globally is iodine deficiency.
*   **Test:** Measuring T4 or TSH levels from umbilical cord blood. As a single method, **T4 is more useful** because of its greater precision and reproducibility.
*   **Management:** A daily dose of oral thyroid hormone (thyroxine).
*   **Clinical Relevance:** If medical treatment is not given within the first 1-2 months of life, the child will develop severe, irreversible mental retardation (cretinism).

#### **B. Phenylketonuria (PKU) & The Guthrie Test**
*   **Condition:** PKU is an autosomal recessive trait (frequency 1 in 10,000–20,000) leading to a deficiency in the enzyme **_Phenylalanine hydroxylase_**.
*   **The Guthrie Test:** It was the *first* screening test used in neonates. 
*   **Sample Collection:** Blood is collected by a heel prick and placed on thick absorbent filter paper (the Guthrie card).
*   **Timing is Crucial:** The test MUST be done **7 to 10 days after birth**. *Why?* The test is inherently negative in the first 2-3 days of life because breast milk has very little protein content before the 5th day, so phenylalanine levels haven't built up yet.
*   **Chemicals Detected:** Phenylalanine, Phenylpyruvate, and Phenyllactate.
*   **Treatment:** Eliminating or strictly restricting foods high in phenylalanine (e.g., breast milk, meat, cheese, nuts). Careful dietary management results in normal physical and mental development.
*   **Recent Update:** The semi-quantitative Guthrie test is currently being replaced by highly advanced **Tandem Mass Spectrometry (TMS)**.

> **💡 Mnemonic to remember the 3 Metabolic Errors detected by the Guthrie Test:**
> **"P-G-M"** (Post-Graduate Medicine)
> *   **P** = **P**henylketonuria
> *   **G** = **G**alactosaemia
> *   **M** = **M**aple syrup urine disease

#### **C. Congenital Dislocation of Hip (CDH)**
*   **Screening Method:** The clinician manipulates the hip of the infant from the adducted to the abducted position while the thigh is flexed. 
*   **Positive Sign:** A distinct click or snap is felt/heard during the test.
*   **Timing:** Should be carried out 6 to 14 days after birth, and repeated at monthly intervals until the child is 4 months old.
*   **Clinical Relevance:** Diagnosis within a week or two of birth means treatment can be completed before the infant reaches the standing stage. Failure to diagnose early condemns the child to a series of difficult orthopaedic operations later in life.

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
