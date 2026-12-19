---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 722
---

# Autosomal Dominant Polycystic Kidney Disease

### Autosomal Dominant Polycystic Kidney Disease (ADPKD)

*(Note: To provide a complete, exam-ready review, certain molecular, morphological, and clinical details below have been supplemented from general medical knowledge to enhance understanding, and may require independent verification.)*

**Genetics & Inheritance**
*   **Inheritance Pattern:** Follows an autosomal dominant inheritance pattern.
*   **Classification:** It is classically known as the "adult type" of [[polycystic kidney disease]].
*   **Genetic Testing:** Familial linkage can be tracked using DNA polymorphisms (such as variable numbers of CA repeats). Diagnostic techniques utilize [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) to amplify these distinct alleles and identify the disease-related gene in affected progeny.
*   *Supplemental Genetics:* Primarily caused by mutations in the PKD1 gene (located on chromosome 16) or the PKD2 gene (located on chromosome 4).

**Pathogenesis**
*   *Supplemental Pathogenesis:* The mutated genes encode for polycystin-1 and polycystin-2, proteins that normally localize to the primary cilium of tubular epithelial cells. 
*   Defects in these proteins lead to abnormal intracellular calcium signaling, causing unregulated cellular proliferation and continuous fluid secretion. This ultimately leads to the formation of multiple expanding [[renal cysts]].

> [!warning] Diagram Alert
> flowchart illustrating the genetic mutation of polycystin proteins leading to abnormal calcium signaling, cyst expansion, and eventual destruction of renal parenchyma

**Morphology**
*   **Gross Appearance:** *Supplemental Data:* The kidneys become bilaterally and massively enlarged. The external surface appears entirely replaced by a mass of renal cysts ranging from a few millimeters to several centimeters in diameter. The cysts may be filled with clear, turbid, or hemorrhagic fluid.
*   **Microscopic Appearance:** *Supplemental Data:* Cysts can arise from any part of the [[nephron]]. Functional renal parenchyma is interspersed between the cysts but is progressively compressed and destroyed as the cysts expand, eventually leading to fibrosis and tubular atrophy.

**Clinical Features & Complications**
*   **Paraneoplastic/Endocrine Effect:** The kidneys can exhibit an increased production of [[erythropoietin]] (or an erythropoietin-like substance), which stimulates the bone marrow and leads to secondary [[polycythemia]] (an abnormally elevated red blood cell count).
*   *Supplemental Clinical Features:*
    *   Typically asymptomatic until the 3rd to 5th decade of life.
    *   Patients often present with flank pain, a palpable abdominal mass, hematuria, and [[systemic hypertension]].
    *   Progressive expansion of cysts destroys normal kidney tissue, eventually resulting in [[chronic renal failure]].
*   *Supplemental Extra-renal Manifestations:*
    *   Berry aneurysms in the Circle of Willis (a major cause of mortality due to fatal subarachnoid hemorrhage).
    *   Hepatic cysts (liver function usually remains intact despite cyst presence).
    *   [[Mitral valve prolapse]].

**Mnemonics**
To easily recall the affected chromosomes and associated genes:
*   **16** letters in "Polycystic Kidney" ➔ PKD1 gene mutation on Chromosome **16**.
*   **4** letters in "Cyst" ➔ PKD2 gene mutation on Chromosome **4**.

**Table: Summary of Key ADPKD Features**

| Feature | Description |
| :--- | :--- |
| **Inheritance** | Autosomal dominant inheritance |
| **Target Demographic** | Adults ("adult type" polycystic kidney disease) |
| **Genetic Diagnostics** | Amplification of DNA polymorphisms via polymerase chain reaction |
| **Key Hormone Alteration** | Increased erythropoietin production |
| **Hematologic Complication** | Secondary polycythemia |
| **Major Risk (External)** | Rupture of berry aneurysms leading to subarachnoid hemorrhage |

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
