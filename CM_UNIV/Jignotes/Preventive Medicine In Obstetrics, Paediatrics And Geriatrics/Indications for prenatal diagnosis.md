---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 355
---

### Indications for Prenatal Diagnosis

Prenatal diagnosis involves screening and diagnostic tools utilized during pregnancy to detect congenital anomalies, chromosomal abnormalities, and metabolic defects in the developing fetus. Since universal genetic screening is generally not recommended, these procedures are selectively offered to "high-risk" mothers.

#### Major Indications for Prenatal Diagnosis
Amniocentesis (typically performed around the 14th to 16th week of pregnancy) and other prenatal diagnostic techniques are specifically called for in the following circumstances, particularly if the parents are prepared to consider a therapeutic abortion:

1. **Advanced Maternal Age (> 35 years):** Women aged 35 years and above have a significantly higher risk of giving birth to a child with chromosomal abnormalities, particularly Down's syndrome.
2. **Previous Affected Child:** Parents who already have a child affected by Down's syndrome, other chromosomal anomalies, or a metabolic defect.
3. **Known Parental Chromosomal Translocation:** When one or both parents are known carriers of a chromosomal translocation.
4. **Metabolic or Structural Defects:** When there is a history of a child with a metabolic defect detectable in utero, such as neural tube defects (e.g., anencephaly and spina bifida). These can be detected by elevated levels of alpha-fetoprotein (AFP) in the amniotic fluid.
5. **Family History of Sex-Linked Diseases:** Determining the sex of the fetus is strictly warranted *only* when there is a strong family history of a severe sex-linked genetic disease (e.g., certain muscular dystrophies, Hemophilia).

---

#### 🧠 Mnemonic to Remember the Indications
To easily remember the indications for amniocentesis and prenatal diagnosis, just look for the perfect **M.A.T.C.H.**!

*   **<u>M</u>**aternal age over 35 years
*   **<u>A</u>**bnormal child previously (e.g., Down's syndrome)
*   **<u>T</u>**ranslocation of chromosomes known in parents
*   **<u>C</u>**ongenital/Metabolic defect in a previous child (e.g., neural tube defects)
*   **<u>H</u>**ereditary sex-linked diseases in the family

---

#### Modalities of Prenatal Diagnosis and Their Specific Indications

| **Indications** | **Diagnostic Methods** |
| :--- | :--- |
| Advanced maternal age, previous child with chromosome aberration, intrauterine growth delay | Cytogenetics (Amniocentesis, Chorionic Villus Sampling) |
| Biochemical disorders | Protein assay, DNA diagnosis |
| Congenital anomalies | Sonography, Fetoscopy |
| Screening for neural tube defects and trisomy | Maternal serum alpha-fetoprotein (AFP) and chorionic gonadotropin (hCG) |

---

#### 💡 Clinical Relevance
*   **Therapeutic Abortion:** The primary goal of identifying severe birth defects (like neural tube defects, severe Thalassaemias, or Down's syndrome) is to offer parents the option of therapeutic abortion under the Medical Termination of Pregnancy (MTP) Act.
*   **Genetic Counseling:** DNA from fetal cells obtained via these methods allows clinicians to diagnose point mutations causing diseases like Sickle Cell Anemia and Thalassaemia. Identifying these provides parents with early genetic counseling and an opportunity to make informed reproductive choices. 
*   **Preparedness:** Early detection of structural anomalies allows the obstetrician and pediatrician to plan for specialized perinatal care, pediatric surgery, or immediate resuscitation right at the time of delivery. 

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step approach starting from the identification of a high-risk pregnant mother during an ANC visit -> genetic counseling -> selection of the appropriate prenatal diagnostic tool (Amniocentesis/CVS/USG) -> decision-making based on the outcome (continuation of pregnancy vs. therapeutic abortion).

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
