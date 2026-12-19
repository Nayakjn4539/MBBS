---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 221
---

# Development of Stomach

### Origin and Primordium
The [[stomach]] develops from the distal part of the foregut. During the 4th week of intrauterine life, it appears initially as a fusiform dilatation located just distal to the esophagus. 

At this early stage, the primitive stomach is oriented in the median plane and presents with:
*   An anterior border and a posterior border.
*   A right surface and a left surface.

It is suspended within the abdominal cavity by two peritoneal folds:
*   **Dorsal mesogastrium**: Attaches the dorsal (posterior) border of the stomach to the posterior abdominal wall.
*   **Ventral mesogastrium**: Attaches the ventral (anterior) border of the stomach to the septum transversum.

### Differential Growth and Formation of Curvatures
As development progresses, the borders of the primitive stomach grow at different rates:
*   The posterior border grows much faster than the anterior border. 
*   This rapid, unequal growth leads to the formation of the highly convex greater curvature from the original posterior border.
*   The slower-growing anterior border forms the relatively concave lesser curvature.

### Rotations of the Stomach
The definitive shape, position, and relations of the stomach are achieved through its rotation around two distinct axes. 

> [!warning] Diagram Alert
> sequential transverse and coronal sections showing the 90-degree clockwise rotation of the primitive stomach, differential growth of borders, and the consequent formation of the lesser sac

**1. Rotation along the Vertical (Longitudinal) Axis**
The stomach undergoes a 90-degree clockwise rotation along its vertical axis (when viewed from above). 
*   **Surface Shifts:** As a result of this rotation, the original left surface comes to face anteriorly, and the original right surface comes to face posteriorly.
*   **Border Shifts:** The faster-growing posterior border is displaced to the left, becoming the definitive greater curvature. The anterior border is displaced to the right, establishing the definitive lesser curvature.

**2. Rotation along the Anteroposterior Axis**
Following the longitudinal rotation, the stomach also rotates along an anteroposterior axis.
*   The cranial (cardiac) end moves downwards and to the left.
*   The caudal (pyloric) end moves upwards and to the right.
This secondary rotation establishes the final transverse and oblique orientation of the stomach in the abdominal cavity.

### Effect of Rotation on Nerve Supply
Prior to rotation, the left and right vagus nerves supply the left and right surfaces of the primitive stomach, respectively. Due to the 90° clockwise rotation:
*   The left vagus nerve shifts to supply the anterior wall, forming the anterior vagal trunk.
*   The right vagus nerve shifts to supply the posterior wall, forming the posterior vagal trunk.

> **Mnemonic:** Remember **LARP** to recall the vagal shifts: **L**eft becomes **A**nterior, **R**ight becomes **P**osterior.

### Development of Mesenteries and the Lesser Sac
The rotations of the stomach profoundly impact the attached mesenteries, fundamentally altering the peritoneal cavity's layout:
*   **Formation of the Lesser Sac:** The 90° rotation along the vertical axis pulls the dorsal mesogastrium to the left. This creates a newly formed pouch-like peritoneal space behind the stomach known as the [[lesser sac]] or omental bursa.
*   **Shift of the Ventral Mesogastrium:** The ventral mesogastrium is simultaneously pulled to the right, contributing to the formation of the [[lesser omentum]].

#### Derivatives of the Mesogastria
| Primitive Structure | Definitive Adult Derivatives |
| :--- | :--- |
| **Dorsal mesogastrium** | [[Greater omentum]], Lienorenal ligament, Gastrosplenic ligament, Gastrophrenic ligament |
| **Ventral mesogastrium** | Lesser omentum, [[Falciform ligament]], Coronary ligaments, Triangular ligaments |

### Timetable of Gastric Development
*   **4th Week:** The fusiform dilatation representing the primitive stomach becomes visually distinct.
*   **5th Week:** The stomach begins its characteristic rotation and continues to dilate.
*   **6th Week:** The rotation of the stomach is successfully completed.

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
