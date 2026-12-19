---
status: pending
tags: []
subject: Anatomy
topic: Structures
up: 37
---

# End Artery

### Definition
An end artery (or terminal artery) is a blood vessel that represents the only supply of oxygenated blood to a specific portion of tissue. These vessels do not possess precapillary anastomoses with their neighboring arteries. Because they lack collateral circulation, the sudden occlusion of an end artery leads to severe ischemia and subsequent [[infarction]] (necrosis) of the tissue it supplies. 

> [!warning] Diagram Alert
> A comparative schematic showing an absolute end artery with no collateral branches versus a functional end artery with narrow, insufficient capillary anastomoses

### Classification of End Arteries

End arteries are broadly classified into two major categories based on the complete absence or functional inadequacy of their anastomoses:

| **Type of End Artery** | **Description** | **Examples** |
| :--- | :--- | :--- |
| **Absolute End Arteries** (True End Arteries) | Arteries that completely lack any anastomoses (connections) with adjacent arteries. Occlusion guarantees absolute ischemia and tissue death. | • Central artery of retina<br>• Labyrinthine artery of the internal ear |
| **Functional End Arteries** | Arteries that have structurally present but functionally insufficient anastomoses. If the main vessel is abruptly occluded, the collateral channels are too narrow to maintain adequate tissue viability. | • Coronary arteries supplying the myocardium<br>• Terminal cerebral arteries in the brain<br>• Renal artery branches<br>• [[Splenic artery]] branches |

### Clinical Anatomy & Applied Pathophysiology

The clinical significance of end arteries is primarily associated with their vulnerability to obstruction (e.g., via [[thrombosis]] or [[embolism]]).

*   **Ophthalmic Ischemia**: The central artery of retina is an absolute end artery supplying the inner nervous layers of the [[retina]]. Its blockage (e.g., from an atheromatous plaque or embolus) results in sudden, painless, and irreversible blindness in the affected eye.
*   **Myocardial Infarction**: The coronary arteries are functional end arteries. Though their branches weakly anastomose with each other, they cannot rapidly compensate for acute blockage, leading to localized myocardial necrosis (heart attack).
*   **Cerebrovascular Accidents (Stroke)**: Terminal cerebral arteries within the brain substance act as functional end arteries. Thrombosis or rupture of these arteries results in a cerebral infarction, frequently manifesting clinically as contralateral [[hemiplegia]] or sensory deficits depending on the supplied region.
*   **Pediatric Osteomyelitis**: In the growing long bones of children, the nutrient artery branches into metaphyseal arteries. Before epiphyseal fusion, these act as functional end arteries forming sharp hair-pin bends in the [[metaphysis]]. This sluggish blood flow creates an ideal environment for bacterial settling, making the metaphysis the most common site for acute osteomyelitis. 
*   **Tissue Infarction**: Organs supplied by end arteries (like the [[spleen]] and [[kidneys]]) undergo wedge-shaped localized coagulative necrosis when their respective arterial branches are obstructed.

### Mnemonic for Important End Arteries
To easily remember the classic examples of end arteries in the human body, use the mnemonic **BRICKS**:

*   **B** - Brain (Terminal cerebral arteries)
*   **R** - Retina (Central artery of retina)
*   **I** - Internal ear (Labyrinthine artery)
*   **C** - Coronary arteries
*   **K** - Kidneys (Terminal renal branches)
*   **S** - Spleen (Splenic branches)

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
