---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 74
---

# Signal Transmission in Un-Myelinated Fibers

### General Characteristics
In the peripheral and central nervous systems, an Unmyelinated Nerve Fiber is an axon that is not covered by a thick, concentric myelin sheath. While these fibers are still enveloped by the cytoplasm of [[Leprosy|Schwann cells]] (in the [[Peripheral Nervous System]]) or Oligodendrocytes (in the [[Central Nervous System]]), they lack the multiple insulating wrappings that define myelinated fibers. 
*   **Conduction Velocity:** Slow (ranging from 0.5 to 2.0 m/s).
*   **Energy Consumption:** High, because the transmission involves ion fluxes across the entire continuous surface of the Axolemma, requiring extensive use of the [[Sodium-Potassium Pump]] to restore resting concentration gradients.
*   **Ion Channel Density:** Voltage-gated Sodium channels are distributed uniformly along the axon membrane at a relatively low density (approximately 110/µm²).
*   **Fiber Types:** Corresponds to Group C fibers and Type IV fibers, which mediate slow, aching pain, temperature sensations, and postganglionic [[Autonomic Nervous System]] functions.

> [!warning] Diagram Alert
> Propagation of action potential in an unmyelinated axon showing continuous local circuit currents spreading to adjacent resting membrane areas

### Mechanism of Continuous Conduction
Signal transmission along an unmyelinated axon is an active, self-propagating process known as **continuous conduction**. The process unfolds in a smooth, wave-like manner down the length of the axon:
1.  **Generation of the Action Potential:** A threshold stimulus initiates a massive influx of Sodium ions through voltage-gated Sodium channels, causing localized Depolarization (the inside of the membrane becomes positively charged relative to the outside).
2.  **Local Circuit Currents:** The newly accumulated positive electrical charges inside the depolarized region flow longitudinally along the core of the axon toward the adjacent resting membrane areas. Simultaneously, extracellular positive charges flow toward the depolarized region to complete the local circuit.
3.  **Depolarization of Adjacent Segment:** The flow of local electrotonic currents raises the [[Membrane Potential]] of the adjacent segment up to the firing level (threshold voltage).
4.  **Regeneration:** Reaching threshold triggers the opening of voltage-gated Sodium channels in this adjacent segment, generating a new [[Action Potential]]. 
5.  **Unidirectional Propagation:** The impulse moves uniformly away from the point of origin. It cannot travel backward because the segment of the Axolemma that just underwent depolarization is in its Refractory Period (due to inactivated Sodium channels), ensuring unidirectional transmission.

*Note:* This continuous regenerative process is often compared to lighting a trail of gunpowder; the flame moves steadily and continuously down the trail by igniting the particles immediately in front of it.

### Requirements for Propagation
*   **Safety Factor:** For continued propagation of an impulse, the ratio of the Action Potential voltage to the threshold voltage for excitation must be greater than 1. This "greater than 1" requirement is known as the Safety Factor for Propagation. 
*   **All-or-Nothing Principle:** Once elicited, the Action Potential either travels over the entire unmyelinated membrane with constant amplitude and velocity (if conditions are right), or it does not travel at all.

### Comparison with Myelinated Fibers

| Feature | Un-Myelinated Fibers | Myelinated Fibers |
| :--- | :--- | :--- |
| **Type of Conduction** | Continuous conduction | [[Saltatory conduction]] (jumping from node to node) |
| **Speed of Conduction** | Slow (0.5 – 2 m/s) | Fast (up to 120 m/s) |
| **Energy Consumption** | High (more ions leak across the entire membrane) | Low (ion flux restricted to the Nodes of Ranvier) |
| **Sodium Channel Distribution** | Uniform along the Axolemma (~110/µm²) | Highly concentrated at the Nodes of Ranvier (~2000–12,000/µm²) |
| **Examples** | Postganglionic sympathetic fibers, slow pain fibers | Somatic motor neurons, touch and proprioception fibers |

*[Source: 91, 638]*

### Clinical Significance: Local Anesthetics
Unmyelinated fibers (Group C fibers) are highly sensitive to Local Anesthetics (such as lidocaine or bupivacaine). These drugs block voltage-gated Sodium channels. Because unmyelinated fibers have a smaller diameter and lack the insulating myelin sheath, local anesthetics can readily bathe the continuous membrane, depressing transmission of pain and temperature sensations before they affect the larger, myelinated Motor nerve fibers.

### Mnemonic
To remember the key traits of unmyelinated fibers, think of the word **SLUG**:
*   **S**low conduction velocity
*   **L**acks myelin wrapping
*   **U**niform distribution of sodium channels
*   **G**reater energy consumption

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
