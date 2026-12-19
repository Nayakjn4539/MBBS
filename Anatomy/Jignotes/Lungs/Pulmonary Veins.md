---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 510
---

# Pulmonary Veins

### Overview and Function
The pulmonary veins are large blood vessels that carry oxygenated blood from the lungs back to the heart. Unlike most veins in the body, which carry deoxygenated blood, the pulmonary veins carry freshly oxygenated blood from the alveoli to the [[left atrium]]. There are typically four pulmonary veins in the human body:
*   **Right superior pulmonary vein**
*   **Right inferior pulmonary vein**
*   **Left superior pulmonary vein**
*   **Left inferior pulmonary vein**

### Intrapulmonary Course and Segmental Relations
The anatomical arrangement of the pulmonary veins within the lung parenchyma differs significantly from that of the bronchi and pulmonary arteries. 
*   **Intersegmental Pathway:** The pulmonary veins do not accompany the bronchi or pulmonary arteries into the center of a bronchopulmonary segment. Instead, they run within the connective tissue septa that form the intersegmental planes.
*   **Drainage Pattern:** Because of their intersegmental location, each bronchopulmonary segment is drained by more than one vein, and each vein typically drains adjacent segments. 
*   **Convergence:** The segmental venules merge as they travel toward the hilum. Near the hilum, the veins become positioned ventromedial to the bronchus.

### Relations at the Lung Root (Hilum)
At the lung root, the pulmonary veins form the anterior and inferior-most boundaries of the vascular and respiratory structures.

**Right Lung Hilum**
*   The superior and inferior pulmonary veins are situated in the anterior and inferior parts of the lung root. 
*   From anterior to posterior, the arrangement is typically: Pulmonary veins $\rightarrow$ Pulmonary artery $\rightarrow$ Bronchus.

**Left Lung Hilum**
*   The superior pulmonary vein is often the most anterior structure at the hilum, sitting directly anterior to the left main bronchus.
*   The inferior pulmonary vein is situated inferior to the bronchus.
*   From superior to inferior, the general order of structures is: Pulmonary artery $\rightarrow$ Left main (hyparterial) bronchus $\rightarrow$ Inferior pulmonary vein.

> [!warning] Diagram Alert
> anatomical relations of the pulmonary veins at the right and left lung hila

### Pericardial and Cardiac Connections
*   **Termination:** All four pulmonary veins exit the lung hila and pierce the fibrous pericardium to open directly into the posterior wall of the left atrium.
*   **Oblique Pericardial Sinus:** As the visceral layer of serous pericardium reflects onto the parietal layer around the pulmonary veins, it forms a blind cul-de-sac called the oblique sinus. The right pair and left pair of pulmonary veins form the right and left lateral boundaries of this sinus, respectively. This space provides room for the expansion of the left atrium.

### Embryological Origin
During fetal development, the terminal parts of the pulmonary veins are incorporated into the developing heart. The smooth posterior wall of the definitive left atrium is formed by the absorption of the dilated terminal parts of the primitive pulmonary veins.

### Clinical and Surgical Anatomy
**Segmental Resection (Segmentectomy)**
Because the pulmonary veins course through the connective tissue separating the bronchopulmonary segments, they serve as critical surgical landmarks. During a segmental resection to remove localized disease (like an abscess or primary lung malignancy), the surgeon works along the intersegmental veins to accurately identify the boundaries of the segment and safely isolate it without compromising the vascular drainage of adjacent, healthy pulmonary units.

| Feature | Pulmonary Arteries | Pulmonary Veins |
| :--- | :--- | :--- |
| **Blood Type** | Deoxygenated | Oxygenated |
| **Course** | Intrasegmental (central) | Intersegmental (peripheral) |
| **Relationship to Bronchi** | Accompany the bronchi (dorsolateral) | Do not accompany the bronchi |
| **Cardiac Connection** | Arise from Right Ventricle | Drain into Left Atrium |

> **Mnemonic for Hilar Structures (Superior to Inferior on the Left):**
> **A**ll **B**oys **V**ote!
> **A**rtery $\rightarrow$ **B**ronchus $\rightarrow$ **V**ein (Inferior Pulmonary Vein).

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
