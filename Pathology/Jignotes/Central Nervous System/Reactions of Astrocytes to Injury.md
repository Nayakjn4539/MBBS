---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1022
---

# Reactions of Astrocytes to Injury

### Normal Structure and Role of Astrocytes
*   **Origin:** Astrocytes are derived from neuroectodermal tissues.
*   **Morphology:** They are stellate cells equipped with numerous fine branching processes. On routine Haematoxylin and Eosin (H&E) stains, an astrocyte exhibits a round or oval vesicular [[nucleus]] but notably lacks a prominent nucleolus, and typically has scanty [[cytoplasm]].
*   **Function:** They form the supportive matrix of the Central Nervous System and provide maintenance to the neurons.

### Pathologic Reactions to CNS Injury
Unlike neurons, which are incapable of dividing after the first few weeks of birth (rendering neuronal damage irreversible), the neuroglial cells, including astrocytes, actively respond to injury.

#### 1. Gliosis and Reactive Astrocytosis
*   **Definition:** The hallmark reaction of astrocytes to any significant damage in the Central Nervous System is reactive proliferation, a process medically termed as gliosis or reactive astrocytosis.
*   **Mechanism of Repair:** When neural tissue is damaged (e.g., due to ischaemia or [[Hospital Infection Control|infection]]), the dead nerve cells die, disappear, and are eventually replaced by proliferating astrocytes. 
*   **Glial Scar Formation:** This astrocytic proliferation forms a structural replacement and protective barrier known as fibrillary gliosis (the CNS equivalent of a fibrous scar), often accompanied by very fine [[fibrosis]].

> [!warning] Diagram Alert
> Flowchart illustrating the sequence of events from CNS injury, to macrophage clearance of debris, culminating in the formation of a glial scar by reactive astrocytes

### Astrocytic Reactions in Specific Pathologies

| **Pathological Condition** | **Reaction of Astrocytes** |
| :--- | :--- |
| **Cerebral Infarction** (Stroke) | Initial [[Tissue Necrosis\|necrosis]] is cleared by [[macrophages]] over weeks to months. This is followed by prominent reactive astrocytosis and vascular proliferation. Ultimately, it results in an old cystic infarct traversed by small blood vessels and surrounded by peripheral fibrillary gliosis. |
| **[[Multiple Sclerosis]]** | **Active enlarging plaques:** Characterized by the loss of oligodendrocytes and the presence of intense reactive astrocytosis mixed with lipid-laden macrophages. <br><br> **Old inactive plaques:** Show well-developed gliosis, though the individual astrocytes become less prominent over time. |
| **[[Astrocytoma]]** (Neoplasia) | Astrocytes can undergo malignant transformation to form gliomas. <br> - *[[Pilocytic astrocytoma]]* (Grade I): Typically seen in children, showing characteristic Rosenthal fibers and microcysts. <br> - *Glioblastoma multiforme* (Grade IV): Highly malignant, exhibiting serpentine necrosis and glomeruloid bodies. |

> **Mnemonic:** To remember the primary responses of astrocytes to injury, think **C-A-R-S**:
> **C** - **C**learance assistance (they follow macrophages after an infarct)
> **A** - **A**strocytosis (they undergo reactive proliferation)
> **R** - **R**eplacement of dead neurons
> **S** - **S**car formation (they create fibrillary gliosis)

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
