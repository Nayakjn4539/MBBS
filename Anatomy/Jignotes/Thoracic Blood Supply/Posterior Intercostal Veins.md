---
status: pending
tags: []
subject: Anatomy
topic: Thoracic Blood Supply
up: 486
---
# Posterior Intercostal Veins

The posterior intercostal veins are a network of vessels responsible for the venous drainage of the [[thoracic wall]] and the posterior intercostal spaces. There are 11 pairs of posterior intercostal veins, corresponding to the 11 intercostal spaces.

#### General Characteristics and Arrangement
*   **Location**: They run within the costal groove at the inferior border of the corresponding upper rib.
*   **Neurovascular Bundle Order**: The arrangement of structures in the upper part of the intercostal space, from superior to inferior, is **V**ein, **A**rtery, **N**erve (**VAN**). 
    *   *Mnemonic:* **VAN** (Vein is highest, Nerve is lowest).
*   **Relationship to Arteries**: The posterior intercostal veins do not strictly follow the same drainage pattern as the origin of the [[posterior intercostal arteries]]. Their termination differs significantly between the right and left sides of the thorax.

> [!warning] Diagram Alert
> Cross-section of an intercostal space showing the neurovascular bundle (VAN) in the costal groove between the internal and innermost intercostal muscles

---

### Venous Drainage Pattern

The drainage pattern is highly asymmetrical. The right side primarily drains into the azygos venous system, while the left side utilizes the [[hemiazygos vein]], [[accessory hemiazygos vein]], and the left brachiocephalic vein.

#### Table: Termination of Posterior Intercostal Veins

| Intercostal Vein | Right Side Drainage | Left Side Drainage |
| :--- | :--- | :--- |
| **1st (Highest)** | Directly into the Right Brachiocephalic Vein | Directly into the Left Brachiocephalic Vein |
| **2nd, 3rd, 4th** | Unite to form the Right Superior Intercostal Vein &rarr; Drains into the [[Azygos Vein]] (specifically the arch) | Unite to form the Left Superior Intercostal Vein &rarr; Drains into the Left Brachiocephalic Vein |
| **5th to 8th** | Directly into the Azygos Vein | Drain into the Accessory Hemiazygos Vein |
| **9th, 10th, 11th** | Directly into the Azygos Vein | Drain into the Hemiazygos Vein |

> [!warning] Diagram Alert
> Schematic flowchart showing the asymmetrical drainage of the right and left posterior intercostal veins into the azygos, hemiazygos, accessory hemiazygos, and brachiocephalic veins

---

### Important Associated Veins

*   **Subcostal Vein**: The vein lying below the 12th rib is termed the subcostal vein (not an intercostal vein). 
    *   The **right subcostal vein** joins the right ascending lumbar vein to form the Azygos Vein.
    *   The **left subcostal vein** joins the left ascending lumbar vein to form the Hemiazygos Vein.
*   **Left Superior Intercostal Vein**: Formed by the union of the 2nd, 3rd, and 4th left posterior intercostal veins. It crosses the aortic arch and the left vagus nerve to empty into the left brachiocephalic vein.
*   **Right Superior Intercostal Vein**: Formed by the 2nd, 3rd, and 4th right posterior intercostal veins and drains into the arch of the Azygos Vein before it empties into the [[Superior Vena Cava]].

---

### Applied Anatomy and Clinical Significance

*   **Thoracentesis / Pleural Tapping**:
    *   When inserting a needle to drain [[pleural effusion]] or relieve a [[pneumothorax]], the needle must be passed over the *superior border* of the lower rib (the lower part of the intercostal space). 
    *   Inserting the needle just below a rib risks puncturing the posterior intercostal vein, posterior intercostal artery, or intercostal nerve lying within the costal groove.
*   **Collateral Circulation**: 
    *   The azygos venous system (which receives the posterior intercostal veins) serves as a critical collateral pathway connecting the [[Inferior Vena Cava]] (IVC) and Superior Vena Cava (SVC). If the IVC or SVC is obstructed, these veins dilate to return blood to the [[heart]].
*   **Spread of Malignancy and Infection**:
    *   The posterior intercostal veins communicate extensively with the valveless internal vertebral venous plexus (Batson's plexus). This provides a direct route for the spread of infections or tumor metastases (e.g., from [[breast cancer]] or prostate cancer) into the vertebral column and cranial cavity.

---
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
