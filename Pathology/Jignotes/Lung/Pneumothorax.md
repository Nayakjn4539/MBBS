---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 548
---

# Pneumothorax

**Definition:** 
Pneumothorax refers to the abnormal accumulation of air within the pleural space.

#### Types and Pathogenesis

**1. Spontaneous Pneumothorax**
*   **Etiology:** Most commonly caused by the rupture of an emphysematous bleb or the rupture of [[alveoli]] directly into the subpleural interstitial tissue.
*   **Associations:** It is classically associated with paraseptal emphysema (also known as distal acinar emphysema), a condition where the distal acini are affected while central acini are spared. 
*   **Demographics:** Typically seen in young adults.
*   **Mechanism & Clinical Features:** 
    *   The leak of air results in the collapse of a portion of the lung.
    *   *Tracheal Shift:* The [[trachea]] characteristically shifts **towards** the side of the lung collapse.

**2. Tension Pneumothorax**
*   **Etiology:** Arises secondary to a penetrating chest wall injury.
*   **Mechanism & Clinical Features:** 
    *   The injury creates a one-way valve effect where air enters the pleural space but cannot exit.
    *   *Tracheal Shift:* The massive buildup of intrathoracic pressure pushes the trachea **opposite** to the side of the injury.
*   **Management:** This condition is a critical medical emergency that must be treated rapidly with the insertion of a chest tube.

**3. Iatrogenic Pneumothorax**
*   **Etiology:** Can occur as a procedural complication in a clinical setting.
*   **Examples:** It is a known complication of diagnostic or therapeutic thoracentesis and carries a comparatively higher risk during a blind pleural biopsy.

> [!warning] Diagram Alert
> visual comparison of spontaneous vs tension pneumothorax showing pleural air accumulation and the resulting direction of tracheal deviation

### Comparative Summary

| Feature | Spontaneous Pneumothorax | Tension Pneumothorax |
| :--- | :--- | :--- |
| **Common Cause** | Rupture of an emphysematous bleb | Penetrating chest wall injury |
| **Air Flow Mechanism** | Air leaks from lung parenchyma into the pleural cavity | Air enters the pleural space from the outside but cannot exit |
| **Tracheal Deviation** | Shifts **towards** the side of collapse | Shifts **opposite** to the side of injury |
| **Clinical Urgency** | Variable | Medical emergency requiring a chest tube |

*Mnemonic to remember Tracheal Shift:*
**S**pontaneous = **S**ame side (trachea shifts to the side of the collapse).
**T**ension = **T**urns away (trachea shifts opposite to the side of the injury).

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
