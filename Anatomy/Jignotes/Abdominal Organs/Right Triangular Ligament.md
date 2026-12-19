---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 640
---

# Right Triangular Ligament

The right triangular ligament is a short, V-shaped fold of peritoneum situated in the upper right quadrant of the abdominal cavity. It represents a key anatomical landmark and anchoring structure for the [[liver]].

#### Anatomical Location and Formation
*   **Position:** It is located at the extreme right lateral limit of the bare area of the liver.
*   **Formation:** It is formed by the convergence and fusion of the superior and inferior layers of the [[coronary ligament]] at the right extremity of the liver.
*   **Continuity:** As the ligament reflects off the liver and onto the abdominal wall, it becomes continuous with the parietal peritoneum lining the right posterolateral abdominal wall.

#### Attachments
*   **Visceral Attachment:** Attached to the posterior surface of the right lobe of the liver.
*   **Parietal Attachment:** Attached to the inferior surface of the respiratory diaphragm.

#### Embryological Origin
The right triangular ligament is embryologically derived from the ventral mesogastrium (which also gives rise to the lesser omentum, falciform ligament, coronary ligaments, and left triangular ligament). 

#### Surgical and Clinical Importance
*   **Liver Mobilization:** During hepatic surgeries, the division of the right triangular ligament is a critical step. Surgical transection of the right triangular and coronary ligaments allows the surgeon to mobilize and retract the right lobe of the liver anteriorly.
*   **Exposure of Deep Structures:** Once retracted, this maneuver provides vital surgical access to the lateral aspect of the retrohepatic [[inferior vena cava]] located posterior to the liver.

#### Summary Table of the Right Triangular Ligament

| Feature | Anatomical Details |
| :--- | :--- |
| **Structure Type** | V-shaped peritoneal fold |
| **Formation** | Convergence of superior and inferior layers of the coronary ligament |
| **Connection** | Connects the liver to the diaphragm |
| **Embryological Origin** | Ventral mesogastrium |
| **Associated Region** | Right lateral limit of the bare area of the liver |

***

**Mnemonic to remember surgical significance:**
To remember the surgical importance of the Right Triangular Ligament (**RTL**):
*Cut the **RTL** to view the **R**ear of the liver and **T**he **L**arge vein (Inferior Vena Cava).*

> [!warning] Diagram Alert
> posterior surface of the liver showing the bare area, coronary ligaments, and the right triangular ligament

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
