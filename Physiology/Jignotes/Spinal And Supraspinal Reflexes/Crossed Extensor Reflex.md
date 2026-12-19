---
status: pending
tags: []
subject: Physiology
topic: Spinal And Supraspinal Reflexes
up: 1236
---

# Crossed Extensor Reflex

The **crossed extensor reflex** (or **crossed extension reflex**) is a polysynaptic spinal reflex that occurs in tandem with the **flexor reflex** (or **[[withdrawal reflex]]**). When a noxious or painful stimulus is applied to a limb, the stimulated (ipsilateral) limb rapidly flexes to withdraw from the source of pain. About 0.2 to 0.5 seconds after the initiation of this flexor response, the opposite (contralateral) limb begins to extend. 

#### Purpose and Significance
*   **Maintenance of Balance:** For the lower limbs in humans (or both forelimbs and hind limbs in quadrupeds), the extension of the contralateral limb provides a stable pillar of support. This enables the opposite limb to bear the entire weight of the body that is abruptly transferred to it when the ipsilateral limb is lifted off the ground.
*   **Protection:** The extension of the opposite limb can push the entire body away from the object causing the painful stimulus, further protecting the withdrawn limb.

#### Reflex Arc and Mechanism
The reflex is highly complex and involves multiple synapses within the **spinal cord**:
1.  **Stimulus:** A noxious or painful stimulus (e.g., stepping on a sharp object).
2.  **Receptor:** **[[Nociceptors]]** (pain receptors) in the skin or deep tissues.
3.  **Afferent Pathway:** Pain signals travel via **afferent nerve fibers** (group II, III, and IV fibers, collectively part of the **flexion reflex afferents**) into the **dorsal horn** of the **spinal cord**.
4.  **Integrating Center:** Inside the spinal cord, the afferent fibers branch extensively and synapse on multiple interneurons. 
    *   **Ipsilateral side:** Excitatory interneurons activate **[[alpha motor neurons]]** supplying the flexor muscles, while inhibitory interneurons suppress the **alpha motor neurons** of the antagonistic extensor muscles.
    *   **Contralateral side:** **Commissural interneurons** cross the midline of the **spinal cord** to evoke the exact opposite pattern of activity on the contralateral side.
5.  **Efferent Pathway:** Motor signals are transmitted via **alpha motor neurons** to the muscles of the opposite limb.
6.  **Effector Response:** Excitatory signals cause contraction of the extensor muscles, while inhibitory signals cause relaxation of the flexor muscles in the contralateral limb, leading to its rigid extension.

> [!warning] Diagram Alert
> Schematic representation of the crossed extensor reflex arc showing the painful stimulus, the withdrawal of the ipsilateral limb, the crossing of interneurons in the spinal cord, and the extension of the contralateral limb

#### Key Characteristics
*   **Polysynaptic Nature:** The reflex arc contains multiple synapses, making it a polysynaptic reflex.
*   **Long Latency:** Because the signals must cross the spinal cord and pass through a vast network of interneurons, there is a relatively long latency (0.2 to 0.5 seconds) before the contralateral limb begins to extend.
*   **Reciprocal Innervation:** The reflex perfectly demonstrates the principle of reciprocal innervation. While extensors are excited on the contralateral side, the flexors on the same side are simultaneously inhibited to allow for smooth and unopposed extension.
*   **Prolonged [[Afterdischarge]]:** A hallmark of the **crossed extensor reflex** is its exceptionally long afterdischarge (the continuation of the reflex response even after the stimulus is removed). This prolonged muscle contraction is highly beneficial as it holds the pained area of the body away from the noxious object long enough for higher brain centers to initiate other voluntary nervous reactions to move the entire body away.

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
