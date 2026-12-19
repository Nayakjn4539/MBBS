---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 509
---

# Bronchial Veins

The **bronchial veins** are responsible for carrying venous (deoxygenated) blood away from the proximal portions of the bronchial tree and the larger connective tissue elements of the lungs. They exit the lung parenchyma as posterior structures within the root of the lung.

#### Venous Drainage Pattern
The venous return from the bronchial tree is distinct depending on the depth of the bronchial divisions within the lung and the side of the thoracic cavity.

**1. Proximal Drainage (First and Second Divisions)**
Blood from the principal (primary) bronchi and their first few divisions is drained by the true bronchial veins. There are usually **two bronchial veins** on each side, exhibiting an asymmetrical drainage pattern:
*   **Right Bronchial Veins:** Drain directly into the [[azygos vein]].
*   **Left Bronchial Veins:** Drain into the [[hemiazygos vein]] or the accessory hemiazygos vein.

**2. Distal Drainage (Beyond the Second Division)**
Venous blood from the deeper, more distal parts of the bronchial tree does not empty into the systemic venous system via the bronchial veins. Instead, this deoxygenated blood drains directly into the adjacent [[pulmonary veins]].

#### Clinical and Physiological Significance
*   **Physiological shunt:** Because the distal bronchial blood empties into the pulmonary veins, deoxygenated blood mixes with the newly oxygenated blood returning to the heart. This creates a normal anatomical right-to-left shunt, which is the primary reason why the blood reaching the left atrium has a slightly lower oxygen saturation than the blood leaving the alveolar capillaries. 
*   **Root of the Lung Relations:** The bronchial veins are key components of the pulmonary root, typically situated posteriorly alongside the bronchial arteries and the posterior pulmonary nerve plexus.

#### Summary of Bronchial Venous Drainage

| Side | Proximal Drainage (Bronchial Veins) | Distal Drainage |
| :--- | :--- | :--- |
| **Right** | Azygos vein | Pulmonary veins |
| **Left** | Hemiazygos vein / Accessory hemiazygos vein | Pulmonary veins |

> [!warning] Diagram Alert
> flowchart showing the venous drainage pathways of the right and left bronchial veins into the azygos venous system and pulmonary veins

**Mnemonic!**
To remember the asymmetrical systemic drainage of the proximal bronchial veins, remember the abbreviation **RA-LH** (like Right Arm, Left Hand):
*   **RA**: **R**ight bronchial veins drain to the **A**zygos.
*   **LH**: **L**eft bronchial veins drain to the **H**emiazygos.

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
