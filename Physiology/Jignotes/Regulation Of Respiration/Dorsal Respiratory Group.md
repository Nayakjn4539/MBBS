---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Respiration
up: 558
---

# Dorsal Respiratory Group

### Dorsal Respiratory Group (DRG)

The dorsal respiratory group (DRG) of neurons is a critical component of the respiratory control center and plays a fundamental role in the generation and control of the basic rhythm of respiration. 

#### Location and Structure
*   **Anatomical Position:** Located bilaterally in the dorsomedial region of the medulla oblongata, extending most of its length.
*   **Primary Nucleus:** Most of the neurons of the DRG are located within the nucleus of the tractus solitarius (NTS), with additional contributing neurons found in the adjacent reticular substance of the medulla. 

#### Afferent Connections (Sensory Input)
The nucleus of the tractus solitarius serves as the primary sensory termination point for both the vagus nerve (Cranial Nerve X) and the [[glossopharyngeal nerve]] (Cranial Nerve IX). These nerves transmit vital sensory signals into the respiratory center from various peripheral sensors:
1.  **[[Peripheral chemoreceptors]]** (detecting changes in arterial blood gases and pH).
2.  **Baroreceptors** (detecting changes in arterial blood pressure).
3.  **Pulmonary Receptors:** Various mechanoreceptors and stretch receptors located in the [[Anantomical development of lungs|lungs]] and airways.
4.  **Visceral Receptors:** Receptors located in the liver, pancreas, and multiple parts of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].

*Functionally, the DRG acts as the initial intracranial processing station for this extensive afferent input, integrating sensory information originating from the respiratory system and the rest of the body.*

#### Efferent Connections and Functions
*   **Inspiratory Control:** The DRG is primarily composed of inspiratory neurons. Even when all peripheral nerves entering the medulla are sectioned, and the brainstem is transected above and below the medulla, this neuronal group continues to emit repetitive, rhythmic bursts of inspiratory action potentials.
*   **Motor Projection:** Neurons from the DRG project directly to the cell bodies of spinal motor neurons, most notably the phrenic nerve motor neurons in the cervical spinal cord, which innervate the diaphragm (the primary muscle of inspiration).

> [!warning] Diagram Alert
> Illustration showing the brainstem respiratory centers, specifically the location of the Dorsal Respiratory Group (DRG) in the medulla, along with its afferent inputs via CN IX and X, and efferent outputs to the phrenic nerve.

#### The Inspiratory "Ramp" Signal
The nervous signal transmitted from the DRG to the inspiratory muscles is **not** an instantaneous, all-or-none burst of action potentials. Instead, it occurs as a carefully controlled **ramp signal**.

*   **Mechanism of the Ramp Signal:**
    *   **Inspiration (Active Phase):** The neural signal begins weakly and increases steadily in a ramp-like manner for about **2 seconds**. 
    *   **Expiration (Passive Phase):** The signal ceases abruptly for approximately the next **3 seconds**. This sudden termination turns off the excitation of the diaphragm, allowing the natural elastic recoil of the lungs and chest wall to cause passive expiration.
    *   The cycle then repeats itself continuously.
*   **Physiological Advantage:** The ramp signal ensures a steady, smooth increase in lung volume during inspiration, preventing abrupt, irregular, or gasping breaths.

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
