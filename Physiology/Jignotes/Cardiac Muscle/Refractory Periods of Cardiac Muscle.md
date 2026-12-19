---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 141
---

# Refractory Periods of Cardiac Muscle

During an [[action potential]], the stimulated area of the cardiac muscle membrane becomes temporarily unresponsive to a second stimulus. This interval of altered excitability is known as the refractory period. 

Because of its prolonged plateau phase, the cardiac muscle possesses a much longer refractory period compared to skeletal muscle, a feature that is physiologically crucial for the life-sustaining pumping action of the [[heart]].

#### 1. Refractory Period (ARP)
*   **Definition:** The period during which a second stimulus, no matter how strong, *cannot* elicit another action potential.
*   **Duration:** Approximately **0.25 to 0.30 seconds** (200–300 ms) in normal ventricular muscle.
*   **Correlation with Action Potential:** It extends from the firing level (Phase 0) to roughly one-third of repolarization (Phase 3), corresponding to a [[membrane potential]] of about -50 mV.
*   **Ionic Basis:** During this period, the voltage-gated sodium channels are completely in an inactivated state and cannot be reopened until the [[cell membrane]] is partially repolarized.

#### 2. Refractory Period (RRP)
*   **Definition:** The period during which only a *stronger than normal* (suprathreshold stimulus) can produce an action potential.
*   **Duration:** Approximately **0.05 seconds** (50 ms).
*   **Correlation with Action Potential:** It extends from one-third of repolarization (the end of the ARP) to the start of after-depolarization (Phase 4).
*   **Ionic Basis:** A few [[Ion channels and pores|sodium channels]] have transitioned from the inactivated state to the closed (resting) state and are capable of opening. However, an action potential evoked during this phase usually has a smaller amplitude, a less steep upstroke, and a slower conduction velocity.

> [!warning] Diagram Alert
> graphical plot of the cardiac action potential showing the time course of the absolute refractory period and relative refractory period superimposed on the membrane potential curve

### Comparison of Refractory Periods

| Feature | Absolute Refractory Period | Relative Refractory Period |
| :--- | :--- | :--- |
| **Response to Stimulus** | Strongest stimulus cannot produce an action potential | Stronger than normal stimulus can produce an action potential |
| **Extent in Action Potential** | From firing level to 1/3 of repolarization | From 1/3 of repolarization to start of after-depolarization |
| **Duration (Ventricles)** | ~200 - 300 ms | ~50 ms |
| **State of Sodium Channels** | Completely inactivated; no channels are open | Partially recovered; few channels are open |

### Regional Differences in the Heart
The length of the refractory period varies depending on the specific cardiac tissue:
*   **Ventricular muscle:** 0.25 to 0.30 seconds.
*   **Atrial muscle:** Much shorter, about 0.15 seconds.

### Physiological Significance

*   **Prevention of [[Tetanization]]:** Unlike skeletal muscle, cardiac muscle *cannot* be tetanized. The long absolute refractory period ensures that the mechanical contraction is almost half over before the muscle can be electrically excited again. Tetanization of the heart would be a lethal consequence because the ventricles must fully relax (diastole) to fill with blood before the next pump cycle.
*   **Allowance for Compensatory Pause:** The long refractory period is responsible for the phenomenon of the compensatory pause seen after an extrasystole (premature beat), helping the heart regulate abnormal ectopic rhythms.

> **Mnemonic to Remember Refractory Periods:**
> *   **ARP**: **A**bsolutely **R**estricts **P**ulses (No response to any stimulus, period!)
> *   **RRP**: **R**equires **R**obust **P**ush (Only responds if the stimulus is stronger than normal)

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
