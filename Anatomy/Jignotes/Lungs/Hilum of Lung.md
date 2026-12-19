---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 500
---

# Hilum of Lung

### Definition and Location
The **root of the lung** is a short, broad pedicle that connects the medial surface of the lung to the [[mediastinum]]. The **hilum** is the actual wedge-shaped anatomical depression on the mediastinal surface of the lung through which the structures that form the root enter and exit. 

*   **Vertebral Level:** The roots of the lungs commonly lie opposite the bodies of the **T5, T6, and T7** thoracic vertebrae.
*   **Pleural Covering:** The root is enveloped by a double-layered sleeve of pleura (visceral and parietal layers reflecting upon one another), which extends inferiorly as a loose fold known as the [[pulmonary ligament]]. This ligament allows for the expansion of pulmonary veins during increased venous return.

### Contents of the Lung Root
The structures passing through the hilum to form the root of the lung include:
*   Principal (main) bronchus on the left; **eparterial** and **hyparterial bronchi** on the right.
*   One pulmonary artery.
*   Two pulmonary veins (superior and inferior).
*   Bronchial arteries (one on the right, two on the left).
*   Bronchial veins.
*   Anterior and posterior pulmonary nerve plexuses (autonomic).
*   Lymphatic vessels and bronchopulmonary (hilar) lymph nodes.
*   Areolar connective tissue.

### Arrangement of Structures at the Hilum

> [!warning] Diagram Alert
> Arrangement of structures in the right and left lung hila from anterior to posterior and superior to inferior

The anatomical arrangement of the major vascular and bronchial structures entering the hilum is highly consistent and frequently tested.

#### 1. Anteroposterior Arrangement (Similar on Both Sides)
From anterior to posterior, the arrangement follows a strict pattern for both the right and left lungs.

| Position | Structure |
| :--- | :--- |
| **Anterior** | Superior pulmonary vein |
| **Middle** | Pulmonary artery |
| **Posterior** | Bronchus |

*Mnemonic for Anterior to Posterior:* **VAB** 
*   **V**ein (Superior pulmonary)
*   **A**rtery (Pulmonary)
*   **B**ronchus 

#### 2. Superoinferior Arrangement (Differs by Side)
The superior-to-inferior arrangement differs between the right and left lungs due to the early branching of the right principal bronchus. 

| Position | Right Lung | Left Lung |
| :--- | :--- | :--- |
| **Superior** | Eparterial bronchus | Pulmonary artery |
| **Middle** | Pulmonary artery | Left principal bronchus |
| **Lower Middle** | Hyparterial bronchus | *(Empty/Not applicable)* |
| **Inferior** | Inferior pulmonary vein | Inferior pulmonary vein |

*Mnemonic for Right Hilum (Top to Bottom):* **E**very **A**natomist **H**ates **V**eins
*   **E**parterial bronchus
*   **A**rtery (Pulmonary)
*   **H**yparterial bronchus
*   **V**ein (Inferior pulmonary)

*Mnemonic for Left Hilum (Top to Bottom):* **ABV** (**A**lways **B**e **V**entilating)
*   **A**rtery (Pulmonary)
*   **B**ronchus (Principal)
*   **V**ein (Inferior pulmonary)

### Relations of the Lung Root
The roots of the lungs share common anterior, posterior, and inferior relations, but differ superiorly and in their specific vascular/visceral contacts.

#### Common Relations (Both Sides)
*   **Anterior:** [[phrenic nerve]], pericardiacophrenic vessels, and the anterior pulmonary plexus.
*   **Posterior:** [[vagus nerve]] and the posterior pulmonary plexus.
*   **Inferior:** Pulmonary ligament.

#### Specific Relations
| Relation | Right Lung Root | Left Lung Root |
| :--- | :--- | :--- |
| **Superior** | Terminal arch of the azygos vein | Arch of the aorta |
| **Anterior** | [[superior vena cava]] and right atrium | *(No additional major specific relation)* |
| **Posterior** | *(No additional major specific relation)* | Descending thoracic aorta |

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
