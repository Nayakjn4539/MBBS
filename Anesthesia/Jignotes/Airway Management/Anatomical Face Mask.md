---
status: pending
tags: []
subject: Anesthesia
topic: Airway Management
up: 15
---

# Anatomical Face Mask

# Anatomical Face Mask in Airway Management

## Overview and Purpose
The anatomical face mask is a fundamental piece of airway equipment designed to facilitate the delivery of oxygen or anesthetic gases from a breathing system directly to a patient by creating an airtight seal with the patient's face. It is primarily utilized for pre-oxygenation, initiating positive-pressure ventilation before intubation, and acting as a vital bridge until a more definitive airway (such as an endotracheal tube) is successfully secured.

## Structural Design and Components
Modern anatomical face masks are specifically contoured to conform to a variety of facial features, ensuring an airtight seal while minimizing patient discomfort.
*   **Body:** Usually transparent (clear plastic) to allow immediate observation of exhaled humidified gas (condensation or mist) and early recognition of vomitus or secretions.
*   **Rim/Cuff:** The bottom of the mask features an air-filled or contoured cushion cuff that provides a soft sealing effect against the face.
*   **Orifice:** A standard 22-mm connector orifice attaches directly to the breathing circuit, usually via a right-angle connector.
*   **Retaining Hooks:** Prongs surrounding the orifice that allow attachment to a head strap, avoiding the need for continuous manual holding during longer cases.
*   **Pediatric Variations:** Specially designed masks, such as the Rendell-Baker-Soucek mask, feature a shallow body specifically crafted to minimize apparatus dead space in infants and children.

## Techniques for Mask Ventilation
Securing a perfect seal while maintaining an open airway requires precise hand positioning and airway maneuvers. The classic *Triple Manoeuvre* consists of head tilt (to prevent the tongue falling back), chin lift, and jaw thrust (utilizing the sliding component of the temporomandibular joint).

### 1. One-Handed Technique (The C-E Grip)
*   **C-Grip (Seal):** Downward pressure is exerted on the mask body by the left thumb and index finger, creating a "C" shape around the mask connector.
*   **E-Grip (Airway Patency):** The middle, ring, and little fingers form an "E" shape on the bony ridge of the mandible to facilitate extension of the atlantooccipital joint and provide a jaw thrust.
*   **Crucial Clinical Pearl:** Finger pressure must *always* be placed on the bony mandible, never on the submandibular soft tissues. Soft tissue compression will push the tongue upward and actively obstruct the airway.

### 2. Two-Handed Technique
This technique is utilized during difficult mask ventilation when a single hand cannot achieve an adequate seal or sufficient jaw thrust.
*   Both thumbs and index fingers hold the mask down securely.
*   The remaining fingertips or knuckles of both hands are placed behind the angle of the mandible to displace the jaw forcefully forward.
*   Because both hands of the airway manager are occupied, an assistant must squeeze the reservoir bag, or the anesthesia machine's mechanical ventilator must be utilized.

## Predictors of Difficult Mask Ventilation
Identifying patients who will be difficult to ventilate before inducing anesthesia is a critical safety measure. 

*Mnemonic for Difficult Mask Ventilation:* **OBESE**
*   **O** - **Obesity** (Body Mass Index > 30 kg/m2)
*   **B** - **Bearded** (Facial hair prevents an adequate airtight seal on the face)
*   **E** - **Elderly** (Age > 55 years, often due to loss of tissue elasticity)
*   **S** - **Snorer** (History of obstructive sleep apnea implies a high risk of airway collapse)
*   **E** - **Edentulous** (Lack of teeth causes cheeks to cave in, destroying the mask seal)

*Note on Edentulous Patients:* If a patient's dentures are well-adhered, leaving them in place or using an oropharyngeal airway can drastically improve the structural integrity of the cheeks and the face mask seal.

## Complications and Disadvantages
While essential, face mask ventilation has several inherent limitations and risks compared to definitive airways. Improper technique leading to air leaks is often signaled by the continued deflation of the anesthesia reservoir bag even when the APL valve is closed.

| Complication Category | Clinical Details & Explanations |
| --- | --- |
| **Gastrointestinal** | <ul><li>**Gastric Insufflation:** Air leaking into the esophagus can cause significant stomach distension.</li><li>**Aspiration Risk:** Increased intragastric pressure (> 28 cm H2O) makes the patient highly vulnerable to regurgitation and aspiration.</li><li>**Prevention:** Peak inspiratory pressure should always be maintained below 20 cm H2O to avoid stomach inflation.</li></ul> |
| **Neurological** | <ul><li>**Nerve Compression:** Prolonged downward pressure or tight head straps can cause pressure injuries to branches of the trigeminal or facial nerves (e.g., infraorbital nerve).</li><li>**Prevention:** Regularly reposition the mask and straps during extended use.</li></ul> |
| **Ophthalmic** | <ul><li>**Corneal Abrasions:** Accidental contact from the mask rim, provider fingers, or escaped anesthetic gases.</li><li>**Prevention:** Eyes must be taped shut securely as soon as possible after induction.</li></ul> |
| **Physiological** | <ul><li>**Increased Dead Space:** Apparatus dead space is significantly increased compared to an endotracheal tube.</li><li>**Operator Fatigue:** Providing a tight seal and adequate jaw thrust manually for long periods is physically exhausting.</li></ul> |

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
