---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1065
---

# Mitochondrial Encephalomyopathies

## Pathogenesis and Genetics
Mitochondrial encephalomyopathies represent a distinct group of neurodegenerative diseases and systemic disorders caused by mutations in the [[mitochondrial DNA]] (mtDNA). 

*   **[[Mitochondrial Inheritance]]**: These disorders exhibit exclusive maternal inheritance. Since the ovum contributes almost all of the [[cytoplasm]] (and thus the mitochondria) to the zygote, an affected mother transmits the genetic defect to both her sons and daughters, but only affected daughters can pass it on to the next generation.
*   **Heteroplasmy**: The severity of the disease is highly variable and depends on the proportion of mutated mitochondria versus normal mitochondria within a given cell. 
*   **Oxidative Phosphorylation Defect**: The majority of the mitochondrial genome codes for critical enzymes involved in the oxidative phosphorylation pathway. Mutations severely impair ATP synthesis, depriving cells of energy.

> [!warning] Diagram Alert
> pedigree chart showing exclusive maternal inheritance of mitochondrial disorders where an affected mother transmits the trait to all offspring, but affected fathers transmit to none

## Target Organs and Tissue Susceptibility
Because these disorders fundamentally disrupt cellular energy production, they preferentially affect organs and tissues with the highest baseline metabolic demands (i.e., those highly dependent on [[Oxidative Phosphorylation|oxidative phosphorylation]]). 

The most frequently involved structures include:
*   **Central Nervous System** (Brain)
*   **[[Physiological Anatomy of Skeletal Muscle|Skeletal muscle]]**
*   **[[Cardiac muscle]]**
*   **Eye** (particularly the retinal ganglion cells and [[optic nerve]])
*   **Liver** and **[[Kidney]]**

## Specific Mitochondrial Syndromes
The clinical presentation of mitochondrial disorders can be highly pleiotropic. The most important prototypic syndromes are summarized below.

| Disease Entity | Key Clinical and Pathological Features |
| :--- | :--- |
| **[[Leber Hereditary Optic Neuropathy]] (LHON)** | The prototype of mitochondrial disorders. Characterized by a progressive, bilateral loss of central vision. Often accompanied by cardiac conduction defects and other neurological aberrations. |
| **MELAS** | Stands for **M**itochondrial **E**ncephalopathy, **L**actic **A**cidosis, and **S**troke-like episodes. |
| **NARP Syndrome** | Stands for **N**eurogenic **A**taxia and **R**etinitis **P**igmentosa. |
| **Leigh Syndrome** | A severe neurometabolic disorder of infancy characterized by progressive loss of mental and motor abilities, with necrotic lesions in the brainstem and [[basal ganglia]]. |
| **CPEO** | Stands for **C**hronic **P**rogressive **E**xternal **O**phthalmoplegia. Typically presents with progressive [[ptosis]] and paralysis of the [[extraocular muscles]]. |

### Mnemonic to remember the major Mitochondrial Disorders:
**M**y **L**ittle **N**ephew **L**oves **C**hocolate!
*   **M** = **MELAS**
*   **L** = **Leigh syndrome**
*   **N** = **NARP syndrome**
*   **L** = **Leber hereditary optic neuropathy (LHON)**
*   **C** = **CPEO**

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
