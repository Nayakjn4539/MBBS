---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 639
---

# Coronary Ligament

The **coronary ligament** is a major peritoneal reflection located in the abdominal cavity. It serves as a vital suspensory structure for the liver, anchoring it to the undersurface of the diaphragm. 

#### Embryological Origin
*   The coronary ligament is a direct developmental derivative of the ventral mesogastrium.

#### Anatomical Structure and Attachments
The coronary ligament connects the [[liver]] to the [[diaphragm]] and is formed by the reflection of the peritoneum from the diaphragmatic undersurface onto the liver surface. It consists of two distinct layers:
1.  **Superior (anterior) layer of the coronary ligament:** Formed by the reflection of the peritoneum from the diaphragm to the superior surface of the liver.
2.  **Inferior (posterior) layer of the coronary ligament:** Formed by the reflection of the peritoneum from the diaphragm to the posterior surface of the liver.

#### Clinical and Anatomical Significance
*   **The Bare Area:** The space situated between the superior and inferior layers of the coronary ligament is known as the bare area of the liver. This specific region is completely devoid of visceral peritoneum and is in direct contact with the diaphragm.
*   **Formation of Triangular Ligaments:** At the far right and left extremities of the liver, the superior and inferior layers of the coronary ligament converge and fuse to form the **right triangular ligament** and **left triangular ligament**, respectively. 

> [!warning] Diagram Alert
> Posterior and superior view of the liver showing the peritoneal reflections, the superior and inferior layers of the coronary ligament enclosing the bare area, and their lateral convergence into the triangular ligaments

#### Derivatives of the Ventral Mesogastrium
To understand the anatomical context of the coronary ligament, it is helpful to review all the structures derived from the same embryonic origin.

| Embryological Source | Adult Anatomical Derivatives | Function / Connection |
| :--- | :--- | :--- |
| **Ventral Mesogastrium** | Coronary ligament | Connects liver to diaphragm |
| | Falciform ligament | Connects liver to anterior abdominal wall |
| | Triangular ligaments (Right & Left) | Connects liver to diaphragm |
| | Lesser omentum | Connects lesser curvature of stomach/proximal duodenum to liver |

> **Mnemonic for Ventral Mesogastrium Derivatives:**
> **F**at **C**ows **T**ake **L**eaves
> *   **F**alciform ligament
> *   **C**oronary ligament
> *   **T**riangular ligaments
> *   **L**esser omentum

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
