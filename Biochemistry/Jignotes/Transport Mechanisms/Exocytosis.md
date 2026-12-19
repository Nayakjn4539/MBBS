---
status: pending
tags: []
subject: Biochemistry
topic: Transport Mechanisms
up: 52
---

# Exocytosis

### Overview of Exocytosis

Exocytosis is a fundamental bulk transport mechanism by which cells release large molecules, such as macromolecules and undigestible substances, into the extracellular environment. It serves as the primary method for cellular secretion and excretion, functioning as the direct opposite of [[endocytosis]].

> [!warning] Diagram Alert
> mechanism of exocytosis showing the fusion of an exocytic vesicle with the inner monolayer of the plasma membrane and the subsequent release of its contents into the extracellular space

### Mechanism of Exocytosis

The process of exocytosis is highly regulated and follows a specific sequence of intracellular events:

1. **Packaging:** Cellular products or waste materials are enclosed within membrane-bound structures known as [[Microtubules|exocytic vesicles]] or secretory granules.
2. **Translocation:** These vesicles travel through the [[cytoplasm]] toward the cell boundary.
3. **Fusion:** The membrane of the exocytic vesicle makes contact and fuses with the internal surface (cytoplasmic side monolayer) of the [[plasma membrane]]. 
4. **Release:** The fusion opens the vesicle to the exterior, spilling the contents into the extracellular space. This event is highly controlled and often requires specific receptor binding and cellular energy.

### Fates of Exocytosed Macromolecules

The materials released via exocytosis generally fall into distinct categories based on their ultimate physiological destination and function:

* **Attachment to the Cell Surface:** Some exocytosed molecules do not drift away but instead attach to the outer cell surface to become peripheral proteins, such as cell surface antigens.
* **Integration into the Extracellular Matrix (ECM):** The cell secretes structural components that build and maintain the [[Pathogenesis of Atherosclerosis\|extracellular matrix]]. Key examples include [[Alveolar-Capillary Membrane|collagen]] fibers and [[glycosaminoglycans]].
* **Hormonal Secretion:** Endocrine cells package Functional Organization Of The Human Body And Control Of Internal Environment into secretory granules. Upon receiving an appropriate stimulus, these granules exocytose their contents into the circulation. Classic examples include the release of [[insulin]], parathormone, and [[catecholamines]].
* **Excretion of Waste:** Materials that cannot be broken down by [[lysosomes]] accumulate as a residual body. These undigestible substances are enclosed in membranes and expelled from the cell to prevent toxic buildup.
* **Cell-Cell Communication:** Cells utilize exocytosis to release extracellular vesicles called exosomes. A multivesicular body inside the cell fuses with the plasma membrane, releasing these exosomes to deliver payloads of RNA, [[DNA]], and signaling proteins to target cells.

### Summary of Exocytosed Materials

| Category | Physiological Example | Primary Function |
| :--- | :--- | :--- |
| **Cell Surface Proteins** | Antigens | Cellular recognition and immune response. |
| **Extracellular Matrix** | Collagen, Glycosaminoglycans | Structural support and tissue scaffolding. |
| **Endocrine Secretions** | Insulin, Parathormone | Systemic regulation and metabolic control. |
| **Cellular Waste** | Residual body | Removal of indigestible intracellular debris. |
| **Signaling Vesicles** | Exosomes | Cell-cell communication and genetic payload delivery. |

> **Mnemonic for Exocytosis Fates:** 
> Cells **SWEAT** out their contents via exocytosis!
> **S**ecretions (Hormones like insulin)
> **W**aste (Residual body)
> **E**xtracellular Matrix (Collagen)
> **A**ttached proteins (Peripheral proteins)
> **T**ransmission vesicles (Exosomes)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
