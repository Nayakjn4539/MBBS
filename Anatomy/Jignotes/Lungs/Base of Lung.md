---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 499
---

# Base of Lung

### Base of the Lung (Diaphragmatic Surface)

**Gross Morphology and Orientation**
*   **Shape:** The base of the lung is broad, semilunar, and deeply concave. 
*   **Position:** It forms the inferior surface (diaphragmatic surface) of each lung and rests directly upon the convex domes of the [[diaphragm]]. 
*   **Adaptation:** The concavity of the base adapts perfectly to the upward convexity of the diaphragm. Because the right dome of the diaphragm sits higher than the left (due to the underlying right lobe of the liver), the base of the right lung is significantly more concave and sits at a slightly higher level than the base of the left lung.
*   **Borders:** The base is bounded by the thin, sharp *inferior border* of the lung, which projects downward into the costodiaphragmatic recess of the pleural cavity during inspiration.

---

### Anatomical Relations

The base of each lung is separated from the abdominal viscera entirely by the diaphragm. However, the organs lying immediately inferior to the diaphragm differ between the right and left sides.

| Feature | Right Lung Base | Left Lung Base |
| :--- | :--- | :--- |
| **Separating Structure** | Right dome of the diaphragm | Left dome of the diaphragm |
| **Underlying Viscera** | Right lobe of the [[liver]] | 1. Left lobe of the liver<br>2. Fundus of the [[stomach]]<br>3. [[spleen]] |
| **Shape/Concavity** | Deeper concavity (pushed up by the bulk of the right liver lobe) | Shallower concavity |

**Mnemonic for Left Lung Base Relations:**
To remember the abdominal organs related to the base of the left lung, use the mnemonic **LSS** (Left Sided Structures):
*   **L**iver (Left lobe)
*   **S**tomach (Fundus)
*   **S**pleen

---

### Clinical Anatomy

*   **Respiratory Excursion:** During quiet respiration, the base of the lung descends approximately 1-2 ribs. During deep, forced inspiration, the sharp inferior margin of the lung base expands extensively into the costodiaphragmatic recess to maximize lung volume.
*   **Referred Pathology:** Because the lung bases sit directly on the diaphragm, abdominal pathologies (such as a subphrenic abscess, hepatomegaly, or a ruptured spleen) can cause localized irritation to the diaphragmatic pleura. This can present clinically with referred pain to the shoulder tip (via the phrenic nerve, C3-C5) or secondary basal lung atelectasis/pleural effusion.
*   **Auscultation:** The base of the lungs can be auscultated posteriorly at the level of the 10th thoracic vertebra (T10). Diminished breath sounds at the bases often indicate fluid accumulation (pleural effusion) or consolidation.

> [!warning] Diagram Alert
> illustration showing the inferior diaphragmatic surface of the right and left lungs with their respective abdominal visceral relations separated by the diaphragm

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
