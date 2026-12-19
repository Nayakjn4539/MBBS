---
status: pending
tags: []
subject: Anesthesia
topic: Airway Management
up: 16
---

# Bag-Valve-Mask Ventilation

# Bag-Valve-Mask (BVM) Ventilation

Bag-Valve-Mask ventilation is the most fundamental and critical skill in airway management. Commonly referred to as the AMBU bag (Artificial Manual Breathing Unit), it is used to provide positive-pressure ventilation to a patient who is not breathing or is breathing inadequately, serving as a vital bridge until a definitive airway (like an endotracheal tube) is secured. 

### Equipment Capacities
Selecting the appropriate bag size is crucial to prevent barotrauma while ensuring adequate tidal volume. The bag capacity must always exceed the patient's required tidal volume:
*   **Neonates:** 250 mL
*   **Children (up to 3 years):** 500 mL
*   **Older Children (> 3 years):** 1000 mL
*   **Adults:** 1200 mL to 2000 mL

### Core Components
The BVM system consists of several integrated parts that work together to safely deliver oxygen:
1.  **Self-Inflating Bag:** Made of rubber or silicone; automatically expands after being squeezed.
2.  **Non-Rebreathing Patient Valve:** Directs fresh gas to the patient during compression and vents exhaled carbon dioxide into the atmosphere, preventing rebreathing.
3.  **Intake Valve:** Allows the bag to rapidly refill with oxygen and room air when released.
4.  **Oxygen Inlet & Reservoir:** Connecting high-flow oxygen (e.g., 15 L/min) to the inlet and adding a reservoir bag/tube allows the device to deliver up to 100% fraction of inspired oxygen (FiO2). 

### Mechanism of Action
*   **Inspiration (Squeezing the bag):** The intake valve firmly closes. The positive pressure forces the non-rebreathing patient valve open, driving the oxygen-rich gas directly into the patient's lungs.
*   **Expiration (Releasing the bag):** The bag recoils to its original shape. The non-rebreathing valve snaps shut, forcing the patient's exhaled gas out through the expiratory port into the atmosphere. Simultaneously, the intake valve opens, pulling in fresh oxygen from the reservoir to refill the bag for the next breath.

### Technique of Bag-Mask Ventilation

**1. Patient Positioning**
Achieving the **Sniffing Position** (or "morning air" position) is essential. This involves flexion of the lower cervical spine and extension of the atlanto-occipital joint. This aligns the oral, pharyngeal, and laryngeal axes into a straight line, lifting the tongue away from the posterior pharyngeal wall. *Note: For obese patients, the "Ramp position" (elevating the shoulders and head) is highly recommended to align the external ear with the sternal notch.*

**2. The One-Handed "C-E" Grip**
*   **The "C":** Using the left hand, the thumb and index finger form a "C" shape applying downward pressure on the mask body to create an airtight seal against the face.
*   **The "E":** The middle, ring, and little fingers form an "E" shape, hooking underneath the bony angle of the mandible. These fingers lift the jaw upward and forward (jaw thrust) into the mask. 
*   **Crucial Rule:** Fingers must rest strictly on the *bony mandible*, not the soft submandibular tissues. Compressing the soft tissue will physically push the tongue backward, worsening the airway obstruction.
*   **Ventilation:** The right hand smoothly squeezes the bag, observing for chest rise. 
*   **Pressure Limit:** Peak inspiratory pressure should strictly be kept **below 20 cm H2O**. *Explanation:* Pressures exceeding 20 cm H2O will overcome the lower esophageal sphincter pressure, forcing air into the stomach (gastric insufflation) and drastically increasing the risk of aspiration.

**3. The Two-Handed Technique**
If one-handed ventilation is failing, immediately upgrade to the two-handed technique. The provider uses both hands to form bilateral "C-E" grips, maximizing the jaw thrust and mask seal, while a second assistant squeezes the bag.

**4. Airway Adjuncts**
If the airway remains obstructed by the relaxed tongue, insert an **Oropharyngeal Airway (Guedel)** or **Nasopharyngeal Airway**. These devices create a physical stenting conduit, displacing the tongue anteriorly. *Explanation:* Avoid nasal airways in patients with basilar skull fractures (risk of intracranial placement) or severe coagulopathy (risk of uncontrollable epistaxis).

### Predictors of Difficult Mask Ventilation

Use the mnemonic **OBESE** to quickly identify patients who will be difficult to ventilate with a BVM:

*   **O - Obese / OSA:** High body mass index (>30 kg/m2) and Obstructive Sleep Apnea indicate redundant pharyngeal soft tissue that collapses easily.
*   **B - Bearded:** Facial hair prevents an airtight seal between the mask and the skin.
*   **E - Elderly:** Age > 55 years usually brings loss of tissue elasticity and muscle tone.
*   **S - Snorer:** A history of snoring implies baseline poor pharyngeal tone and high airway resistance.
*   **E - Edentulous (No teeth):** The lack of teeth causes the cheeks to cave inward, making it nearly impossible to conform the mask to the face. *Solution:* Leave dentures in place during BVM ventilation to maintain facial structure, or heavily pack the cheeks with gauze.

### Signs of Inadequate Ventilation
If BVM ventilation is ineffective, you will notice:
*   No visible chest rise or breath sounds.
*   Paradoxical chest movement (chest falls while abdomen rises due to complete airway obstruction).
*   No mist/condensation forming inside the clear mask.
*   Flatline or absent End-Tidal CO2 (ETCO2) tracing on the capnograph.
*   Decreasing oxygen saturation (SpO2) and cyanosis.
*   Gurgling sounds in the epigastrium (indicating gastric insufflation instead of lung ventilation).

### Advantages and Disadvantages of BVM Ventilation

| Category | Clinical Details |
| --- | --- |
| **Advantages** | <ul><li>**Immediate & Lifesaving:** Requires minimal setup; highly portable for transport and emergencies.</li><li>**High Oxygen Delivery:** Can deliver up to 100% FiO2 if connected to an adequate oxygen source and reservoir bag.</li><li>**Feedback:** Provides the operator with a tactile "feel" of lung compliance and airway resistance.</li></ul> |
| **Disadvantages & Complications** | <ul><li>**Aspiration Risk:** Unprotected airway; high risk of gastric distension leading to vomiting and aspiration.</li><li>**Fatiguing:** Maintaining an airtight seal and jaw thrust simultaneously is physically exhausting for the operator.</li><li>**Nerve Injury:** Prolonged, forceful mask pressure can cause ischemic injury to the facial or trigeminal nerve branches.</li><li>**Corneal Abrasion:** The mask or the operator's fingers can easily abrade the eyes. *Prevention:* Tape the eyes shut as soon as possible.</li><li>**Environmental Pollution:** Vents exhaled patient gases directly into the room, creating an infection hazard and operating room pollution.</li></ul> |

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
