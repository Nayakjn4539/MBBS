---
status: pending
tags: []
subject: Microbiology
topic: Morphology Of Bacteria
up: 32
---

# Protoplasts and spheroplasts

### Bacteria with Defective Cell Walls: Protoplasts and Spheroplasts

Under specific conditions, the bacterial cell wall can be degraded or its synthesis inhibited, resulting in the formation of cell wall defective bacteria. The two major forms of these structurally altered organisms are protoplasts and spheroplasts.

#### Formation and Inducing Agents
The synthesis and structural integrity of the cell wall may be inhibited or interfered with by various factors, including:
*   **Antibiotics**: Agents such as penicillin actively interfere with the cross-linking of the peptidoglycan layer.
*   **Lysozyme**: An [[Enzyme|enzyme]] normally present in many tissue fluids (such as tears and saliva) that lyses susceptible bacteria by cleaving the Î²1â†’4 linkages in the peptidoglycan backbone.
*   **[[Bacteriophages]]**: Viral agents that can disrupt bacterial structures during their replicative cycle.

When lysozyme acts on bacteria suspended in a **hypertonic solution** (which prevents the cell from bursting due to osmotic pressure), the bacteria lose their rigid structural shape and become spherical, wall-deficient bodies.

#### Protoplasts
*   **Origin:** Derived primarily from **Gram-positive bacteria**.
*   **Structure:** They undergo the *complete loss* of the cell wall.
*   **Boundary:** The cell becomes bounded exclusively by the fragile cytoplasmic membrane.
*   **Osmotic Fragility:** They are highly susceptible to osmotic lysis and can only survive if maintained in a hypertonic environment.

#### Spheroplasts
*   **Origin:** Derived primarily from **Gram-negative bacteria**.
*   **Structure:** They undergo the *partial loss* of the cell wall. While the peptidoglycan layer is destroyed, the outer membrane (which contains lipopolysaccharide) remains attached to the cell.
*   **Boundary:** The cell is bounded by both the cytoplasmic membrane and the remnants of the outer membrane.

> [!warning] Diagram Alert
> flowchart showing the formation of protoplasts and spheroplasts from gram-positive and gram-negative bacteria under the influence of lysozyme in a hypertonic solution

#### Differences Between Protoplasts and Spheroplasts

| Feature | Protoplast | Spheroplast |
| :--- | :--- | :--- |
| **Origin** | Derived from Gram-positive bacteria | Derived from Gram-negative bacteria |
| **Cell Wall Status** | Completely absent | Partially absent (peptidoglycan lost, outer membrane remains) |
| **Outer Membrane** | Absent | Present |

*Mnemonic:* **P**rotoplasts are from **G**ram-**P**ositive bacteria (**P** for **P**ositive = **P**rotoplast). 

#### Clinical Significance
*   **Persistence of Infection:** Bacteria with a defective cell wall can evade certain host defenses and play a major role in the persistence of chronic infections, such as [[pyelonephritis]].
*   **Therapeutic Evasion:** Because these forms lack an intact cell wall, they are intrinsically resistant to beta-lactam antibiotics (like penicillin) that specifically target cell wall synthesis.

#### Related Concept: L-Forms
While protoplasts and spheroplasts are typically artificially induced and often unable to replicate, **[[L-forms]]** are a special category of cell wall deficient bacteria that *are* capable of independent replication and division.
*   **Formation:** They can occur spontaneously or be induced by cell wall inhibitors (e.g., penicillin).
*   **First Discovery:** They were first demonstrated in *Streptobacillus moniliformis*.
*   **Morphology:** Because they lack a rigid wall, they present as highly pleomorphic bacteria (varying shapes and sizes).
*   **Clinical Role:** Like other wall-deficient forms, they are highly implicated in the chronicity and persistence of resistant infections.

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
