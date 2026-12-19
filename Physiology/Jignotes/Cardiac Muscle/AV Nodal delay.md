---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 154
---

### AV Nodal Delay

**Definition:** The AV nodal delay is the physiological slowing of the cardiac electrical impulse as it travels from the atria to the ventricles via the atrioventricular node. 

> [!warning] Diagram Alert
> Flowchart showing the spread of the cardiac impulse from the SA node, through the internodal pathways, into the AV node (highlighting the delay phase), and down the bundle of His to the ventricular muscle

#### Timing and Breakdown of the Delay
The passage of the [[action potential]] through the conducting system is carefully orchestrated to ensure a precise delay. The total time from the generation of the impulse to its arrival at the ventricular muscle takes roughly 0.16 seconds, broken down as follows:
*   **0.03 seconds:** Time taken for the impulse to travel from the sinoatrial node (SA node) through the internodal pathways to reach the atrioventricular node.
*   **0.09 seconds:** The primary delay that occurs within the body of the atrioventricular node itself.
*   **0.04 seconds:** An additional delay occurring in the penetrating portion of the [[Conducting System of the Heart|AV bundle]] (also known as the Bundle of His) before the impulse passes into the ventricles.

*Total AV Nodal System Delay:* Approximately **0.13 seconds** (0.09s + 0.04s).

| Anatomical Component | Time Elapsed | Description |
| :--- | :--- | :--- |
| **Internodal pathways** | 0.03 s | Transit time from sinoatrial node to atrioventricular node |
| **Atrioventricular node** | 0.09 s | Primary delay within the nodal tissue |
| **AV bundle** | 0.04 s | Secondary delay in the penetrating bundle |
| **Total Transit Time** | **0.16 s** | Total time elapsed before reaching the ventricles |

#### Cellular Mechanisms of the Delay
The extremely slow conduction velocity in the atrioventricular node (about 0.05 m/s) is governed by the specialized electrophysiological properties of the nodal tissue:
*   **Slow response action potentials:** Unlike regular ventricular muscle cells, nodal tissue cells exhibit slow-response action potentials. 
*   **Absence of Fast Sodium Channels:** There is a lack of contribution from the fast sodium current ($I_{Na}$) during phase 0 of the action potential. Depolarization relies instead on the much slower influx of calcium through L-type calcium channels, which drastically reduces the speed of propagation.
*   **High Internal Resistance:** The cells within the AV node are physically smaller, sparsely striated, and possess higher internal resistance to electrical current flow compared to Purkinje fibers.

#### Physiological Significance
The AV nodal delay is critical for optimizing the hemodynamic pumping efficiency of the [[heart]]:
*   **Ensures Adequate Ventricular Filling:** By delaying the electrical impulse by more than 0.1 seconds, the atria are given sufficient time to mechanically contract and empty their blood completely into the ventricles before ventricular systole (contraction) begins.
*   **Primer Pump Function:** It allows the atria to act as highly effective primer pumps that “top off” the ventricles, maximizing the end-diastolic volume and subsequently optimizing [[cardiac output]].

#### Autonomic Regulation
The exact duration of the AV nodal delay is not entirely static; it is dynamically regulated by the [[autonomic nervous system]] to meet the body's physiological demands:

| Autonomic Division | Modulating Effect | Impact on AV Nodal Delay |
| :--- | :--- | :--- |
| **Sympathetic nervous system** | Stimulates the heart (e.g., during exercise) | **Shortens** the delay (increases conduction velocity) |
| **Parasympathetic nervous system** | Inhibits the heart via the vagus nerve | **Lengthens** the delay (decreases conduction velocity) |

**Mnemonic:**
To remember the vital purpose of the AV nodal delay, think **"AV = Allows Volume"**: The **A**trioventricular node **A**llows **V**olume to fill the **V**entricles before they pump!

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
