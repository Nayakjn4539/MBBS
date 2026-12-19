---
status: pending
tags: []
subject: Physiology
topic: Artificial Ventilation And Cardiopulmonary Resuscitation
up: 596
---

# External Cardiac Massage

### External Cardiac Massage in [[Cardiopulmonary Resuscitation]]

#### Pre-Requisite Evaluation
*   Always begin by palpating the carotid pulse for a minimum of 10 seconds to guarantee that slow, irregular, or extremely weak pulses are not missed.
*   If the carotid pulse is completely absent, immediately initiate external cardiac massage.

#### Patient and Rescuer Positioning
*   **Patient:** The patient must be placed on a firm, flat surface. If the patient is in bed, securely place a hard board underneath them before beginning.
*   **Rescuer:** The rescuer must position their shoulders vertically directly above the subject's chest to utilize upper body weight for effective thrusts.

#### Technique and Execution
*   **Hand Placement:** Position the hands approximately 3 cm above the xiphoid process and slightly to the left.
*   **Contact Point:** Apply pressure strictly using the heel of the hand, ensuring that the fingers are kept completely off the chest wall.
*   **Compression Depth:** Forcefully compress the sternum 4 to 5 cm straight down toward the spine.
*   **Compression Rate:** Maintain a steady and continuous rate of 80 to 100 compressions per minute.
*   **Compression-Ventilation Ratio:** Coordinate with the individual managing the airway to maintain a compression-ventilation ratio of 5:1.

#### Monitoring and Safety
*   The rescuer responsible for airway management must periodically palpate the carotid pulse to assess the mechanical adequacy and effectiveness of the compressions.
*   *Clinical Caution:* External cardiac massage must only be performed by trained experts. Improper or untrained execution renders the procedure ineffective and creates a high risk for [[Thoracic injury#Rib Fractures|rib fractures]].

> [!warning] Diagram Alert
> rescuer positioning and proper hand placement over the lower sternum for external cardiac massage

#### Quick Reference Guide: Massage Parameters

| Parameter | Guideline |
| :--- | :--- |
| **Verification** | Check carotid pulse for ≥ 10 seconds. |
| **Location** | ~3 cm above the xiphoid process, slightly to the left. |
| **Depth** | 4-5 cm downward compression of the sternum. |
| **Rate** | 80-100 compressions per minute. |
| **Ratio** | 5:1 (Compressions : Ventilations). |

#### Mnemonic for External Cardiac Massage Parameters
***"3-4-5, 80 to 100 Alive!"***
*   **3** cm above the xiphoid process
*   **4 to 5** cm of compression depth
*   **80 to 100** compressions per minute to keep them alive!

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
