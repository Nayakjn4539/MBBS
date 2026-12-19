---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 456
---

# Anterior Mediastinum

The anterior mediastinum is a subdivision of the [[inferior mediastinum]] situated in the thoracic cavity. It is a very narrow, approximately triangular space located directly in front of the [[fibrous pericardium]] and behind the [[sternum]].

#### Anatomical Position and Features
*   It is primarily located on the left side, where the point of reflection between the left costal and mediastinal parts of the parietal pleura diverges from the median plane.
*   The space is wider inferiorly and becomes progressively narrower superiorly.
*   It may be completely absent above the level of the fourth costal cartilage if the left and right parietal pleural layers meet and directly appose each other.
*   The space is overlapped by the thin anterior borders of both lungs.

> [!warning] Diagram Alert
> sagittal section of the thoracic cavity showing the subdivisions of the mediastinum with the anterior mediastinum highlighted

#### Boundaries
The exact boundaries enclosing this space are defined as follows:

| Boundary | Anatomical Structure(s) |
| :--- | :--- |
| **Anterior** | body of sternum, left transversus thoracis muscle, fifth to seventh left costal cartilages, and intervening intercostal muscles. |
| **Posterior** | fibrous pericardium. |
| **Superior** | Imaginary horizontal plane passing through the sternal angle anteriorly to the lower border of the T4 thoracic vertebra posteriorly. |
| **Inferior** | Superior surface of the respiratory diaphragm. |
| **Lateral** | Right and left mediastinal parietal pleura. |

#### Contents
Though narrow, the anterior mediastinum contains several important anatomical structures.

*   **Connective Tissue:** loose areolar tissue.
*   **Lymphatics:** parasternal lymph nodes (usually three or four in number) and lymphatic vessels draining from the [[liver]].
*   **Glandular Structures:** Lower portion of the [[thymus]] in children, which is replaced by thymic remnants or fatty replacement in adults.
*   **Ligaments:** Superior and inferior sternopericardial ligaments.
*   **Vasculature:** Mediastinal branches of the [[internal thoracic artery]].

*Mnemonic to remember the contents of the Anterior Mediastinum:* **T**homas **L**oves **A**reolar **S**pace **M**ostly
*   **T** - Thymus (or thymic remnants)
*   **L** - [[Lymph nodes]] (parasternal) & Lymphatic vessels
*   **A** - Areolar tissue (loose)
*   **S** - Sternopericardial ligaments
*   **M** - Mediastinal branches of the internal thoracic artery

#### Clinical Significance
*   Because there is very little loose connective tissue between the mobile organs of the [[mediastinum]], spaces like the anterior mediastinum can be readily dilated by inflammatory fluids, accumulations, or neoplasms.
*   Pathologies such as tumors or fluid projecting into the dead spaces of the mediastinum can cause compression of adjacent vital structures, potentially leading to mediastinal syndrome.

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
