---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1529
---

# Holger-Nielsen

### Holger-Nielsen Method (Back Pressure-Arm Lift Method)

**Overview**
The Holger-Nielsen method is a manual technique for artificial ventilation (or [[artificial respiration]]) used to restore breathing in a non-responsive patient. This technique relies on manual manipulation of the thorax to alter intrathoracic pressure, forcing air into and out of the [[Anantomical development of lungs|lungs]].

**Indications**
* Used as a manual method of basic life support when mechanical ventilators are unavailable.
* Highly associated with historical resuscitation protocols for [[drowning]] victims, particularly when mouth-to-mouth or mouth-to-nose resuscitation is contraindicated, impeded, or impossible.

**Patient and Rescuer Positioning**
* **Patient:** The subject must be placed in a prone position (face down). Abduct the arms at the shoulders and flex the elbows, keeping the arms folded in front of the head. The head is turned to one side and rests on the hands to ensure an open airway.
* **Rescuer:** The rescuer kneels down near the head of the patient, with one knee positioned near the patient's arm to maintain stability and leverage.

> [!warning] Diagram Alert
> rescuer performing the arm lift and back pressure phases of the holger nielsen method on a prone patient

**Step-by-Step Procedure**
The complete cycle alternates between forced inspiration and forced expiration, performed continuously.

1. **Inspiration Phase (Arm Lift):**
   * The rescuer straightens their posture and lifts the subject's arms upward and backward until resistance is felt. 
   * **Mechanism:** Lifting the arms pulls on the chest muscles, which expands the thorax. This expansion significantly decreases intrathoracic pressure, drawing air into the lungs to produce inspiration.
   * Gently drop the patient's arms back to the ground.
2. **Expiration Phase (Back Pressure):**
   * The rescuer places their hands, with fingers spread apart, flat on the back of the subject (targeting the mid-axillary space).
   * The rescuer leans forward to apply a firm, slight compression downward onto the patient's back for about 2 to 3 seconds.
   * **Mechanism:** The applied pressure physically compresses the chest cavity, increasing intrathoracic pressure and forcing air out of the lungs to produce expiration.
3. **Cycle Rate:**
   * The entire sequence is repeated in a steady, rhythmic manner at a rate of **10 to 12 times per minute**. 

### Summary of Respiratory Phases

| Phase | Rescuer Action | Physiological Effect | Result |
| :--- | :--- | :--- | :--- |
| **Inspiration** | Lifts the patient's arms upward and backward | Expands the thorax and lowers intrathoracic pressure | Air is drawn into the lungs |
| **Expiration** | Applies downward pressure to the back in the mid-axillary space | Compresses the chest wall and increases intrathoracic pressure | Air is forced out of the lungs |

**Mnemonic for the Holger-Nielsen Method**
To easily remember the sequence of this manual ventilation technique, use the mnemonic **PALB**:
* **P** - **Prone position** (patient rests face down with head on folded hands).
* **A** - **A**rms lifted (expands the thorax for inspiration).
* **L** - **L**ower the arms (prepare for expiration).
* **B** - **B**ack pressure applied (compresses the lungs for expiration).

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
