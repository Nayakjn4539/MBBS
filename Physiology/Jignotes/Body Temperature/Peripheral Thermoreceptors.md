---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 790
---

# Peripheral Thermoreceptors

### Classification of Peripheral Thermoreceptors
Peripheral thermoreceptors are specialized [[free nerve endings]] located primarily in the skin, deep tissues, and viscera that detect changes in environmental and local body temperature. They belong to the broader category of somatosensory receptors and convey continuous thermal information to the [[central nervous system]] to aid in systemic temperature regulation and conscious thermal perception. 

Based on their thermal sensitivity and activation ranges, these nerve fibers are divided into four primary categories:
1. **Cold-pain fibers (Thermal nociceptors):** Activated at extremely low, tissue-damaging temperatures (typically < 15°C).
2. **Cold receptors:** Stimulated broadly between 10°C and 40°C, reaching peak stimulation at approximately 24°C.
3. **Warm receptors:** Begin stimulation around 30°C, peaking near 45°C, and fading out around 49°C.
4. **Heat-pain fibers (Thermal nociceptors):** Activated at potentially tissue-damaging temperatures above 45°C.

> [!warning] Diagram Alert
> A line graph showing the firing frequencies of cold-pain, cold, warm, and heat-pain fibers plotted on the y-axis against skin temperature from 0 to 60 degrees Celsius on the x-axis, demonstrating the overlapping but distinct bell-shaped response curves of each receptor type

### Receptor Characteristics & Fiber Types

| Feature | Cold Receptors | Warm Receptors |
| :--- | :--- | :--- |
| **Receptor Structure** | Free nerve endings | Free nerve endings |
| **Primary Nerve Fiber** | Lightly myelinated A-delta fibers (Aδ) and some unmyelinated [[Sensation Of Pain, Itch And Temperature\|C fibers]] | Unmyelinated C fibers |
| **Conduction Velocity** | Faster (due to myelinated Aδ fibers, conducting at 12–30 m/s) | Slower (due to unmyelinated C fibers, conducting at 0.5–2 m/s) |
| **Temperature Range** | 10°C to 40°C | 30°C to 49°C |

*Mnemonic to remember fiber types:* **C**old travels mostly on **A-d**elta fibers (**C**old = **A D**og in the snow), while **W**arm travels on **C** fibers (**W**arm = **C**at by the fire).

### Molecular Mechanism: TRP Channels
The transduction of thermal stimuli into electrical signals (receptor potentials) relies heavily on the Transient Receptor Potential (TRP) family of membrane proteins.
*   These TRP channels act as nonselective cation channels (allowing Na+ and Ca2+ influx) located on the membranes of [[dorsal root ganglion]] cells.
*   Different TRP channels activate at distinct temperature thresholds (e.g., TRPV1, TRPV2, TRPV3, TRPV4, TRPM8, TRPA1).
*   Individual cold fibers can express multiple classes of TRP channels simultaneously, allowing a single neuron to fire over a much wider range of physiological temperatures than any single TRP channel could independently accommodate.

### Neural Pathway for Temperature Sensation
Thermal signals from the periphery travel through specific tracts to reach both the sensory cortex (for conscious perception) and the hypothalamus (for autonomic thermoregulation).
1. **First-Order Neurons:** Thermal signals travel via A-delta fibers and C fibers from the skin and viscera directly to the dorsal horn of the spinal cord.
2. **Second-Order Neurons:** These fibers synapse in the dorsal horn, and the secondary axons cross (decussate) to the opposite side of the spinal cord near their level of entry.
3. **Ascending Tract:** The signals ascend to the brain via the anterolateral pathway (specifically the spinothalamic tract).
4. **Central Terminations:**
    *   **[[Thalamus]] & Somatosensory Cortex:** Ascending signals relay through the ventral posterior lateral nucleus (VPL) of the thalamus to the primary somatosensory cortex for precise localization and conscious perception of temperature.
    *   **Hypothalamus:** Collaterals project to the anterior hypothalamic-preoptic area, which integrates peripheral thermal information with core temperature data to coordinate autonomic heat-loss or heat-generating mechanisms.

### Key Physiological Phenomena
*   **[[Receptor Adaptation]]:** Peripheral thermoreceptors exhibit strong and rapid adaptation. When skin temperature changes abruptly, the receptors initially fire rapidly (signaling the acute change). If the new temperature remains constant, the firing rate quickly adapts to a lower, steady-state frequency.
*   **Paradoxical Cold:** At extreme heat (around 45°C and above), heat-pain fibers are intensely activated. Paradoxically, some cold fibers also begin to fire again at these excessively high temperatures. This is believed to occur because the extreme heat causes structural damage to the cold endings, resulting in a sudden, fleeting sensation of cold right as the thermal pain sets in.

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
