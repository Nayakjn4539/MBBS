---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 501
---

# Root of Lung

### Definition and Location
The **Root of the Lung** is a short, broad pedicle that connects the medial surface of the lung to the [[mediastinum]]. It acts as a conduit for all the tubular and neurovascular structures entering or leaving the lung at the hilum. 
*   **Vertebral Level:** It is situated opposite the bodies of the fifth, sixth, and seventh thoracic vertebrae (T5–T7).

> [!warning] Diagram Alert
> cross-sectional and medial views showing the structures passing through the hilum of the right and left lungs, illustrating their superoinferior and anteroposterior relationships

### Contents of the Root
The root of the lung is composed of the following structures:
*   **Bronchi:** Principal bronchus on the left side; eparterial and hyparterial bronchi on the right side.
*   **Vessels:** 
    *   One pulmonary artery.
    *   Two pulmonary veins (superior and inferior).
    *   Bronchial arteries (one on the right, two on the left).
    *   Bronchial veins.
*   **Nerves:** Anterior and posterior pulmonary nerve plexuses.
*   **Lymphatics:** Lymphatic vessels and bronchopulmonary (hilar) lymph nodes.
*   **Connective Tissue:** Loose areolar tissue enveloping all structures.

### Arrangement of Structures in the Root
The structures within the root follow a highly specific anatomical arrangement, which differs slightly between the right and left sides.

#### 1. Anteroposterior Arrangement (Front to Back)
The arrangement from anterior to posterior is identical on **both** the right and left sides:
1.  **V**ein (Superior pulmonary vein is most anterior)
2.  **A**rtery (Pulmonary artery is in the middle)
3.  **B**ronchus (Principal or lobar bronchi are most posterior, with bronchial vessels on their posterior walls)

*Mnemonic:* **VAB** (From front to back: **V**ein, **A**rtery, **B**ronchus). 

#### 2. Superoinferior Arrangement (Top to Bottom)
Due to the early branching of the right main bronchus before entering the hilum, the top-to-bottom arrangement differs between the two sides:

| Right Root | Left Root |
| :--- | :--- |
| **Eparterial Bronchus** (Highest structure) | **Pulmonary Artery** (Highest structure) |
| **Pulmonary Artery** | **Principal Bronchus** |
| **Hyparterial Bronchus** | **Inferior Pulmonary Vein** (Lowest structure) |
| **Inferior Pulmonary Vein** (Lowest structure) | *(No 4th structure in vertical line)* |

*Mnemonic for Superoinferior Order:* 
*   **Left:** **ABV** (**A**rtery, **B**ronchus, **V**ein) 
*   **Right:** **B**rother **A**lways **B**rings **V**egetables (**B**ronchus eparterial, **A**rtery, **B**ronchus hyparterial, **V**ein)

### Relations of the Root
The lung roots are intimately related to several major mediastinal structures. While some relations are common to both sides, others are distinct due to the asymmetry of the thoracic viscera.

| Aspect | Common Relations (Both Sides) | Right Side Specifically | Left Side Specifically |
| :--- | :--- | :--- | :--- |
| **Anterior** | Phrenic nerve, Pericardiacophrenic vessels, Anterior pulmonary plexus | Superior vena cava, Right atrium | - |
| **Posterior**| Vagus nerve, Posterior pulmonary plexus | - | Descending thoracic aorta |
| **Superior** | - | Terminal part of the azygos vein (arches over the root) | Arch of the aorta (arches over the root) |
| **Inferior** | [[pulmonary ligament]] | - | - |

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
