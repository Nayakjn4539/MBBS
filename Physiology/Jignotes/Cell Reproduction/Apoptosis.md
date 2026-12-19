---
status: pending
tags: []
subject: Physiology
topic: Cell Reproduction
up: 47
---


# Apoptosis (Programmed Cell Death)

Apoptosis is a highly regulated, internally planned form of programmed cell death governed by genetic control. The term originates from a Greek word meaning "falling off" or "dropping off," likening the process to leaves falling from a tree. Unlike [[Tissue Necrosis|necrosis]] (which is considered "cell murder" due to external injury), apoptosis is akin to "cell suicide," allowing the body to safely eliminate unwanted, unneeded, or damaged cells without harming surrounding tissue.

### Mechanisms of Apoptosis

The process of apoptosis is driven by the activation of a specialized family of cysteine proteases called caspases. These [[Enzyme|enzymes]] are normally stored in the cell as inactive procaspases and are activated via specific cascades. 

> [!warning] Diagram Alert
> flowchart showing the intrinsic and extrinsic pathways of apoptosis converging on executioner caspases and leading to cell death

There are two primary pathways that trigger the caspase cascade:

#### 1. The Intrinsic Pathway (Mitochondrial Pathway)
This pathway is triggered by internal stimuli such as DNA damage or withdrawal of growth factors. 
*   [[Mitochondria]] respond by releasing [[cytochrome c]] and the smac protein into the [[cytoplasm]].
*   These factors activate caspase 9, an initiator caspase. 
*   Simultaneously, an apoptosis inducing factor located in the mitochondrial intermembrane space migrates into the [[nucleus]] to directly destroy [[DNA]].

#### 2. The Extrinsic Pathway (Death Receptor Pathway)
This pathway is initiated by external stimuli or specific ligands in the extracellular environment.
*   External ligands bind to specific death receptors on the cell surface.
*   A classic example is the binding of tumor necrosis factor (TNF), which directly activates caspase 8, another initiator caspase.

#### 3. Execution Phase
Both the intrinsic and extrinsic pathways converge to activate **executioner caspases**. 
*   These active caspases trigger DNA fragmentation, chromatin condensation, and the complete disassembly of the [[cytoskeleton]]. 

### Morphological Changes: Apoptosis vs. Necrosis

The structural breakdown in apoptosis is clean and contained, avoiding the inflammatory response seen in necrosis. 

| Feature | Apoptosis (Programmed Cell Death) | Necrosis (Pathological Cell Death) |
| :--- | :--- | :--- |
| **Cell Size** | Cells shrink, become round or oval | Cells swell and burst |
| **Cell Membrane** | Remains intact; packages contents into apoptotic bodies | Loses integrity, spills contents into the interstitial space |
| **Nucleus** | Condensation of nuclear chromatin | Exhibits pyknosis (clumping), karyolysis (disintegration), and karyorrhexis (fragmentation) |
| **Cytoplasm** | Becomes intensely eosinophilic | Homogenously eosinophilic |
| **Clearance** | Swiftly phagocytosed by [[macrophages]] | Cleared slowly by inflammatory cells |
| **Inflammation** | **Absent** (no inflammatory response is triggered) | **Present** (highly inflammatory) |

> **Mnemonic for Apoptotic Changes:** **SCAM**
> **S**hrinkage of the cell
> **C**hromatin condensation
> **A**poptotic body formation
> **M**acrophage engulfment (with no inflammation)

### Physiologic Significance

Apoptosis is a natural and necessary physiological process for remodeling and maintaining tissue homeostasis. Important examples include:
*   **Development:** Removal of the webbing between fingers and toes during [[Apoptosis|fetal development]].
*   **Nervous System:** Death of excess neurons in the [[central nervous system]] during brain development and synapse formation.
*   **Reproduction:** Regression of duct systems during sexual development and the cyclic breakdown of the endometrium resulting in [[menstruation]].
*   **Tissue Turnover:** Routine death of [[Absorption of Carbohydrates|enterocytes]] sloughed off the tips of intestinal villi and the programmed death of blood cells, such as [[Neutrophil Structure and Function|eosinophils]].

### Pathologic Significance and Clinical Application

When the genetic control of apoptosis is disrupted, it leads to significant human disease. 

*   **Deficient Apoptosis (Too little cell death):** Allows abnormal or mutated cells to survive, directly leading to [[Molecualr Basis of Cancer|cancer]] and [[autoimmune diseases]]. For instance, mutation of the tumor suppressor gene known as the p53 gene (which normally triggers apoptosis in defective cells) allows DNA mutations to persist, eventually causing malignancies. 
*   **Excessive Apoptosis (Too much cell death):** Associated with tissue destruction and neurodegenerative diseases such as [[Alzheimer's disease]] and [[Parkinson's disease]]. 
*   **Infections:** Certain viral infections (like [[Acute viral Hepatitis|viral hepatitis]]) can abnormally induce apoptosis in host cells, leading to organ damage.

*(Note: The identification of the genetic mechanisms controlling apoptosis was so groundbreaking that it earned Sydney Brenner, H. Robert Horvitz, and John E. Sulston the 2002 Nobel Prize in Physiology or Medicine for their studies in the nematode C. elegans.)*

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
