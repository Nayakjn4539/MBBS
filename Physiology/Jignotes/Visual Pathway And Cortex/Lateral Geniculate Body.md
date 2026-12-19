---
status: pending
tags: []
subject: Physiology
topic: Visual Pathway And Cortex
up: 1424
---
# Lateral Geniculate Body
*   The lateral geniculate body (LGB), also referred to as the lateral geniculate nucleus, is a prominent sensory relay nucleus located in the [[thalamus]]. 
*   It serves as the principal processing and relay center for visual information received from the [[retina]] before it is transmitted to the cerebral cortex for higher-order processing.

**Anatomical Connections in the Visual Pathway**
*   **Afferent Inputs (Inputs to the LGB):**
    *   Visual signals reach the LGB via the [[optic tract]].
    *   Each LGB receives fibers from the **ipsilateral temporal retina** (uncrossed fibers) and the **contralateral nasal retina** (crossed fibers that decussated at the [[optic chiasm]]). 
*   **Efferent Projections (Outputs from the LGB):**
    *   Information travels from the lateral geniculate nucleus directly to the [[primary visual cortex]] (also known as Brodmann area 17 or V1) located in the occipital lobe.
    *   These efferent projections form the optic radiation (or geniculo-calcarine tract).

> [!warning] Diagram Alert
> A schematic flowchart showing the visual pathway from the retina through the optic nerve, optic chiasm, optic tract, lateral geniculate body, optic radiation, and terminating in the primary visual cortex (Area 17)

**Topographical Organization and Layering**
*   The LGB possesses a highly precise **topographical organization**, ensuring a point-to-point mapping of the retina (and corresponding visual field) onto the nucleus. 
*   The human LGB is composed of **six distinct cellular layers** arranged from ventral to dorsal, numbered 1 through 6. 
*   **Segregation by Eye of Origin:**
    *   **Layers 1, 4, and 6** receive input exclusively from the **contralateral eye** (nasal retina).
    *   **Layers 2, 3, and 5** receive input exclusively from the **ipsilateral eye** (temporal retina).
*   **Functional Division (Magnocellular Pathway vs. Parvocellular Pathway):**
    *   **Magnocellular Layers (Layers 1 & 2):** Contain large neurons. They receive input primarily from M cells of the retina. This pathway processes information regarding **movement**, **depth**, and **rapid flicker** (monochromatic vision).
    *   **Parvocellular Layers (Layers 3, 4, 5, & 6):** Contain smaller neurons. They receive input from P cells of the retina. This pathway processes information regarding **color**, **form**, and **fine visual acuity**.

| Feature | Magnocellular Pathway (Layers 1 & 2) | Parvocellular Pathway (Layers 3–6) |
| :--- | :--- | :--- |
| **Cell Size** | Large | Small |
| **Retinal Input** | M cells (Parasol ganglion cells) | P cells (Midget ganglion cells) |
| **Primary Function**| Movement, depth perception, high temporal resolution | Color vision, shape, fine spatial resolution |
| **Conduction Velocity**| Fast | Slow |

**Physiological Functions of the LGB**
1.  **Sensory Relay:** Acts as the primary, obligatory relay station for transmitting visual signals from the optic tract to the visual cortex.
2.  **Information Gating:** The LGB does not simply pass signals blindly; it regulates or "gates" the flow of visual information to the cortex. This gating is heavily influenced by descending corticofugal inputs from the primary visual cortex and the reticular activating system, which helps filter visual noise based on attention and arousal levels.
3.  **Parallel Processing:** By strictly segregating visual inputs into magnocellular and parvocellular streams, the LGB ensures that different attributes of a visual stimulus (e.g., color versus motion) are processed simultaneously in parallel pathways before reaching the cortex.

**Clinical Significance and Lesions**
*   Lesions at the level of the lateral geniculate body or the entire optic tract leading to it result in a **contralateral homonymous hemianopia** (loss of the corresponding half of the visual field in both eyes).
*   Because the LGB acts in concert with higher-order visual cortical areas (such as area 18 and area 19), damage to the LGB severely disrupts complex visual processing, perception, and integration.

**Mnemonic for LGB Layer Inputs:**
To remember which layers of the LGB receive input from which eye:
*   **C**ontralateral = **1, 4, 6**
*   **I**psilateral = **2, 3, 5**
*   *Mnemonic*: **C-I-I-C-I-C** (Think of the word "classic" without the 'l' and 's': **C**-1, **I**-2, **I**-3, **C**-4, **I**-5, **C**-6).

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
