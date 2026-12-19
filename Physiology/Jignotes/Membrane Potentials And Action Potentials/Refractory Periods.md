---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 77
---

# Refractory Periods

### Refractory Period
The refractory period is a specific time interval during and immediately after an [[action potential]] when the excitable membrane of a [[neuron]] or muscle fiber is either completely unresponsive to a second stimulus or requires a much stronger stimulus to be excited. It is classically divided into two distinct phases: the Refractory Period and the Refractory Period.

> [!warning] Diagram Alert
> action potential graph highlighting absolute and relative refractory periods over time and voltage

### Absolute Refractory Period (ARP)
*   **Definition:** This phase extends from the time the firing level (threshold) is reached until repolarization is about one-third complete.
*   **Response to Stimulus:** During the ARP, even the strongest suprathreshold stimulus cannot produce a second action potential.
*   **Mechanism:** At the peak of the action potential, the inactivation gates of the voltage-gated sodium channels close, entering an inactivated state. These channels cannot reopen in response to another stimulus until the [[membrane potential]] repolarizes and returns closer to the resting state. 
*   **Duration:** In a large myelinated nerve fiber, the ARP lasts about 1/2500 of a second (0.4 ms), limiting the maximum firing rate of the nerve to about 2500 impulses per second. In ventricular muscle, it lasts much longer, approximately 200 ms.

### Relative Refractory Period (RRP)
*   **Definition:** This period extends from one-third of repolarization to the start of after-depolarization.
*   **Response to Stimulus:** A stronger than normal stimulus can elicit a second action potential during this phase.
*   **Mechanism:** By this time, a fraction of the voltage-gated sodium channels have returned to their resting state and are capable of opening. However, because some [[Ion channels and pores|sodium channels]] remain inactivated and the voltage-gated potassium channels are still open (causing potassium efflux and pushing the membrane toward hyperpolarization), a much stronger stimulus is required to depolarize the membrane back to the firing level.
*   **Duration:** In ventricular muscle, the RRP lasts about 50 ms.

### Comparison of Refractory Periods

| Feature | Absolute Refractory Period | Relative Refractory Period |
| :--- | :--- | :--- |
| **Timing** | From firing level to 1/3 of repolarization. | From 1/3 of repolarization to the start of after-depolarization. |
| **Response to Stimulus** | No action potential generated, regardless of stimulus strength. | Action potential generated only if the stimulus is stronger than normal. |
| **State of Sodium Channels** | All are opened or in an inactivated state. | A few have returned to the resting state and can be opened. |

### Physiological and Clinical Significance
*   **Unidirectional Propagation:** The refractory period ensures that the action potential travels in only one direction down the axon. Because the membrane immediately behind the advancing action potential is in its ARP, local currents cannot trigger a backward-traveling impulse.
*   **Limitation of Firing Frequency:** The duration of the ARP dictates the maximum possible frequency at which a neuron can transmit nerve impulses.
*   **Prevention of Tetanization in the Heart:** In [[cardiac muscle]], the action potential features a long plateau phase that drastically prolongs the effective refractory period. This extended refractoriness prevents [[tetanization]] (sustained tetanic contraction) of the myocardium, ensuring the heart has adequate time to relax and fill with blood between beats.

### Mnemonic
To easily remember the difference in excitability during these phases:
*   **ARP**: **A**bsolutely **R**efuses **P**otentials (No matter how strong the stimulus, no new AP is formed).
*   **RRP**: **R**equires **R**eally **P**owerful stimulus (A new AP can happen, but only with a suprathreshold effort).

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
