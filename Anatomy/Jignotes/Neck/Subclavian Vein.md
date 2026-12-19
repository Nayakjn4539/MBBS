---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1127
---
# Subclavian Vein

### Origin, Course, and Termination

The subclavian vein is the primary venous channel draining the upper limb and forms a vital component of the venous circulation at the root of the neck. 

*   **Origin:** It begins at the outer border of the first rib as the direct continuation of the [[axillary vein]].
*   **Course:** The vein passes over the first rib into the inferior root of the neck. As it travels medially, it courses through the groove for the subclavian vein on the superior surface of the first rib, which is situated just anterior to the scalene tubercle. 
*   **Termination:** The subclavian vein terminates behind the sternal end of the clavicle by uniting with the [[internal jugular vein]] to form the brachiocephalic vein.

### Anatomical Relations at the Root of the Neck

The subclavian vein occupies a strategic and crowded anatomical space at the cervicothoracic junction, displaying several highly significant relationships:

*   **Anterior (Superficial):** The clavicle sits anterior to the vein, with the vein coming closest to the bone at the junction of the medial and middle thirds of the clavicle (approximately 7 cm from the midline). 
*   **Posterior (Deep):** The scalenus anterior muscle lies directly posterior to the subclavian vein. This muscle serves as an essential anatomical landmark because it separates the anteriorly placed subclavian vein from the posteriorly placed subclavian artery. 
*   **Inferior:** The superior surface of the first rib forms the inferior boundary.
*   **Superior:** The fascia of the lower neck and the overlying superficial structures.

### Tributaries and Lymphatic Junctions

*   **Venous Tributaries:** The subclavian vein predominantly receives the external jugular vein near its terminal end.
*   **Lymphatic Confluence:** The junction where the left subclavian vein and the left internal jugular vein merge is of profound functional importance, as it receives the termination of the [[thoracic duct]]. Similarly, the right lymphatic duct opens at the analogous junction on the right side of the neck. 

> [!warning] Diagram Alert
> A schematic drawing showing the formation of the brachiocephalic vein from the confluence of the subclavian vein and internal jugular vein behind the sternoclavicular joint, highlighting the anterior position of the vein relative to the scalenus anterior muscle and subclavian artery

### Surface Marking

The surface projection of the subclavian vein is clinically utilized for central line placements:
*   It is marked by drawing a broad line along the clavicle extending from slightly medial to its midpoint to the medial end of the clavicle. 

### Clinical Anatomy

*   **Central Venous Access:** The subclavian vein is highly preferred for central venous cannulation, a procedure used for the rapid administration of large volumes of fluids, blood products, or medications that require extensive dilution in the central circulation. It also permits direct monitoring of central venous pressure.
*   **Procedural Complications:** Because of the tight anatomical constraints at the root of the neck, a misdirected needle during subclavian vein catheterization can easily puncture the underlying cervical pleura. This iatrogenic injury results in a [[pneumothorax]] (air in the pleural cavity). 

| **Structure** | **Anatomical Feature / Relationship** |
| :--- | :--- |
| **Origin** | Continuation of axillary vein at the outer border of the 1st rib. |
| **Termination** | Joins internal jugular vein behind the sternal end of the clavicle. |
| **Crucial Separator** | Scalenus anterior muscle separates the anterior subclavian vein from the posterior subclavian artery. |
| **Major Lymphatic Entry** | Thoracic duct (left) and Right lymphatic duct (right). |

> **Mnemonic for the position of the Subclavian Vessels:**
> *“The **V**ein is **V**ain and poses in front, while the **A**rtery is **A**wkward and hides behind.”*
> The subclavian **V**ein lies anterior to the scalenus anterior muscle, while the subclavian **A**rtery lies posterior to it.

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
