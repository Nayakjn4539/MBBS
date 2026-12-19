---
status: pending
tags: []
subject: Physiology
topic: Mechanics Of Breathing
up: 529
---

# Muscles of Expiration

### Physiology of Expiration

Expiration (exhalation) is the phase of the respiratory cycle during which air is expelled from the [[Anantomical development of lungs|lungs]]. The mechanical requirements and the muscles involved depend entirely on whether the breathing is quiet (at rest) or forced (active).

#### Passive Expiration (Quiet Breathing)
During normal, quiet breathing (eupnea), expiration is a completely **passive process** and does not require active muscle contraction. 
*   It is driven by the elastic recoil of the lungs and the chest wall.
*   As the inspiratory muscles (primarily the diaphragm and external intercostal muscles) relax, the thoracic cavity returns to its resting volume.
*   This decrease in thoracic volume increases the [[alveolar pressure]] (or intrapulmonary pressure) above atmospheric pressure, thereby pushing air out of the respiratory tract.

#### Active Expiration (Forced Breathing)
Expiration becomes an **active process** when increased [[alveolar ventilation]] is required (e.g., during exercise, vocalization, coughing, or sneezing) or when [[airway resistance]] is abnormally high (e.g., in [[bronchial asthma]], chronic obstructive pulmonary disease, or [[emphysema]]). Active expiration requires the forceful contraction of specific muscles of expiration to rapidly and significantly decrease the volume of the thoracic cavity.

---

### Primary Muscles of Expiration

The muscles of forced expiration work to decrease the intrathoracic volume by either pulling the rib cage downward or pushing the diaphragm upward.

#### 1. Muscles of the Abdominal Wall
The abdominal muscles are the most important and powerful muscles of exhalation. They include:
*   Rectus abdominis
*   Internal oblique
*   External oblique
*   Transversus abdominis

**Mechanism of Action:** 
When these muscles contract simultaneously, they strongly compress the abdominal contents, rapidly increasing intra-abdominal pressure. This increased pressure forcefully pushes the relaxed diaphragm upward into the thoracic cavity, decreasing the vertical dimension of the thorax and rapidly expelling air. Additionally, they assist in pulling the lower ribs downward.

#### 2. Internal Intercostal Muscles
*   **Anatomy:** These muscles run obliquely downward and backward from rib to rib, in the opposite direction of the external intercostal muscles.
*   **Mechanism of Action:** When they contract, they pull the ribs downward and inward. This opposes the action of the external intercostal muscles and decreases both the anteroposterior and transverse diameters of the thoracic cage.

> [!warning] Diagram Alert
> Illustration comparing the thoracic cavity and diaphragm positions during passive expiration versus forced expiration, highlighting the contraction vectors of the abdominal wall muscles and internal intercostals

---

### Summary of Expiratory Muscles

| Muscle Group | Specific Muscles | Action During Expiration | Primary Effect on Thorax |
| :--- | :--- | :--- | :--- |
| **Abdominal Muscles** | Rectus abdominis, Internal oblique, External oblique, Transversus abdominis | Increases intra-abdominal pressure, forces diaphragm upward | Decreases vertical dimension of the thoracic cavity |
| **Intercostal Muscles** | Internal intercostal muscles | Pulls ribs downward and inward | Decreases anteroposterior and transverse dimensions of the thoracic cage |

---

### Mnemonic

To remember the muscles of forced expiration, just remember that when you are **TIRE**d, you have to force yourself to breathe out:
*   **T** - Transversus abdominis
*   **I** - Internal oblique
*   **R** - Rectus abdominis
*   **E** - External oblique
*(Plus the internal intercostal muscles)*

To remember the intercostal muscle functions, use the **Opposites Rule (EX-IN, IN-EX)**:
*   **EX**ternal intercostals = **IN**spiration
*   **IN**ternal intercostals = **EX**piration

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
