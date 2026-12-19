---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 512
---

# Fibrous Pericardium

### General Features of the Fibrous Pericardium
The **Fibrous pericardium** is the tough, outermost layer of the fibroserous sac that encloses the heart and the roots of the great vessels. It is situated in the middle mediastinum and acts as a sturdy, protective flask for the heart. 

*   **Internal Lining:** The inner surface of the fibrous pericardium is intimately lined by the parietal layer of the serous pericardium.
*   **Physical Properties:** It is a relatively fixed, inelastic structure that cannot expand easily, which limits the sudden distension of the heart.

### Embryological Development
The fibrous pericardium develops embryologically from the **Septum transversum**. 

### Attachments and Relations
The fibrous pericardium anchors the heart within the thoracic cavity through various ligamentous and fascial attachments. 

| Aspect | Anatomical Attachments and Relations |
| :--- | :--- |
| **Apex** | Blunt and fused with the roots of the great vessels (ascending aorta, pulmonary trunk, superior vena cava) and blends with the pretracheal fascia. |
| **Base** | Broad and inseparably blended with the central tendon of the diaphragm. |
| **Anteriorly** | Connected to the upper and lower ends of the body of the sternum by weak superior and inferior sternopericardial ligaments. |
| **Posteriorly** | Related to the principal bronchi, the esophagus (with its nerve plexus), and the descending thoracic aorta. |

### Contents enclosed by the Fibrous Pericardium
By encasing the middle mediastinum, the fibrous pericardium contains the following critical structures:
1. The heart with its cardiac vessels and nerves.
2. Ascending aorta.
3. Pulmonary trunk.
4. Lower half of the superior vena cava.
5. Terminal part of the inferior vena cava.
6. Terminal parts of the pulmonary veins.

### Innervation
The fibrous pericardium receives its sensory nerve supply directly from the **[[Phrenic nerve]]**.

### Clinical Anatomy
*   **Cardiac tamponade**: Because the fibrous pericardium is composed of dense, inelastic connective tissue, it resists rapid stretching. If there is a rapid accumulation of excess fluid or blood within the pericardial sac (e.g., from stab wounds or ruptured myocardial infarction), the fibrous pericardium cannot expand. This leads to severe compression of the heart, drastically restricting venous return and reducing cardiac output—a life-threatening condition known as cardiac tamponade.

> [!warning] Diagram Alert
> A schematic sagittal section of the thorax showing the fibrous pericardium enclosing the heart, highlighting its superior fusion with the roots of the great vessels and its inferior blending with the central tendon of the diaphragm.

### Mnemonic
To easily remember the major structures sitting directly behind (posterior to) the fibrous pericardium, remember that the heart sleeps in its **BED**:
*   **B**ronchi (principal)
*   **E**sophagus (with its nerve plexus)
*   **D**escending thoracic aorta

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
