---
status: pending
tags: []
subject: Physiology
topic: Respiratory System
up: 527
---

# Respiratory Muscles

### Classification of Respiratory Muscles

Breathing (pulmonary ventilation) relies entirely on the contraction and relaxation of skeletal muscle groups to alter the volume and pressure within the thoracic cavity. These muscles are broadly classified based on their role in the respiratory cycle (inspiration vs. expiration) and whether they are active during quiet, resting breathing or forceful, labored breathing.

> [!warning] Diagram Alert
> Flowchart classifying respiratory muscles into inspiratory (primary and accessory) and expiratory (passive and accessory) groups

### Muscles of Inspiration

Inspiration is an **active process**, meaning it always requires the expenditure of energy and muscle contraction to overcome the elastic recoil of the lungs and chest wall and to lower [[intrapleural pressure]]. 

#### Primary Muscles of Inspiration
These muscles are utilized during normal, quiet breathing (eupnea):

*   **Diaphragm**: 
    *   **Structure & Function:** The major muscle of respiration. It is a dome-shaped muscle with upward convexity that separates the thorax and abdomen. 
    *   **Mechanism:** When it contracts, the abdominal contents are pushed downward and forward, increasing the vertical dimension of the chest cavity. 
    *   **Contribution:** It accounts for **75%** of the change in intrathoracic volume (generating the tidal volume) during quiet inspiration. It descends 1 to 2 cm during normal breathing and up to 7 to 10 cm during deep, forceful inspiration.
    *   **Nerve Supply:** Bilateral phrenic nerves, originating from cervical segments C3, C4, and C5.
    *   *Mnemonic:* **"C3, C4, C5 keeps the diaphragm alive!"**
*   **External intercostal muscles**: 
    *   **Structure & Function:** Muscle fibers run obliquely forward, downward, and medially from rib to rib. 
    *   **Mechanism:** Contraction elevates the lower ribs, pushing the sternum outward. This action increases both the anteroposterior (AP) and lateral diameters of the thorax.
    *   **Nerve Supply:** Intercostal nerves.

#### Accessory Muscles of Inspiration
These muscles do not contract during normal quiet breathing but are recruited vigorously during forced inspiration, such as during exercise, respiratory distress, or in diseases like [[bronchial asthma]].

*   **Scalene muscles**: Elevate the first two ribs, assisting in expanding the upper thoracic volume.
*   **Sternocleidomastoid muscles**: Lift the sternum outward and elevate the rib cage ("pump-handle" effect) to further increase the AP diameter of the thorax.
*   **Alae nasi**: Cause nasal flaring to decrease [[airway resistance]].
*   **Pharyngeal wall muscles**: Muscles like the genioglossus and arytenoid muscles contract to widen the upper airways and prevent collapse during the negative pressure of inspiration.

---

### Muscles of Expiration

#### Primary Muscles of Expiration
Normal, quiet expiration is a **purely passive process**. 
*   **Mechanism:** It occurs due to the natural elastic recoil of the lungs and the chest wall when the inspiratory muscles cease contracting. There are no primary expiratory muscles actively contracting during eupnea.

#### Accessory Muscles of Expiration
Expiration becomes an active process requiring muscle contraction during forceful exhalation, exercise, hyperventilation, or when airway resistance is pathologically increased (e.g., chronic obstructive pulmonary disease).

*   **Abdominal wall muscles**: 
    *   Include the rectus abdominis, internal oblique, external oblique, and transversus abdominis.
    *   **Mechanism:** Contraction sharply increases intra-abdominal pressure, which forces the relaxed diaphragm upward into the thoracic cavity, actively expelling air.
*   **Internal intercostal muscles**: 
    *   **Mechanism:** Their fiber orientation opposes the external intercostals. When they contract, they pull the ribs downward and inward, decreasing the thoracic volume rapidly.

*Mnemonic for Intercostal Muscles:* **EX-IN, IN-EX**
*   **EX**ternal intercostals = **IN**spiration
*   **IN**ternal intercostals = **EX**piration

---

### Summary of Respiratory Muscles

| Phase of Respiration | Muscle Group | Specific Muscles | Innervation |
| :--- | :--- | :--- | :--- |
| **Quiet Inspiration** | Primary | Diaphragm, External intercostal muscles | Phrenic nerve (C3-C5), Intercostal nerves |
| **Forced Inspiration** | Accessory | Scalene muscles, Sternocleidomastoid muscles, Alae nasi | Various cranial and cervical nerves |
| **Quiet Expiration** | Primary | **None** (Passive process via elastic recoil) | N/A |
| **Forced Expiration** | Accessory | Abdominal wall muscles, Internal intercostal muscles | Lower thoracic / Intercostal nerves |

> [!warning] Diagram Alert
> Illustration showing the rib cage and diaphragm during inspiration (ribs elevated, diaphragm flattened) versus expiration (ribs depressed, diaphragm domed)

---

### Clinical Applied Physiology

*   **High Spinal Cord Injury**: Transection of the spinal cord above the C3 segment is rapidly fatal without artificial ventilation because it abolishes the phrenic nerve output to the diaphragm. Transections below C5 leave the phrenic nerves intact, preserving diaphragmatic breathing, even if the intercostal muscles are paralyzed.
*   **Obstructive Sleep Apnea (OSA)**: Loss of tone in the upper airway accessory inspiratory muscles (specifically the genioglossus) during sleep leads to posterior displacement of the tongue, obstructing the airway. 
*   **[[Asthma]] and [[Chronic Bronchitis|COPD]]**: Due to increased airway resistance, these patients heavily rely on accessory muscles. Clinically, this is observed as marked retractions, neck muscle hypertrophy, and active, forced exhalation utilizing the abdominal muscles.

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
