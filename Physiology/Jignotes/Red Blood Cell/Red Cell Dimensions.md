---
status: pending
tags: []
subject: Physiology
topic: Red Blood Cell
up: 416
---

# Red Cell Dimensions

### Red Cell Dimensions and Morphology

The normal human red blood cell (or [[Hemoglobin|erythrocyte]]) is structurally specialized to perform its primary function of transporting oxygen and carbon dioxide efficiently.

> [!warning] Diagram Alert
> Structure of a red blood cell showing the biconcave dimensions with central and peripheral thickness

#### Measurements and Physical Dimensions
The precise physical dimensions of a standard red blood cell are highly conserved and crucial for its physiological function. 

| Parameter | Measurement |
| :--- | :--- |
| **Shape** | Circular, non-nucleated, biconcave disc |
| **Diameter** | 7.5 Âµm (Range: 7 to 8 Âµm) |
| **Thickness (Periphery)** | 2 Âµm |
| **Thickness (Center)** | 1 Âµm (Minimum 0.8 Âµm) |
| **Surface Area** | 140 ÂµmÂ² |

*Mnemonic:* To remember the standard dimensions of an RBC, think of the sequence **7.5 - 2 - 1 - 140** (*Diameter - Periphery - Center - Surface Area*).

#### Physiological Significance of the Biconcave Shape
The unique biconcave disc configuration and cellular dimensions grant the erythrocyte several major functional advantages:

*   **Maximal Gas Exchange:** The biconcave shape provides a much greater surface area (140 ÂµmÂ²) than a spherical cell of the same volume. This maximizes the area available for the rapid diffusion and exchange of oxygen and carbon dioxide between the cell and the surrounding plasma.
*   **High Deformability:** The shape, combined with the presence of specialized structural proteins like spectrin and ankyrin in the membrane skeleton, makes the cell highly deformable. 
*   **Capillary Transit:** This extreme deformability allows the 7.5 Âµm red blood cell to easily fold and squeeze through narrow capillaries (which can be as small as 5 Âµm in diameter) and the tight spaces of the splenic pulp without rupturing.
*   **Resistance to Osmotic Lysis:** The biconcave shape and membrane plasticity provide extra "slack" to the cell membrane, allowing the cell to swell significantly in hypotonic environments before bursting. This makes the red blood cell less osmotically fragile.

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
