---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Respiration
up: 566
---
# Hering-Breuer Reflex

The Hering-Breuer reflex is a critical neural mechanism mediated by the vagus nerve that prevents over-inflation or extreme deflation of the [[Anantomical development of lungs|lungs]]. It consists of two distinct reflexes: the **Hering-Breuer inflation reflex** and the **Hering-Breuer deflation reflex**.

#### 1. Hering-Breuer Inflation Reflex
This is an inspiratory-inhibitory reflex that limits the duration of inspiration and prevents overstretching of the lung tissue.

*   **Receptors:** Slowly adapting pulmonary stretch receptors (mechanoreceptors).
*   **Location:** Embedded in the smooth muscle walls of the bronchi and bronchioles throughout the lungs.
*   **Stimulus:** Excessive lung inflation or stretching of the airways.
*   **Afferent Pathway:** Signals are transmitted via myelinated fibers in the vagus nerve (Cranial Nerve X).
*   **Integrating Center:** [[Dorsal Respiratory Group]] (DRG) of neurons in the medulla oblongata.
*   **Efferent Response:** 
    *   Inhibits the DRG neurons.
    *   Switches off the inspiratory ramp signal.
    *   Stops further [[inspiration]] and abruptly triggers early [[expiration]].
    *   Secondary effect: Increases the overall respiratory rate by shortening the duration of the respiratory cycle.

**Physiological and Clinical Significance:**
*   **In Adults:** It is **inactive** during normal, quiet breathing. It serves primarily as a **protective mechanism** and is only activated when the tidal volume increases to more than three times normal (greater than ~1.5 liters/breath, such as during severe exercise).
*   **In Newborns:** It is highly active and plays a significant role in regulating the normal resting respiratory rhythm and minimizing chest wall distortion.

> [!warning] Diagram Alert
> Flowchart illustrating the pathway of the Hering-Breuer inflation reflex from lung overstretching to the switching off of the inspiratory ramp signal via the vagus nerve and DRG

#### 2. Hering-Breuer Deflation Reflex
This reflex opposes extreme deflation of the lungs, terminating expiration early to prevent lung collapse.

*   **Stimulus:** Marked lung deflation or abrupt decrease in lung volume.
*   **Afferent Pathway:** Also travels via the vagus nerve.
*   **Response:** Decreases the duration of expiration and triggers the onset of a new inspiration.
*   **Physiological Significance:** Prevents complete alveolar collapse ([[atelectasis]]) and maintains the functional residual capacity (FRC).

---

### Comparison Table: Inflation vs. Deflation Reflexes

| Feature | Hering-Breuer Inflation Reflex | Hering-Breuer Deflation Reflex |
| :--- | :--- | :--- |
| **Primary Stimulus** | Lung overstretching / Hyperinflation | Marked lung deflation |
| **Receptor Type** | Slowly adapting pulmonary stretch receptors | Stretch/Deflation receptors in airways |
| **Afferent Nerve** | Vagus nerve | Vagus nerve |
| **Primary Action** | Inhibits inspiration (switches off inspiratory ramp signal) | Inhibits expiration (decreases expiration duration) |
| **Result** | Promotes exhalation | Promotes inspiration |
| **Protective Function** | Prevents lung injury from over-distension | Prevents alveolar collapse |

---

### Brainstem Integration & The Vagus Nerve
The [[Hering-Breuer reflexes]] highlight the indispensable role of the vagus nerve in the continuous feedback loop of respiratory control. 
*   **Intact Vagi:** Breathing is smooth, and depth is controlled.
*   **Bilateral Vagotomy (Vagi cut):** If the vagus nerves are severed, the afferent feedback from pulmonary stretch receptors is lost. This results in **prolonged inspiration** (increased depth of breathing) and a significantly decreased respiratory rate, as the medulla no longer receives the "off-switch" signal to terminate the inspiratory ramp signal.

> **Mnemonic for Hering-Breuer Reflexes:**
> * **IN-IN**: **IN**flation **IN**hibits **IN**spiration.
> * **DE-DE**: **DE**flation **DE**creases **DE**flation (Expiration).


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
