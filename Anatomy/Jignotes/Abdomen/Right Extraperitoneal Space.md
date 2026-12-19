---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 593
---

# Right Extraperitoneal Space

### Classification
The **right extraperitoneal space** is anatomically classified as one of the extraperitoneal [[subphrenic spaces]]. The subphrenic spaces are potential spaces situated just below the diaphragm in relation to the liver, serving as critical anatomical zones where pathological fluids such as pus or blood can accumulate.

### Anatomical Location and Relations
*   **Position:** It is situated completely outside the peritoneal cavity. 
*   **Topographic Relations:** The space lies specifically around the upper pole of the right kidney.
*   **Associated Structures:** Due to its location at the upper pole of the kidney, it is intimately associated with the right suprarenal (adrenal) gland, the perirenal fat, and the surrounding renal fascia.

### Extraperitoneal Subphrenic Spaces
To understand the right extraperitoneal space in context, it is important to distinguish it from the other extraperitoneal spaces of the upper abdomen:

| Extraperitoneal Space | Anatomical Location |
| :--- | :--- |
| **Right extraperitoneal space** | Lies around the upper pole of the right kidney. |
| **Left extraperitoneal space** | Lies around the left suprarenal gland and the upper pole of the left kidney. |
| **Midline extraperitoneal space** | Corresponds to the bare area of the liver, bounded by the superior and inferior layers of the coronary ligament. |

### Clinical Anatomy
*   **Abscess Formation:** Because it is a distinct anatomical compartment, it serves as a potential site for localized fluid accumulation. Infections arising from the right kidney or right suprarenal gland can lead to the collection of pus in this specific area, resulting in a right perinephric abscess.
*   **Spread of Infection:** As an extraperitoneal space, infections here remain compartmentalized within the retroperitoneal/extraperitoneal fascial boundaries and do not readily spill over into the greater sac of the peritoneal cavity unless the fascial barriers are breached.

> [!warning] Diagram Alert
> A sagittal and cross-sectional schematic showing the subdivisions of the subphrenic spaces, specifically highlighting the right extraperitoneal space surrounding the upper pole of the right kidney

### Mnemonic
To easily remember the three extraperitoneal subphrenic spaces, use the mnemonic **R**eally **L**arge **M**argin:
*   **R**ight extraperitoneal space
*   **L**eft extraperitoneal space
*   **M**idline extraperitoneal space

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
