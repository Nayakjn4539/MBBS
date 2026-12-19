---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1527
---
# Drinkers method

### Drinker's Method of Artificial Ventilation

**Overview**
The Drinker's method, commonly referred to as the **Tank respirator**, is a mechanical method of [[artificial respiration]] or artificial ventilation. It is utilized to assist or stimulate breathing in subjects experiencing respiratory arrest or those unable to breathe adequately on their own. 

> [!warning] Diagram Alert
> a patient positioned inside the Drinker's tank respirator with the head exposed to room air, illustrating the creation of negative pressure around the chest

**Mechanism of Action**
Unlike modern ventilators that force air into the airways, the Drinker's method operates on the physiological principle of external negative pressure. The procedure involves the following steps:
*   **Patient Positioning:** The subject is placed entirely inside an **airtight metal container** (the tank).
*   **Airway Exposure:** The subject's head remains outside of the container, allowing the mouth and nose access to normal atmospheric air.
*   **Pressure Changes:** Negative pressure (a vacuum effect) is rhythmically generated inside the sealed container at regular intervals.
*   **Chest Wall Movement:** The cyclic negative pressure pulls on the chest wall, causing the chest to expand much like normal physiological respiration. 
*   **Air Exchange:** The expansion of the chest decreases the internal [[alveolar pressure]], allowing ambient air to move passively into the [[Anantomical development of lungs|lungs]]. When the negative pressure within the tank is released, the natural elastic recoil of the chest wall and lungs forces the air back out, completing the ventilation cycle.

**Clinical Application**
*   This form of mechanical ventilation acts as a life-saving procedure when spontaneous respiratory activities have ceased (e.g., due to [[drowning]], [[poisoning]], [[suffocation]], or cerebrovascular accidents).
*   It serves as an adjunctive therapy during [[cardiopulmonary resuscitation]] ([[Fertility Indicators|CPR]]) to maintain adequate pulmonary ventilation and [[Etiology and management of respiratory acidosis|arterial blood gas]] levels until spontaneous breathing is restored.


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
