---
status: pending
tags: []
subject: Community medicine - kpark
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 109.1
---

# Prenatal screening

### **Prenatal Screening and Diagnosis**

**Prenatal screening** involves evaluating a pregnant woman and her fetus to detect genetic, chromosomal, or structural abnormalities early in pregnancy. This allows parents to make informed decisions, including the option of therapeutic abortion under the MTP Act, or to plan for specialized medical care upon delivery. 

Universal genetic screening is generally *not* recommended; instead, screening is selectively offered to women who are at a higher risk.

#### **Indications for Prenatal Diagnosis**
Couples are considered "high risk" and should be offered prenatal screening/diagnosis under the following circumstances:
*   **Advanced maternal age:** Mothers aged 35 years or older (due to a sharply increased risk of Down's syndrome).
*   **Previous afflicted child:** History of a previous child born with Down's syndrome, neural tube defects (NTDs), or other chromosomal anomalies.
*   **Parental genetic factors:** Parents who are known carriers of a balanced chromosomal translocation.
*   **Metabolic defects:** Parents who have had a child with an inborn error of metabolism (e.g., Tay-Sachs disease, galactosemia).
*   **Sex-linked genetic diseases:** When determination of fetal sex is warranted due to a family history of sex-linked disorders (e.g., severe muscular dystrophies or hemophilia).

> **Mnemonic for Indications of Prenatal Diagnosis:** 
> **"A B C D E"** — *A Bad Chromosome Demands Examination!*
> *   **A**dvanced maternal age (> 35 years)
> *   **B**iochemical/Metabolic defect in a previous child 
> *   **C**hromosomal anomaly in a previous child (e.g., Down's syndrome)
> *   **D**efective genes/Translocations in parents
> *   **E**xploring sex (for severe sex-linked genetic diseases)

---

#### **Methods of Prenatal Diagnosis**

**1. Non-Invasive Methods (Screening)**
*   **Maternal Serum Screening:** Measurement of specific markers like **Maternal Serum Alpha-Fetoprotein (MSAFP)** and **Chorionic Gonadotropin (hCG)** in the mother's blood. 
    *   *Significance:* Elevated AFP is highly indicative of Neural Tube Defects (NTDs) like anencephaly and spina bifida. If this screening test is positive, it must be confirmed by amniocentesis.
*   **Ultrasonography (USG):** Used safely throughout pregnancy to visualize the fetus, assess gestational age, and detect major structural/anatomical congenital anomalies.

**2. Invasive Methods (Confirmatory)**
*   **Amniocentesis:** 
    *   *Timing:* Performed early in the second trimester, typically around **14 to 16 weeks** of pregnancy.
    *   *Procedure:* A sample of amniotic fluid (which contains shed fetal cells) is extracted. 
    *   *Analysis:* The fetal cells are cultured and karyotyped to detect chromosomal anomalies (like Down's syndrome). Biochemical analysis of the fluid detects elevated alpha-fetoprotein for NTDs and enzymes for inborn errors of metabolism.
*   **Chorionic Villus Sampling (CVS):**
    *   *Timing:* Performed earlier than amniocentesis, usually at **9 to 11 weeks** of pregnancy.
    *   *Advantage:* Allows for earlier chromosome status determination and DNA diagnosis, providing parents more time for safe decision-making.
*   **Fetoscopy:** Used for direct visualization of the fetus and obtaining fetal tissue biopsies or blood.

> [!warning] Diagram Alert
> A flowchart demonstrating the step-by-step approach to prenatal screening, starting from Maternal Serum Screening (AFP/hCG) -> Ultrasound -> Invasive confirmatory tests (CVS at 9-11 weeks or Amniocentesis at 14-16 weeks) -> Genetic Counseling.

---

#### **Summary of Indications and Methods**

| **Indications** | **Diagnostic Methods Used** |
| :--- | :--- |
| Advanced maternal age, previous child with chromosome aberration | **Cytogenetics** (Amniocentesis, Chorionic Villus Sampling) |
| Biochemical disorders / Inborn errors of metabolism | **Protein assay, DNA diagnosis** |
| Congenital structural anomalies | **Sonography, Fetoscopy** |
| Screening for Neural Tube Defects (NTDs) and Trisomy | **Maternal serum alpha-fetoprotein (AFP) and hCG** |

---

#### **Clinical Relevance**
*   **Early Intervention & Medical Termination of Pregnancy (MTP):** The primary goal of identifying severe, life-limiting congenital anomalies (like anencephaly or severe chromosomal trisomies) early in the first or second trimester is to offer parents the medical and legal option of therapeutic abortion, safely within the permissible gestational limits.
*   **Targeted Therapies:** For certain conditions diagnosed prenatally, specialized pediatric surgical teams or medical interventions can be prepared in advance for the moment of birth, significantly reducing perinatal mortality.
*   **Genetic Counseling:** Prospective parents can be educated about the recurrence risks in future pregnancies and offered carrier screening for traits like sickle cell anemia and thalassemias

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
