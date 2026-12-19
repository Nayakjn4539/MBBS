---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 721
---

# Horseshoe Kidneys

### Horseshoe Kidney

*Please note: The provided sources only briefly list the horseshoe kidney as a congenital anomaly of the urinary tract. Therefore, the detailed clinical, embryological, and pathological information included in this response is not from my sources and you may want to independently verify that information.*

#### Definition and Epidemiology
*   A **Horseshoe Kidney** is the most common congenital renal anomaly, occurring in approximately 1 in 400 to 1 in 600 live births. 
*   It is characterized by the physical fusion of the two kidneys across the midline.
*   In over 90% of cases, the fusion occurs at the **lower poles** of the kidneys, forming a midline fibrous isthmus or parenchymal isthmus.

#### Embryology and Pathogenesis
*   During normal embryological development, the fetal kidneys ascend from the pelvis into their final position in the upper abdomen.
*   In a Horseshoe Kidney, the metanephric blastemas fuse during the pelvic phase of development.
*   As the fused kidneys attempt to ascend normally, their upward migration is mechanically halted by the **inferior mesenteric artery** (IMA).
*   Consequently, the Horseshoe Kidney remains trapped in an abnormally low position in the abdomen, typically seated just below the origin of the IMA.

> [!warning] Diagram Alert
> flowchart showing the embryological ascent of the kidneys and their entrapment by the inferior mesenteric artery

#### Clinical Features
1.  **Presentation:** The condition is most frequently **asymptomatic** and is often discovered incidentally during abdominal imaging for unrelated issues or at autopsy.
2.  **Renal Function:** The underlying kidney parenchyma is generally functional, and the baseline glomerular filtration rate remains unaffected.

#### Complications and Risks
Although generally asymptomatic, the altered anatomy and abnormal position predispose the patient to several urinary tract complications:

| Complication | Mechanism / Pathophysiology |
| :--- | :--- |
| **Hydronephrosis** | The ureters must pass anteriorly over the fused isthmus, creating an abnormal insertion angle that frequently leads to ureteropelvic junction obstruction (UPJ obstruction). |
| **Nephrolithiasis** | Anatomical distortion causes urinary stasis and impaired drainage, creating an ideal environment for mineral precipitation and stone formation. |
| **Urinary Tract Infection (UTIs)** | Secondary to urinary stasis and poor drainage, rendering the host highly susceptible to ascending bacterial infections. |
| **Renal Malignancies** | There is a slightly increased relative risk of developing specific cancers, most notably [[Renal Cell Carcinoma]], Transitional Cell Carcinoma of the renal pelvis, and [[Wilm's tumours\|Wilms tumor]] (in paediatric patients). |

#### Associated Syndromes
A Horseshoe Kidney can occur as an isolated structural defect, but it is highly associated with certain genetic syndromes and chromosomal aneuploidies. Recognizing these associations is highly testable in pathology and board exams:
*   **[[Turner Syndrome]]** (45,X): This is the most classically tested association.
*   **[[Down Syndrome]]** (Trisomy 21)
*   **Edwards Syndrome** (Trisomy 18)
*   **Patau Syndrome** (Trisomy 13)

#### Mnemonic for Horseshoe Kidney Features
To easily recall the critical pathology board facts regarding this condition, use the mnemonic **HORSESHOE**:

*   **H** - **Hydronephrosis** risk is elevated
*   **O** - **Obstruction** at the ureteropelvic junction
*   **R** - **Renal Cell Carcinoma** risk (slightly increased)
*   **S** - **Stones** (Nephrolithiasis)
*   **E** - **Edwards Syndrome** association
*   **S** - **Stasis** of urine
*   **H** - High incidence of **Urinary Tract Infection**
*   **O** - Only stops ascending at the **inferior mesenteric artery**
*   **E** - **Eighty percent** are completely asymptomatic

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
