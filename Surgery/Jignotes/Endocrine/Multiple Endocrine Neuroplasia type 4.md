---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 178
---
# Multiple Endocrine Neuroplasia type 4

# Multiple Endocrine Neoplasia Type 4 (MEN 4)

### Overview
Multiple Endocrine Neoplasia type 4 (MEN 4) is an exceptionally rare, autosomal dominant inherited disorder described relatively recently (in 2006). It shares a significant phenotypic overlap with MEN 1 but possesses a distinct genetic etiology. It is characterized by the occurrence of tumors in endocrine glands, particularly the parathyroid and pituitary glands, often in association with tumors of the reproductive organs.

### Genetics and Pathogenesis
*   **Inheritance:** Autosomal Dominant.
*   **Gene Mutation:** Inactivating pathogenic variant in the **CDKN1B gene** (Cyclin-dependent kinase inhibitor 1B).
*   **Chromosomal Location:** **Chromosome 12**.
*   **Mechanism:** The CDKN1B gene encodes a protein called **p27Kip1**, which regulates the cell cycle (cell division and proliferation). Loss of this regulation leads to tumor formation.

### Clinical Manifestations
The clinical presentation of MEN 4 often mimics MEN 1, primarily featuring parathyroid and pituitary tumors, but it is distinguished by a higher propensity for organ tumors outside the classical MEN 1 triad.

#### 1. Endocrine Tumors (MEN 1-associated)
*   **[[Hyperparathyroidism#Primary Hyperparathyroidism|Primary Hyperparathyroidism]] (PHPT):** This is a central facet of the syndrome. It is caused by parathyroid adenomas or hyperplasia.
*   **[[Pituitary Gland#Pituitary Adenomas|Pituitary Adenomas]]:** Tumors of the anterior pituitary gland.
*   **Pancreatic Neuroendocrine Tumors (P-NETs):** These have been described in MEN 4 but are less defining than in MEN 1.

#### 2. Associated Non-Endocrine/Other Tumors
A key feature distinguishing MEN 4 from MEN 1 is the association with tumors in the following systems:
*   **Renal Tumors:** Tumors of the kidney.
*   **Adrenocortical Tumors:** Tumors affecting the adrenal cortex.
*   **Reproductive Organ Tumors:** Includes testicular, cervical, and ovarian tumors.

### Comparison: MEN 1 vs. MEN 4

| Feature | MEN 1 (Wermer's Syndrome) | MEN 4 |
| :--- | :--- | :--- |
| **Gene Mutated** | MEN1 gene (encodes Menin) | CDKN1B gene (encodes p27) |
| **Chromosome** | Chromosome 11 | Chromosome 12 |
| **Parathyroid** | Very Common (>90%) | Common |
| **Pituitary** | Common | Common |
| **Pancreas** | Very Common | Reported |
| **Unique Associations** | Facial angiofibromas, Collagenomas | Reproductive organ tumors, Renal tumors |

### Diagnosis
*   **Biochemical Screening:** Assessment of serum [[calcium]] and [[parathyroid hormone]] (PTH) for hyperparathyroidism, and pituitary hormones.
*   **Genetic Testing:** Targeted sequencing of the CDKN1B gene is required for confirmation, especially in patients with an "MEN 1-like" phenotype who test negative for *MEN1* gene mutations.

> [!warning] Diagram Alert
> Flowchart showing the diagnostic pathway for a patient with Primary Hyperparathyroidism and Pituitary Adenoma -> Test MEN1 Gene -> If Negative -> Test CDKN1B Gene -> Diagnosis MEN 4

### Management
The treatment and management protocols for MEN 4 are generally the same as those for MEN 1.

*   **Surveillance:** Regular screening for calcium levels, pituitary function, and imaging for associated tumors (kidney, adrenals, reproductive organs).
*   **Primary Hyperparathyroidism:** Managed surgically, often requiring bilateral neck exploration due to the risk of multiglandular disease.
*   **Tumor Resection:** Surgical removal of pituitary, adrenal, or reproductive tract tumors as indicated by their size, function, or malignant potential.

---
### Mnemonic
**MEN 4** is a **"Wanna-B" (1B)** MEN 1:
*   **Wanna-B:** It looks like MEN 1 but isn't.
*   **1B:** The mutation is in **CDKN1B**.
*   **4:** It affects **4** main areas: Parathyroid, Pituitary, Repro, Renal.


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
