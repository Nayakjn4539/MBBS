---
status: pending
tags: []
subject: Physiology
topic: Alveolar Ventilation And Gas Exchange In Lungs
up: 540
---

# Anatomical Dead Space

The anatomical dead space is the volume of air located within the conducting airways of the [[Examination of the Newborn#Respiratory System|respiratory system]] (from the nose and nostrils down to the terminal bronchioles) that does not participate in gas exchange. Because these regions are devoid of [[alveoli]], the air held here is completely unavailable for exchanging oxygen and carbon dioxide with the pulmonary capillary blood.

### Normal Values and Clinical Estimation
*   In a healthy adult man, the normal volume of the anatomical dead space is approximately **150 mL**. 
*   **Easy to Remember Rule:** The volume of the anatomical dead space in milliliters is roughly equivalent to the individual's ideal body weight in pounds (e.g., a 150 lb person has an anatomical dead space of ~150 mL).
*   The volume of anatomical dead space increases slightly with advancing age.

### Physiological Significance
The presence of anatomical dead space dictates that a portion of every breath is "wasted" as it simply fills the conducting airways.
*   During a normal resting tidal volume of 500 mL, only the last 350 mL of inspired air reaches the alveoli and contributes to [[alveolar ventilation]].
*   The first 150 mL remains in the anatomical dead space.
*   During expiration, the very first 150 mL of air expelled from the body originates from this dead space. Consequently, this initial expired air has the exact chemical composition of inspired room air (i.e., it contains full oxygen and zero carbon dioxide).
*   Because of the dead space, rapid shallow breathing produces much less alveolar ventilation than slow deep breathing, even if the total respiratory minute volume is identical.

### Measurement: Fowler's Method 
The volume of the anatomical dead space is measured clinically and experimentally using Fowler's method, which relies on the single-breath nitrogen technique. 

**Procedure:**
1.  From a normal mid-inspiration, the subject takes a deep breath of 100% pure oxygen, which completely fills the entire dead space with pure oxygen.
2.  The subject then exhales slowly and steadily to the maximum (down to residual volume) while the nitrogen concentration of the expired air is continuously recorded using a rapid nitrogen meter.

**Phases of the Single-Breath Expiration:**
*   **Phase I:** The initial gas exhaled comes entirely from the anatomical dead space. Since this space was just filled with pure oxygen, the nitrogen concentration is 0%.
*   **Phase II:** As exhalation continues, alveolar air begins to reach the meter and mixes with the dead space air. The nitrogen concentration rises rapidly.
*   **Phase III:** All dead space air has been successfully washed out of the airways. Only pure alveolar gas is being expired, which creates a plateau in the nitrogen concentration.

> [!warning] Diagram Alert
> Graph of the Single-breath nitrogen curve plotting the percentage of nitrogen concentration against the volume of expired air, clearly delineating Phase I, II, III, and IV, and marking the anatomical dead space boundary

### Anatomical vs. Physiological Dead Space
It is crucial to distinguish between anatomical dead space and [[physiological dead space]] (total wasted ventilation). 

| Concept | Definition |
| :--- | :--- |
| **Anatomical Dead Space** | The fixed volume of the respiratory system exclusive of the alveoli and gas exchange areas (conducting airways). |
| **Alveolar Dead Space** | Volume of air reaching alveoli that are nonfunctional or only partially functional due to absent or poor pulmonary blood flow. |
| **Physiological Dead Space** | The total volume of gas that does not equilibrate with blood. **Formula:** Anatomical dead space + Alveolar dead space. |

*   **In Healthy Individuals:** All alveoli are well-perfused, meaning the alveolar dead space is effectively zero. Therefore, anatomical dead space is nearly equal to physiological dead space.
*   **In Disease States:** In conditions altering the [[ventilation-perfusion ratio]] (e.g., poor capillary perfusion), many alveoli become nonfunctional. The physiological dead space can drastically increase, becoming up to 10 times larger than the anatomical dead space (reaching 1 to 2 liters).

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
