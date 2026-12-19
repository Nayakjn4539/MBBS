---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1532
---

### Hering-Breuer Reflexes

The Hering-Breuer reflexes are pulmonary reflex mechanisms that prevent extreme inflation and deflation of the [[Anantomical development of lungs|lungs]]. They are mediated by receptors located in the lung tissue and airway walls, relying on the vagus nerve to transmit signals to the respiratory control centers in the medulla oblongata. 

These reflexes consist of two distinct mechanisms: the **Inflation Reflex** and the **Deflation Reflex**.

> [!warning] Diagram Alert
> Flowchart illustrating the afferent and efferent neural pathways of the Hering-Breuer inflation and deflation reflexes interacting with the medullary respiratory centers

#### 1. Hering-Breuer Inflation Reflex
The primary function of this reflex is to prevent lung overinflation, thereby protecting the lung parenchyma from mechanical injury (barotrauma). 

*   **Stimulus:** Excessive stretching or hyperinflation of the [[lung]]. In adults, this reflex remains inactive during quiet breathing and is only triggered when the tidal volume exceeds roughly 1.5 liters (more than three times the normal volume).
*   **Receptors:** Slowly adapting stretch receptors located within the smooth muscle layer of the airways (specifically bronchi and bronchioles). 
*   **Afferent Pathway:** Impulses travel via heavily myelinated vagal fibers (part of cranial nerve X) to the nucleus tractus solitarius in the medulla.
*   **Central Processing:** The signals stimulate the "off-switch" neurons in the medulla, which abruptly inhibit the [[dorsal respiratory group]] (DRG) inspiratory ramp.
*   **Efferent Response:** 
    *   Immediate cessation of [[inspiration]].
    *   Acceleration of the respiratory rate (tachypnea) secondary to a shortened inspiratory phase.
    *   Associated autonomic responses include bronchodilation and [[tachycardia]].
*   **Clinical Significance:** While mostly protective in adults during heavy exercise or extreme respiratory efforts, this reflex plays a major role in regulating the normal basic respiratory rhythm in newborns and infants.

#### 2. Hering-Breuer Deflation Reflex
This reflex serves as the counterpart to the inflation reflex, terminating expiration to prevent complete lung emptying. 

*   **Stimulus:** Abrupt or extreme deflation of the lungs.
*   **Receptors:** Triggered either by the decreased firing of the pulmonary stretch receptors or by the activation of rapidly adapting receptors (also known as irritant receptors).
*   **Afferent Pathway:** Travels via the vagus nerve to the medullary respiratory centers.
*   **Central Processing:** Inhibits the expiratory pathways and strongly stimulates the inspiratory pathways.
*   **Efferent Response:** 
    *   Immediate cessation of [[expiration]].
    *   Decreased duration of the expiratory phase, prompting an early onset of inspiration.
*   **Clinical Significance:** Prevents total lung collapse ([[atelectasis]]) and helps to maintain the functional residual capacity (FRC) of the lungs.

---

### Comparison of the Reflexes

| Feature | Hering-Breuer Inflation Reflex | Hering-Breuer Deflation Reflex |
| :--- | :--- | :--- |
| **Primary Stimulus** | Lung overstretch / hyperinflation | Lung deflation |
| **Receptor Type** | Slowly adapting pulmonary stretch receptors | Decreased stretch receptor firing / Rapidly adapting receptors |
| **Afferent Nerve** | Vagus nerve | Vagus nerve |
| **Physiologic Action** | Inhibits inspiration (activates "off-switch") | Inhibits expiration (promotes inspiration) |
| **Primary Goal** | Prevents structural lung injury | Prevents atelectasis (lung collapse) |

---

### Easy Memory Aid

> **Mnemonic: The "3 I's" and "3 D's" of Hering-Breuer**
> *   **I**nflation reflex **I**nhibits **I**nspiration.
> *   **D**eflation reflex **D**ecreases the **D**uration of expiration.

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
