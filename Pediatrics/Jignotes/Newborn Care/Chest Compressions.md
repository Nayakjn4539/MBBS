---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 111
---

# Chest Compressions

### Purpose and Mechanism of Action
In the context of Neonatal Resuscitation, the primary objective of chest compressions is to mechanically pump oxygenated blood to the body's vital organs (the [[heart]], brain, and [[Anantomical development of lungs|lungs]]). 

When a neonate experiences severe [[hypoxia]], the heart rate slows down and myocardial contractility decreases. Chest compressions work by rhythmically compressing the heart against the spine, increasing the intrathoracic pressure and forcing blood into the systemic circulation. Because the newborn heart is typically structurally healthy and [[bradycardia]] is almost always secondary to respiratory failure, compressions are entirely futile unless accompanied by effective [[Positive Pressure Ventilation]] (PPV). 

### Indications for Chest Compressions
*   **Primary Indication:** Chest compressions are indicated if the neonate's heart rate remains **less than 60 beats per minute (bpm)** despite **30 seconds** of effective Positive Pressure Ventilation. 
*   **Airway Security:** It is highly recommended that an endotracheal tube be in situ before or shortly after initiating compressions to ensure effective and continuous ventilation.

### Techniques for Chest Compression
Recent guidelines emphasize a singular preferred technique for delivering compressions in neonates to ensure consistent depth and minimize provider fatigue. 

*   **Two-Thumb Encircling Technique (Preferred):** The rescuer encircles the neonate's torso with both hands. The fingers provide a firm support over the back, while the two thumbs are placed side-by-side to depress the sternum. This method generates higher coronary artery perfusion pressure and provides better control.
*   **Two-Finger Technique:** Historically used when a rescuer was alone or unable to physically encircle the chest, using the index and middle fingers. However, updated guidelines state this is **no longer recommended**.

> [!warning] Diagram Alert
> correct hand placement and positioning for the two-thumb encircling technique during neonatal chest compressions

### Anatomical Site and Depth
*   **Site:** Pressure should be applied to the **lower third of the sternum**. To locate this, slide your fingers along the lower edge of the thoracic cage to find the xiphisternum. The correct compression area is just above it.
*   **Depth:** Compress the chest to a depth of **one-third of the anteroposterior (AP) diameter** of the chest.

**Crucial Precautions:**
*   **Avoid the Xiphoid:** Direct pressure over the xiphoid process can cause severe internal trauma.
*   **Maintain Skin Contact:** Thumbs must remain in contact with the chest wall during both the compression and the release phases. Lifting the thumbs wastes time relocating the correct spot, leads to loss of depth control, and increases the risk of organ trauma.
*   **Full Recoil:** Complete release (recoil) is necessary to allow adequate cardiac filling during diastole.

### Compression-to-Ventilation Ratio and Rate
To coordinate cardiac output with adequate oxygenation, compressions and breaths must be strictly synchronized. 

| Parameter | Guideline Target |
| :--- | :--- |
| **Ratio** | **3:1** (3 compressions followed by 1 breath) |
| **Total Events per Minute** | **120 events** |
| **Compression Rate** | **90 compressions / minute** |
| **Ventilation Rate** | **30 breaths / minute** |
| **Cycle Duration** | 3 compressions over **1.5 seconds**, 1 ventilation over **0.5 seconds** (Total = 2 seconds/cycle) |

> **Easy-to-Remember Mnemonic for Rhythm:**
> Chant out loud to maintain the correct 3:1 rhythm and 120 events/min timing:
> *"One-and-Two-and-Three-and-BREATHE... One-and-Two-and-Three-and-BREATHE..."*
> (Compress on the numbers, ventilate on the word "BREATHE")

### Evaluation and Follow-up Actions
Periodically check the carotid pulsation, femoral pulsation, or an electrocardiogram (ECG) monitor to assess efficacy.

1.  **After 60 seconds** of well-coordinated chest compressions and Positive Pressure Ventilation, pause briefly to check the heart rate.
2.  **If Heart Rate $\ge$ 60 bpm:** Immediately **discontinue** chest compressions. Continue Positive Pressure Ventilation at a rate of 40-60 breaths per minute until the heart rate rises above 100 bpm and the infant establishes spontaneous breathing.
3.  **If Heart Rate < 60 bpm:** Continue chest compressions and Positive Pressure Ventilation. At this stage, advanced [[Breast Feeding#Pharmacological Interventions|pharmacological interventions]] are required. Administer intravenous [[epinephrine]] (preferably via an umbilical venous catheter).

### Potential Complications
Incorrect technique or excessive force can lead to severe structural injuries, including:
*   Broken ribs
*   Lacerations of the liver
*   [[Pneumothorax]]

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
