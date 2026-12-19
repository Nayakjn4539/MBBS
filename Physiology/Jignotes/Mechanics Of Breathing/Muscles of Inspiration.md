---
status: pending
tags: []
subject: Physiology
topic: Mechanics Of Breathing
up: 528
---

# Muscles of Inspiration

### Primary Muscles of Inspiration

The primary muscles of inspiration are responsible for expanding the thoracic cavity and creating the negative intrapulmonary pressure required to draw air into the [[Anantomical development of lungs|lungs]] during quiet, resting breathing.

#### 1. Diaphragm
The diaphragm is the most important and major muscle of respiration, separating the thoracic cavity from the [[Peritoneal Fluid|abdominal cavity]]. 
*   **Mechanism of Action:** When it contracts, the diaphragm moves downward like a piston, forcing the abdominal contents downward and forward. This action significantly increases the vertical dimension of the chest cavity, establishing a pressure difference that brings air into the lungs.
*   **Contribution to Breathing:** It is responsible for approximately 75% of the change in intrathoracic volume during quiet inspiration. 
*   **Range of Motion:** During quiet tidal breathing, it descends approximately 1 cm. During deep, labored breathing or maximum inspiratory effort, it can move as much as 7 to 10 cm.
*   **Innervation:** Bilaterally innervated by the phrenic nerves, which originate from the cervical segments C3, C4, and C5 of the spinal cord.
*   **Clinical Significance:** A transection of the spinal cord above the C3 segment is completely fatal without [[artificial respiration]]. However, a transection below the C5 level leaves the phrenic nerves completely intact, allowing the patient to breathe independently even if other skeletal muscles are paralyzed.

> **Mnemonic:** 
> *â€œ**C3, 4, 5** keeps the diaphragm alive!â€* (Helps recall the spinal nerve roots of the phrenic nerve).

#### 2. External Intercostal Muscles
The external intercostal muscles run obliquely downward and forward from rib to rib.
*   **Mechanism of Action:** When they contract, they pull the lower ribs upward and forward. Because the ribs pivot as if hinged at the back, this movement elevates the rib cage and pushes the sternum outward.
*   **Contribution to Breathing:** This action increases both the anteroposterior diameter and, to a lesser extent, the transverse diameter of the thorax. 
*   **Innervation:** Innervated by the intercostal nerves arising from the thoracic segments of the spinal cord (primarily T1 and T2 for the uppermost).
*   **Clinical Significance:** Isolated paralysis of the external intercostal muscles does not significantly impact resting respiration, as the diaphragm alone is powerful enough to maintain adequate ventilation.

> [!warning] Diagram Alert
> mechanism of action of the diaphragm and external intercostal muscles during inspiration, showing the expansion of the thoracic cage and subsequent pressure changes

---

### Accessory Muscles of Inspiration

The accessory muscles are not utilized during normal, quiet breathing. They are actively recruited during deep, labored breathing, forced inspiration, or in disease states associated with [[Respiratory distress syndrome|respiratory distress]] (such as [[asthma]] or chronic obstructive pulmonary disease).

#### 1. Scalene Muscles
*   **Location & Attachment:** Located in the neck, inserting into the upper two ribs.
*   **Mechanism of Action:** When recruited during deep breathing, they strongly elevate the upper part of the rib cage, further increasing the thoracic volume.

#### 2. Sternocleidomastoid Muscles
*   **Location & Attachment:** Located in the neck, inserting into the upper two ribs and the top of the sternum.
*   **Mechanism of Action:** Contraction lifts the sternum outward and elevates the rib cage. This dramatically contributes to the "pump-handle" effect of the chest wall, aiding forced inspiration.

#### 3. Upper Airway Dilators
While not traditionally classed with the thoracic pump muscles, neuronal firing during inspiration simultaneously causes muscles in the [[pharynx]] and upper airways (like the [[genioglossus muscle]]) to contract. This dilates the upper airway, pulling the tongue forward to prevent obstruction as the negative intrathoracic pressure draws air inward.

---

### Summary Table: Muscles of Inspiration

| Muscle Group | Specific Muscle | Innervation | Primary Action during Inspiration |
| :--- | :--- | :--- | :--- |
| **Primary** | Diaphragm | Phrenic nerves (C3-C5) | Descends to increase vertical dimension of the thoracic cavity. Provides 75% of inspiratory work. |
| **Primary** | External intercostal muscles | Intercostal nerves | Elevates ribs, increasing anteroposterior and transverse diameters. |
| **Accessory** | Scalene muscles | Cervical spinal nerves | Elevates the first two ribs during labored breathing. |
| **Accessory** | Sternocleidomastoid muscles | Accessory nerve (CN XI) & cervical nerves | Lifts sternum outward (pump-handle effect) during deep breathing. |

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
