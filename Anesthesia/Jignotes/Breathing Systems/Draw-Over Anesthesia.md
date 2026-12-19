---
status: pending
tags: []
subject: Anesthesia
topic: Breathing Systems
up: 61
---

# Draw-Over Anesthesia

## Core Concept and Mechanism
Draw-over anesthesia is a modern derivative of the historical open-drop anesthesia technique. Unlike conventional anesthesia machines that rely on high-pressure compressed carrier gases to push the anesthetic mixture to the patient, this system depends entirely on the patient's own inspiratory efforts to *draw* ambient air through a vaporization chamber. Because the patient is doing the work of pulling the gas mixture, the circuit must have incredibly low resistance to gas flow. 

These are strictly non-rebreathing circuits. Ambient room air acts as the primary carrier gas, though supplemental oxygen can be added if it is available. As the patient breathes in, air is pulled through a low-resistance vaporizer, picking up the volatile anesthetic agent, and is then delivered to the lungs. 

## System Components and Setup
While beautifully simple, the draw-over system can be modified to provide advanced respiratory support.

*   **Low-Resistance Vaporizer:** The heart of the system. It must allow air to pass with minimal effort from the patient. 
*   **Open-Ended Reservoir Tube:** Used for oxygen supplementation. Typically around 400 mL in volume, it is attached to a T-piece on the upstream side of the vaporizer.
*   **Self-Inflating Bag:** Placed in the circuit to allow the anesthesia provider to deliver intermittent positive-pressure ventilation (IPPV) if the patient becomes apneic. 
*   **Non-Rebreathing Valve:** Ensures that exhaled gases are vented to the atmosphere (or a scavenger) and not rebreathed by the patient. 
*   **Additional Modifiers:** Can be fitted with Continuous Positive Airway Pressure (CPAP) valves, Positive End-Expiratory Pressure (PEEP) valves, and heat and moisture exchangers. An example of a modern, complete draw-over system is the Ohmeda Universal Portable Anesthesia Complete (U-PAC).

## Oxygen Supplementation and Clinical Challenges
A major physiological challenge of draw-over anesthesia is hypoxia. When a patient spontaneously breathes room air mixed with a potent halogenated anesthetic agent, their oxygen saturation (SpO2) will frequently drop below 90%. 

*Explanation:* The addition of anesthetic vapor displaces some of the already low oxygen content in room air. Combined with the mild respiratory depression caused by the anesthetic itself, hypoxemia is virtually guaranteed without intervention.

*Management of Hypoxemia:*
1.  **Supplemental Oxygen:** Administered via the upstream open-ended reservoir tube.
    *   *1 L/min* of oxygen flow achieves a Fraction of Inspired Oxygen (FiO2) of 30% to 40%.
    *   *4 L/min* of oxygen flow achieves an FiO2 of 60% to 80%.
2.  **Ventilatory Support:** Utilizing the self-inflating bag to provide IPPV.

## Advantages and Disadvantages

Here is a breakdown of the clinical utility of draw-over systems:

| Feature Category | Characteristics & Clinical Impact |
| :--- | :--- |
| **Major Advantages** | <ul><li>**Portability and Simplicity:** The absolute greatest advantage. It can be easily transported and set up anywhere.</li><li>**No Compressed Gases Required:** Functions perfectly well on ambient room air, making it invaluable in austere environments or battlefields.</li><li>**Versatility:** Usable with almost any potent volatile agent.</li></ul> |
| **Major Disadvantages** | <ul><li>**Poor Depth Control:** Highly variable inspired gas concentrations make it difficult to control the exact depth of anesthesia compared to modern variable-bypass vaporizers.</li><li>**Environmental Pollution:** Because it is a non-rebreathing system, large volumes of waste gas are vented directly into the operating room, posing an occupational hazard.</li><li>**Mechanical Awkwardness:** The presence of the non-rebreathing valve, PEEP valve, and circuit filters close to the patient's head makes this setup very clumsy for head, neck, and pediatric surgeries. If the head is draped, the non-rebreathing valve is often covered as well.</li></ul> |

*Note on Agents: While usable with almost any agent, Halothane cannot be used with the specific Epstein Mackintosh Oxford (EMO) draw-over device.*

## Quick Memory Aid

To remember the key physiological and mechanical aspects of this system, use the mnemonic **DRAW**:

*   **D**raws ambient air: The patient's inspiratory effort acts as the engine of the circuit.
*   **R**esistance is very low: Mandatory feature to prevent patient fatigue and respiratory failure.
*   **A**ny location: Highly portable, making it the gold standard for battlefields and low-resource settings.
*   **W**ithout compressed gases: Relies on room air, though supplemental oxygen is highly recommended to prevent SpO2 drops.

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
