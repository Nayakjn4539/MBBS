---
status: pending
tags: []
subject: Surgery
topic: Surgical Instruments
up: 483
---

# instruments of Thyroidectomy

# Thyroidectomy Instruments

The set of instruments required for thyroid surgery ranges from general soft tissue instruments to specialized retractors designed for the anterior neck.

> [!warning] Diagram Alert
> Illustration of a surgical tray setup for thyroidectomy showing Joll's retractor, Langenbeck retractor, and Lahey's forceps

### 1. Retractors

Retractors are critical for maintaining exposure of the [[thyroid gland]] while protecting vital structures like the carotid sheath and strap muscles.

#### A. Joll's Thyroid Retractor
*   **Type:** Self-retaining retractor.
*   **Structure:**
    *   It has two blades with a Fenestrated end.
    *   It possesses a screw mechanism and a ratchet.
*   **Mechanism:** The blades are placed on either side of the wound edges (or strap muscles) and opened. The self-retaining mechanism keeps the surgical field open without the need for an assistant to hold it constantly.
*   **Use:**
    *   To retract the skin flaps and strap muscles to expose the thyroid gland.
    *   **Note:** It is considered obsolete in many modern centers but remains a favorite **exam topic** and is still used in some settings.
    *   **Caution:** Excessive retraction can cause ischemia of the skin edges or compression of the trachea.

#### B. Langenbeck Retractor
*   **Type:** Hand-held retractor.
*   **Structure:** L-shaped blade with a handle. The blade is solid and flat.
*   **Use:**
    *   Used extensively during the dissection of the **upper pole** of the thyroid.
    *   The assistant places the retractor under the sternohyoid muscle (lateral to the upper pole) to display the superior thyroid vascular pedicle.
    *   It provides dynamic retraction, allowing the surgeon to adjust exposure as dissection proceeds deep into the neck.

#### C. Skin Hooks (Cat's Paw)
*   **Structure:** Small, sharp or blunt hooks (single or double prongs).
*   **Use:**
    *   Used during the initial raising of the **subplatysmal flaps**.
    *   They lift the skin edges to allow the surgeon to dissect in the avascular plane between the platysma and the deep cervical fascia.

---

### 2. Grasping and Holding Instruments

#### A. Lahey's Thyroid Traction Forceps
*   **Structure:** A heavy forceps with 3x3 sharp, incurved teeth (prongs) that lock into each other.
*   **Use:**
    *   Specifically designed to grasp the **thyroid gland** tissue firmly.
    *   It provides strong traction to pull the gland medially and anteriorly, facilitating the dissection of the lateral and posterior aspects (crucial for identifying the Recurrent Laryngeal Nerve).
    *   **Precaution:** It is traumatic; therefore, it should only be applied to the part of the thyroid gland that is intended to be resected (nodule/lobe) and not on remnant tissue.

#### B. Allis Tissue Forceps
*   **Use:** Used to hold the margins of the strap muscles or heavy fascia during dissection.

#### C. Babcock Forceps
*   **Use:** Often used to hold delicate structures or the thyroid gland itself if a less traumatic grip than Lahey's is required.

---

### 3. Dissecting Instruments

#### A. Kocher's Thyroid Dissector
*   **Structure:** An instrument with a blunt, slightly curved tip and a hole (eye) at the end.
*   **Use:**
    *   Used for **blunt dissection**.
    *   It acts as a specific tool to separate the thyroid tissue from the fascia and to isolate vessels (like the superior pedicle) before ligation.
    *   The eye allows a ligature (thread) to be passed through it to tie off vessels in continuity (an older technique).

#### B. Peanut Dissector (Pledgelet)
*   **Structure:** A small, tightly rolled ball of gauze held in the tip of a curved artery forceps or a specific holder.
*   **Use:**
    *   Used for gentle **blunt dissection** of the thyroid gland from the surrounding loose areolar tissue and paratracheal fascia.
    *   Helps push the loose tissues away from the capsule without tearing vessels.

#### C. Metzenbaum Scissors
*   **Use:** Fine dissection of tissues, dividing the investing layers of deep cervical fascia, and skeletonizing vessels.

---

### 4. Hemostasis and Energy Devices

The thyroid is a highly vascular organ, making hemostasis paramount to prevent hematoma and airway compromise.

| Instrument | Function in Thyroidectomy |
| :--- | :--- |
| **Mosquito Forceps** | Fine, curved hemostats used to clamp small vessels on the surface of the gland. Essential for precise hemostasis. |
| **Spencer Wells Forceps** | Larger hemostats used for clamping larger vascular pedicles (e.g., Middle Thyroid Vein). |
| **Right Angle Forceps** | Used to pass ligatures around the Superior Thyroid Pedicle or Inferior Thyroid Artery. |
| **Bipolar Cautery** | **Standard of Care:** Used to coagulate small vessels near the Recurrent Laryngeal Nerve (RLN). Preferred over monopolar diathermy to prevent thermal injury to the nerve. |
| **Harmonic Scalpel** / **Ligasure** | Advanced energy devices that seal and cut vessels simultaneously. They reduce operative time and blood loss. |

---

### 5. Specialized Equipment

#### A. Nerve Monitor (Intraoperative Neuromonitoring - IONM)
*   **Structure:** Includes an endotracheal tube with electrodes and a handheld stimulation probe.
*   **Use:**
    *   Used to identify and confirm the functional integrity of the **Recurrent Laryngeal Nerve** and the **External Branch of the Superior Laryngeal Nerve**.
    *   The vagus nerve is stimulated first (positive control) to check latency.

#### B. Romovac Suction Drain
*   **Structure:** A closed-wound suction drainage system.
*   **Use:**
    *   Placed in the thyroid bed after resection.
    *   **Function:** To drain serosanguinous fluid and prevent the accumulation of a hematoma, which could compress the trachea (though it does not prevent arterial hemorrhage).
    *   **Removal:** Usually removed when drainage is minimal (e.g., <20-30ml in 24 hours).

---

### Mnemonic for Thyroidectomy Complications (Relevant to Instrument Use)
**"HOARSE"**
*   **H**aemorrhage (Failure of hemostats/ligatures)
*   **O**edema of Glottis (Trauma during intubation/dissection)
*   **A**irway Obstruction (Hematoma/Tracheomalacia)
*   **R**ecurrent Laryngeal Nerve Injury (Improper use of diathermy/traction)
*   **S**epsis (Wound infection)
*   **E**mbolism (Air embolism from open veins)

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
