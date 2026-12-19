---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 222
---

# The VHL Gene and Cancer

## Overview and Genetics
The von Hippel-Lindau gene or VHL gene is a critical tumor suppressor gene located on the short arm of chromosome 3p. 
* It functions as an enabler of genomic stability and a potent inhibitor of pro-growth programs related to metabolism and [[angiogenesis]].
* Mutations in the VHL gene follow Knudson's "two-hit" hypothesis:
  * **Germline mutations:** A single inherited mutated allele predisposes the individual to [[von Hippel-Lindau syndrome]], an autosomal dominant condition. The second hit is acquired somatically.
  * **Somatic mutations:** Acquired biallelic loss-of-function mutations are extremely common in sporadic [[renal cell carcinoma]].

*Mnemonic:*
**VHL** has 3 letters → located on **Chromosome 3p**.

## Normal Function of the VHL Protein
The VHL protein is a key component of a protein complex that functions as a ubiquitin ligase. Its primary job is to covalently link ubiquitin chains to specific protein substrates, tagging them for rapid degradation by the [[proteasome]].

* Its most critical substrate is the transcription factor hypoxia-inducible transcription factor 1α (HIF1α).
* **Under normoxic conditions (presence of oxygen):** HIF1α is enzymatically hydroxylated. This hydroxylation acts as a signal that allows the VHL protein to recognize and bind to it, leading to the continuous ubiquitination and degradation of HIF1α.
* **Under hypoxic conditions (low oxygen):** The hydroxylation reaction cannot occur. Unhydroxylated HIF1α escapes recognition by the VHL protein, accumulates in the cell, and translocates to the nucleus to activate target genes that help the cell survive a low-oxygen environment.

## Pathogenesis of VHL Mutation in Cancer
When the VHL gene undergoes a loss-of-function mutation, the cell completely loses its ability to degrade HIF1α, regardless of the oxygen concentration.

1. **Accumulation of HIF1α:** Even in the presence of ample oxygen (normoxia), HIF1α accumulates in the nucleus.
2. **Inappropriate Gene Activation:** HIF1α turns on downstream target genes that aggressively drive tumor growth. Key upregulated factors include:
   * vascular endothelial growth factor (VEGF): A potent angiogenic factor that stimulates the formation of new, leaky blood vessels to feed the growing tumor mass.
   * platelet-derived growth factor (PDGF): A potent mitogen that drives aggressive cell proliferation.
   * [[Glucose Transporters|GLUT1]] (a glucose transporter) and glycolytic enzymes: These proteins reprogram cellular metabolism to favor aerobic glycolysis (the [[Warburg effect]]), providing the necessary energy and biosynthetic building blocks needed for rapid tumor growth.

> [!warning] Diagram Alert
> flowchart showing the role of normal VHL in degrading HIF1-alpha in normoxic conditions versus the accumulation of HIF1-alpha in VHL mutation or hypoxia leading to angiogenesis and tumor growth

## Associated Syndromes and Neoplasms

### Von Hippel-Lindau Syndrome
An inherited autosomal dominant disorder characterized by a high lifetime risk of developing various benign and malignant highly vascular tumors. The syndrome features a combination of the following lesions:
* cerebellar hemangioblastoma and retinal angiomas.
* clear cell renal cell carcinoma (the most common malignant tumor in these patients and a leading cause of mortality).
* [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]] (a catecholamine-secreting tumor of the adrenal medulla).
* cavernous hemangiomas involving the cerebellum, brain stem, retina, pancreas, and liver.

### Sporadic Cancers
* Acquired (somatic) biallelic loss-of-function mutations in the VHL gene are seen in the vast majority of sporadic clear cell renal cell carcinomas.

### Summary of Tumors Associated with VHL Mutations

| Tumor / Lesion | Key Pathological Features |
| :--- | :--- |
| **Clear cell renal cell carcinoma** | Most common cancer associated with VHL loss. Shows tumor cells with clear cytoplasm (due to accumulation of glycogen and lipids) and a rich, delicate branching vascular network. |
| **Hemangioblastoma** | Highly vascular, benign tumors frequently found in the cerebellum and retina. |
| **Pheochromocytoma** | Tumor of the adrenal medulla that secretes catecholamines, leading to surgically correctable hypertension; shows a characteristic Zellballen pattern on histology. |
| **Cavernous hemangiomas** | Benign vascular neoplasms consisting of large, dilated, blood-filled vascular spaces found in deep structures like the brain stem, liver, and pancreas. |

*Mnemonic:*
Major tumors of VHL syndrome: **HRP**
* **H**emangioblastomas (and Hemangiomas)
* **R**enal cell carcinoma (Clear cell type)
* **P**heochromocytoma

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
