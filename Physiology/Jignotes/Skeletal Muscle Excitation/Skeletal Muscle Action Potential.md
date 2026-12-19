---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Excitation
up: 112
---
# Skeletal Muscle Action Potential

The [[action potential]] in skeletal muscle fibers initiates the mechanical process of [[Mechanism of Skeletal Muscle Contraction|muscle contraction]]. While it shares distinct similarities with the electrical events seen in neurons, there are critical quantitative differences in timing, magnitude, and conduction. 

#### Electrical Characteristics of Skeletal Muscle
The electrical properties of skeletal muscle are finely tuned to allow for rapid excitation and subsequent [[excitation-contraction coupling]].

*   **[[Resting Membrane Potential]] (RMP):** Approximately **-80 to -90 mV**. This is about 10 to 20 mV more negative than the typical RMP found in neurons [i].
*   **Duration of Action Potential:** **1 to 5 milliseconds** (ms). This duration is roughly five times as long as the action potential in large myelinated nerves [i].
*   **Conduction Velocity:** **3 to 5 m/sec**. This is relatively slow, functioning at about 1/13th the velocity of the large myelinated motor nerve fibers that excite the muscle [i].
*   **Refractory Period:** **1 to 3 milliseconds**. Because this refractory period is extremely short compared to the duration of the mechanical twitch, repeated stimulation can lead to summation of contractions and [[tetanus]] [i].
*   **After-polarizations:** Following the primary action potential spike, the related changes in threshold to electrical stimulation are relatively prolonged [i].

#### Ionic Basis of the Action Potential
The sequence of ionic fluxes across the [[sarcolemma]] closely mirrors that of a nerve cell membrane:
1.  **Depolarization:** Initiated at the motor end plate by the binding of [[acetylcholine]] to its receptors, leading to a local [[end plate potential]]. If this potential reaches threshold, it triggers the opening of voltage-gated sodium channels. The rapid upstroke of the action potential is largely a manifestation of massive **Na+ influx** [i].
2.  **Repolarization:** The closure of [[Ion channels and pores|sodium channels]] and the opening of voltage-gated potassium channels lead to **K+ efflux**, restoring the highly negative resting membrane potential [i].

> [!warning] Diagram Alert
> Line graph plotting the skeletal muscle action potential (membrane potential in mV over time in ms) superimposed over the mechanical twitch tension curve, demonstrating the short-lived electrical event preceding the longer mechanical response

#### Propagation and Deep Penetration
A skeletal muscle fiber is so massive that an action potential propagating solely along its surface membrane would not generate sufficient current deep within the cell to trigger simultaneous contraction of all myofibrils. 

*   **[[Transverse Tubules]] (T tubules):** To overcome this size barrier, the action potential spreads into the deep interior of the muscle fiber via the T tubule system.
*   **Communication with Extracellular Fluid:** Because T tubules are internal extensions of the [[cell membrane]], their lumens contain [[extracellular fluid]]. Therefore, the electrical potential change travels rapidly down the T tubules [i].
*   **Excitation-Contraction Coupling:** As the action potential moves down the T tubules, it interacts with voltage-sensing dihydropyridine receptors (DHPRs). These receptors mechanically trigger the opening of ryanodine receptors (RyRs) in the adjacent [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]], causing the massive release of calcium ions required for the sliding filament mechanism of contraction [i].

> **Mnemonic:** To remember how electrical signals dive deep into muscle to cause contraction, remember **S-T-C**:
> **S**arcolemma (action potential travels along surface)
> **T**-tubules (signal dives deep inside)
> **C**isternae (terminal cisternae of SR release Calcium)

#### Comparison: Skeletal Muscle vs. Large Myelinated Nerve Fibers

| Feature | Skeletal Muscle Fiber | Large Myelinated Nerve Fiber |
| :--- | :--- | :--- |
| **Resting Membrane Potential** | -80 to -90 mV | ~ -70 mV |
| **Action Potential Duration** | 1 to 5 ms | < 1 ms |
| **Conduction Velocity** | 3 to 5 m/sec | ~ 50 to 120 m/sec |
| **Primary Depolarizing Ion** | [[Sodium]] (Na+) | Sodium (Na+) |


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
