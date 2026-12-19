---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 116
---

# Down Syndrome

### Down Syndrome (Trisomy 21)

Down syndrome is the most common cytogenetic disorder and the leading genetic cause of mental retardation. It is characterized by an extra copy of chromosome 21, resulting in a constellation of distinct physical, systemic, and neurological abnormalities. 

**Incidence:** 1 in 700 live births.

### Genetic Abnormalities and Karyotypes
The genetic basis of Down syndrome involves an excess of genetic material from chromosome 21. This occurs via three primary mechanisms:

| Mechanism | Frequency | Karyotype | Key Characteristics |
| :--- | :--- | :--- | :--- |
| **Meiotic nondisjunction** | 95% | 47, XX, +21 or 47, XY, +21 | Failure of chromosomal separation mostly during [[oogenesis]]. Strongly associated with advanced maternal age ($\ge$ 35 years). |
| **Robertsonian translocation** | 4% | 46, XX, der(14;21)(q10;q10), +21 | Translocation of the long arm of chromosome 21 to another acrocentric chromosome (like 14 or 22). **Not** associated with advanced maternal age. |
| **[[Mosaicism]]** | 1% | 46, XX / 47, XX, +21 | Occurs due to mitotic nondisjunction during early embryogenesis. Patients have a mixture of normal and trisomic cells. |

### Pathogenesis
The clinical features result from a **gene dosage imbalance** due to the extra copy of chromosome 21.
* **Amyloid-beta precursor protein (APP) Overexpression:** The *APP* gene is mapped to chromosome 21. Overexpression leads to increased aggregation of amyloid-beta proteins, directly contributing to the development of early-onset [[Alzheimer's Disease|Alzheimer disease]].
* **Mitochondrial dysfunction:** Approximately 10% of overexpressed genes are involved in mitochondrial function, leading to [[oxidative stress]], reactive oxygen species generation, and increased [[apoptosis]].

### Clinical Features (Morphology)

> [!warning] Diagram Alert
> Typical facial features and physical characteristics of a child with Down syndrome

**Craniofacial Features:**
*   Flat facial profile and flat back of head (prominent occiput)
*   Oblique palpebral fissures (slanting eyes) with prominent epicanthal folds
*   [[Micrognathia]] (small jaw) and small, arched palate
*   Big, wrinkled, and protruding tongue
*   Short nose and low-set, abnormal ears

**Extremities and Musculoskeletal:**
*   Short stature and short, broad hands
*   Single palmar crease (also known as Simian crease)
*   Gap between the first and second toe (Sandal gap or Saddle toe)
*   Diminished muscle tone ([[Lower Motor Neurons|hypotonia]]) and limited hip abduction
*   Overlapping of fingers

### Associated Complications and Systemic Defects

Patients with Down syndrome are at a significantly higher risk for specific congenital and acquired conditions:

| System | Specific Associated Conditions |
| :--- | :--- |
| **Cardiovascular** | **Endocardial cushion defect** (Most common congenital heart defect), [[Ventricular septal defect]] (VSD). |
| **Gastrointestinal** | **Duodenal atresia** (intestinal blockage), **[[Hirschsprung disease]]** (aganglionosis leading to enlarged colon), [[Annular pancreas]]. |
| **Neurological** | Severe **mental retardation**, Early-onset **Alzheimer disease**. |
| **Hematological** | Increased risk of acute leukemias. **[[Acute lymphoblastic leukemia]] (ALL)** is the most common overall. Uniquely, **Acute megakaryoblastic leukemia (AML-M7)** is highly associated with Down syndrome in early childhood. |

> **Mnemonic for Down Syndrome Complications: CALL**
> **C**ardiac defects (Endocardial cushion defect, VSD)
> **A**lzheimer's disease (early onset)
> **L**eukemia (Acute lymphoblastic leukemia, Acute megakaryoblastic leukemia)
> **L**uminal GI defects (Duodenal atresia, Hirschsprung disease)

### Prenatal Screening and Diagnosis

Screening is offered to pregnant women to assess the risk of the fetus being affected. If the screening test indicates a high risk, definitive diagnostic testing is pursued.

#### 1. Maternal Serum and Ultrasound Screening

| Trimester | Investigation Modality | Findings in Down Syndrome |
| :--- | :--- | :--- |
| **First Trimester Combined Screen** | Ultrasound | Increased nuchal translucency, hypoplastic nasal bone. |
| | Maternal Serum | **Decreased** pregnancy-associated plasma protein A (PAPP-A), **Increased** free [[human chorionic gonadotropin]] ($\beta$-hCG). |
| **Second Trimester Quadruple Screen** | Maternal Serum | **Decreased** [[Alpha Fetoprotein\|alpha-fetoprotein]] (AFP) and estriol. <br> **Increased** $\beta$-hCG and inhibin A. |

> **Mnemonic for 2nd Trimester Quadruple Screen:**
> In Trisomy 21, **HI**gh markers are **H**CG and **I**nhibin A. (AFP and Estriol are low). 

#### 2. Definitive Diagnosis
*   **Karyotyping:** Gold standard. Requires fetal cells obtained via chorionic villus sampling (first trimester) or amniocentesis (second trimester) to evaluate the chromosomal count and structure.
*   **[[Fluorescence in situ hybridization]] (FISH):** A rapid molecular cytogenetic technique using fluorescent probes. In [[Chromosomal Abnormalities|Trisomy 21]], FISH of an interphase nucleus will reveal three distinct fluorescent signals (red dots) for the chromosome 21 probe.

> [!warning] Diagram Alert
> Karyogram and FISH showing three copies of chromosome 21 indicating Trisomy 21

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
