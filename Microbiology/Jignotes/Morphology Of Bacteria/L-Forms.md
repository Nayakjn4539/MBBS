---
status: pending
tags: []
subject: Microbiology
topic: Morphology Of Bacteria
up: 33
---

# L-Forms

### L-Forms of Bacteria

**Definition and Basics**
* L-forms are **cell wall deficient bacteria**.
* Unlike the *[[Mycoplasma Pneumoniae|Mycoplasma]]* species which naturally lack a cell wall permanently, L-forms are derived from normal bacteria that originally possessed a cell wall.
* Due to the lack of rigid structural support from a peptidoglycan layer, they are highly **pleomorphic** (exhibiting variable shapes and sizes).

**Etiology and Formation**
* **Spontaneous Formation:** Can occur naturally in specific environmental conditions.
* **Induced Formation:** Most commonly formed when bacteria are exposed to **cell wall inhibitors** (e.g., penicillin and other beta-lactam antibiotics).
* **Versatility:** They can be generated from almost any **gram-positive bacteria** or **gram-negative bacteria**.
* **Reversibility:** When subcultured in appropriate liquid media (in the absence of the inhibitory agent), L-forms can revert back to their original, rigid, walled bacterial state. 

> [!warning] Diagram Alert
> flowchart showing normal walled bacteria converting to pleomorphic l-forms upon exposure to penicillin and reverting back to normal walled bacteria when the antibiotic is removed

**Historical Context and Classic Examples**
* **First Discovery:** Initially demonstrated and isolated from *Streptobacillus moniliformis* (a causative agent of rat bite fever).
* In fresh cultures, *Streptobacillus moniliformis* frequently develops into L-forms, appearing as irregular chains of [[Bacterial Classification#Gram-Negative Bacilli|gram-negative bacilli]] with beaded or fusiform swellings.

**Clinical Significance and Importance**
* **Antibiotic Resistance:** Because they lack a bacterial cell wall, they are inherently resistant to antibiotics that target cell wall synthesis.
* **Persistence of Infection:** While L-forms themselves generally do not cause active disease directly, they play a crucial role in the **survival and persistence of infections** during ongoing antibiotic therapy. 
* Once the antibiotic therapy is discontinued, these dormant forms can revert to their fully pathogenic, walled state and cause clinical relapse.

**Mnemonic**
To easily remember the key features of L-forms for exams, use the mnemonic **L-FORM**:
* **L** - **Lacks cell wall** (cell-wall deficient)
* **F** - **Formed** by penicillin / cell wall inhibitors
* **O** - **Opportunistic persistence** (survive and hide during antibiotic therapy)
* **R** - **Reversible** (can revert back to normal bacteria in liquid media)
* **M** - *Streptobacillus moniliformis* (first demonstrated organism)

**Comparison Table: L-Forms vs. *Mycoplasma***

| Feature | L-Forms | *Mycoplasma* |
| :--- | :--- | :--- |
| **Origin** | Derived from typical bacteria | Naturally occurring distinct genus of bacteria |
| **Cell Wall Status** | Deficient (lost due to environment or drugs) | Naturally and permanently absent |
| **Reversibility** | Can revert to walled forms in ideal conditions | Cannot form a cell wall under any conditions |
| **Clinical Role** | Responsible for persistence of bacterial infections | Causes primary atypical [[pneumonia]] and urogenital infections |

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
