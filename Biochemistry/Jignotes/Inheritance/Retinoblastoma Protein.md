---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 769
---

# Retinoblastoma Protein

### Retinoblastoma Protein (pRb) and Its Role in Genetics

The `retinoblastoma protein (often abbreviated as pRb) is a critical product of the `RB tumor suppressor gene. It functions primarily as a nuclear protein that acts to repress [[DNA Replication|DNA synthesis]] and modulate overall `gene expression.

#### Role in Cell Cycle Regulation

pRb serves as a master regulator of the [[cell cycle]].

- **The Roadblock:** In its active, unphosphorylated state, pRb strictly inhibits the `cell cycle` at the G1 checkpoint, suppressing [[Cell life cycle|cell division]].
- **Lifting the Block:** In order for a cell to circumvent this block and proceed with replication, the `retinoblastoma protein` must be deactivated through `phosphorylation.
- **The Enzyme:** This specific `phosphorylation` is normally executed by the `cyclin D-CDK complex.

**Viral and Tumor Antigens**
Certain tumor antigens can attach directly to the `retinoblastoma protein`. This binding artificially strips pRb of its inhibitory function, leading to uncontrolled `cell division`and the subsequent development of[[Molecualr Basis of Cancer|cancer]].

> [!warning] Diagram Alert
> flowchart showing the role of retinoblastoma protein in the cell cycle and its inhibition by phosphorylation via cyclin D-CDK

**_Mnemonic to remember pRb function:_**

> **Rb** is the **R**oad**B**lock of the cell cycle. When it gets **P**hosphorylated, the roadblock is **P**ushed aside, letting the cell cycle speed away!

---

### Inheritance of Retinoblastoma: The Two-Hit Hypothesis

Mutations in the `RB tumor suppressor gene` play a foundational role in the development of [[retinoblastoma]], which is a rare `tumor of the [[retina]]. The pathogenesis of this condition strictly follows a "two-hit" model, meaning that *both* normal alleles of the `Rb locus must be inactivated for the `retinoblastoma` to develop.

#### 1. Familial (Hereditary) Retinoblastoma

- **The First Hit:** Patients with hereditary `retinoblastoma` inherit one mutated (defective) copy of the [[RB gene]] in every single `retinal cell at birth.
- **The Second Hit:** Because they are born already possessing the first "hit", they require only one additional somatic mutation in the remaining normal `RB allele to develop the `tumor`.
- **Clinical Presentation:** Because it is statistically likely for a second mutation to occur somewhere in the `retina`, these children often develop multiple tumors in both eyes.

#### 2. Sporadic (Non-Hereditary) Retinoblastoma

- **The Baseline:** In sporadic cases, a child is born with two functional copies of the `RB gene` in every cell.
- **The Dual Hits:** Both normal RB alleles must be lost via independent `somatic mutations within the exact same `retinal cell`.
- **Clinical Presentation:** Because this dual-mutation event occurring in a single cell is extremely rare, sporadic cases typically present with a single `tumor` in only one eye.

> [!warning] Diagram Alert
> Knudsons two-hit hypothesis illustrating familial versus sporadic retinoblastoma

#### Comparison of Retinoblastoma Inheritance Patterns

| Feature                           | Familial (Hereditary) Form                   | Sporadic Form                      |
| :-------------------------------- | :------------------------------------------- | :--------------------------------- |
| **Genotype at Birth**             | One defective `RB gene`, one normal          | Two normal `RB alleles`            |
| **Mutations required post-birth** | One (`somatic mutation`)                     | Two (`somatic mutations`)          |
| **Clinical Presentation**         | Multiple tumors, often bilateral (both eyes) | Single tumor, unilateral (one eye) |
| **Genetic Transmission**          | Can be passed to offspring                   | Not passed to offspring            |

#### Associated Clinical Risks

Patients who suffer from the familial form of `retinoblastoma` have an inherently unstable genome regarding the `Rb locus` in all of their tissues. As a result, they have a significantly increased risk of developing other [[Xeroderma Pigmentosum#Malignancies|malignancies]] later in life, particularly `osteosarcomas and various `soft tissue tumors.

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
