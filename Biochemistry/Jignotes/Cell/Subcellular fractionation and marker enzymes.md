---
status: pending
tags: []
subject: Biochemistry
topic: Cell
up: 33
---
# Subcellular fractionation and marker enzymes

### Subcellular Fractionation
To obtain purified preparations of specific organelles, tissue is carefully broken up in a homogenizing apparatus. 
*   **Medium used:** This process utilizes an isotonic solution, typically a **0.25 M sucrose solution**.
*   **Reason for using sucrose solution:** 
    1.  It is not metabolized by most tissues.
    2.  It does not readily pass through [[Cell Membrane|cell membranes]].
    3.  It prevents the internal organelles from swelling.
*   **Separation technique:** The homogenized tissue undergoes differential centrifugation at varying speeds to separate the different [[Dermis and Subcutaneous Tissue#Cellular Components|cellular components]] based on their density and size.

> [!warning] Diagram Alert
> flowchart showing the steps of subcellular fractionation by differential centrifugation

### Marker Enzymes
*   **Definition:** Marker enzymes are specific enzymes that are exclusively located within a particular subcellular fraction or organelle, making them characteristic of that specific fraction.
*   **Significance:** 
    *   Assessing the purity of an isolated subcellular fraction.
    *   Confirming the identity of the isolated fraction.
    *   Indicating the degree of contamination by other organelles. For example, if isolated [[mitochondria]] show high levels of [[acid phosphatase]] or [[catalase]], it indicates contamination with [[lysosomes]] or [[peroxisomes]], respectively.

### Table of Marker Enzymes and Subcellular Fractions

| Subcellular Fraction | Marker Enzymes |
| :--- | :--- |
| **[[Plasma membrane]]** | 5'-Nucleotidase, [[Na+-K+ ATPase]], [[Adenylyl Cyclase-cAMP System\|Adenylyl cyclase]] |
| **[[Nucleus]]** | [[DNA polymerase]], [[Inhibitors of RNA Synthesis\|RNA polymerase]] |
| **[[Endoplasmic reticulum]]** | Glucose-6-phosphatase |
| **[[Golgi apparatus]]** | Galactosyl transferase |
| **Mitochondria** | Succinate dehydrogenase, Cytochrome C-oxidase, [[ATP synthase]] |
| **Lysosomes** | Acid phosphatase, β-glucuronidase, Cathepsin |
| **Peroxisomes** | Catalase, Urate oxidase |
| **[[Cytosol]] / [[Cytoplasm]]** | [[Lactate dehydrogenase]], [[Glucose-6-phosphate dehydrogenase]] |

*Mnemonic to remember key Marker Enzymes:*
*   **P**lasma **M**embrane **N**eeds **A**TP: **N**a+-K+ ATPase, **A**denylyl cyclase, 5'-**N**ucleotidase
*   **G**olgi **G**alactosylates: **G**alactosyl transferase
*   **E**R **G**enerates **G**lucose: **G**lucose-6-phosphatase
*   **M**itochondria **S**ynthesize **C**ytochromes & **A**TP: **S**uccinate dehydrogenase, **C**ytochrome oxidase, **A**TP synthase
*   **L**ysosomes are **A**cidic: **A**cid phosphatase
*   **P**eroxisomes **C**lear **U**ric acid: **C**atalase, **U**rate oxidase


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
