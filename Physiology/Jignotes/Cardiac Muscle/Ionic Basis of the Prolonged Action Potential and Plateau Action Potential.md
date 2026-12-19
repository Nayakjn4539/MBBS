---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 140
---

# Ionic Basis of the Prolonged Action Potential and Plateau Action Potential

### Ionic Basis of the Prolonged Action Potential and Plateau Phase

The cardiac action potential in ventricular muscle and atrial muscle is uniquely prolonged compared to skeletal muscle or nerve fibers. This prolonged depolarization, lasting approximately 0.2 to 0.3 seconds, is defined by a prominent **plateau phase**. This extended duration is essential because it prevents [[tetanization]] of the myocardium and allows the ventricles sufficient time to eject blood during ventricular systole.

> [!warning] Diagram Alert
> Fast response action potential graph of a ventricular muscle fiber showing phases 0 to 4 and the corresponding changes in membrane permeability for Na+, K+, and Ca2+ ions 

#### Primary Mechanisms of the Prolonged Plateau
The elongated action potential and its plateau are driven by two major ionic differences when compared to skeletal muscle:
1. **Activation of L-type calcium channels (Slow Channels):** While skeletal muscle relies almost entirely on fast sodium channels for depolarization, cardiac muscle utilizes both fast sodium channels and L-type calcium channels (also known as slow calcium-sodium channels). These slow channels take longer to open and remain open for several tenths of a second. The prolonged influx of calcium ions (and some sodium ions) maintains the membrane in a depolarized state, directly creating the plateau. 
2. **Coupling with Muscle Contraction:** The calcium ions that enter the cell during this plateau phase are critical; they trigger calcium-induced calcium release from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]], directly activating the myofilaments for [[Mechanism of Skeletal Muscle Contraction|muscle contraction]]. 

#### The 5 Phases of the Fast-Response Cardiac Action Potential
The action potential of typical ventricular myocytes and Purkinje fibers is termed a **fast-response action potential** and is divided into five distinct phases (Phases 0-4).

*   **Phase 0: Rapid Depolarization** 
    *   *Mechanism:* The membrane potential reaches the threshold, triggering the sudden opening of voltage-gated sodium channels. 
    *   *Ion Flux:* Massive, rapid influx of sodium ions (Na+) enters the cell.
    *   *Voltage Change:* The interior of the cell rapidly depolarizes, overshooting the zero potential to reach approximately +20 mV.
*   **Phase 1: Initial Rapid Repolarization**
    *   *Mechanism:* The fast sodium channels abruptly close and inactivate. Simultaneously, outward transient rectifying potassium channels open.
    *   *Ion Flux:* Efflux of potassium ions (K+) out of the cell.
    *   *Voltage Change:* A brief, small drop in membrane potential before the plateau begins. 
*   **Phase 2: Plateau Phase**
    *   *Mechanism:* This is the hallmark of the cardiac action potential. It is sustained by a delicate balance between inward positive currents and outward positive currents.
    *   *Ion Flux:* Slow, prolonged influx of Ca2+ through L-type calcium channels perfectly balances the outward efflux of K+. 
    *   *Voltage Change:* The membrane potential remains relatively stable and depolarized for 200 ms or more.
*   **Phase 3: Final Rapid Repolarization**
    *   *Mechanism:* The L-type calcium channels gradually close, halting the inward flow of positive charge. Concurrently, multiple types of delayed voltage-gated potassium channels fully open.
    *   *Ion Flux:* Rapid, unopposed efflux of K+ leaves the cell.
    *   *Voltage Change:* The membrane repolarizes back down towards the resting baseline.
*   **Phase 4: Resting Membrane Potential**
    *   *Mechanism:* The cell returns to its fully repolarized, resting state. The Na+/K+ ATPase pump restores the exact concentration gradients of Na+ and K+.
    *   *Ion Flux:* High baseline permeability to K+ via leak channels maintains the potential.
    *   *Voltage Change:* Remains stable at approximately -90 mV in ventricular muscle until the next stimulus arrives.

#### Summary of Ionic Fluxes in Cardiac Action Potential

| Phase | Description | Primary Ion Flux | Dominant Channels |
| :--- | :--- | :--- | :--- |
| **Phase 0** | Rapid Depolarization | **Na+ Influx** (Rapid) | Voltage-gated sodium channels |
| **Phase 1** | Initial Repolarization | **K+ Efflux** (Transient) | Transient outward potassium channels |
| **Phase 2** | Plateau Phase | **Ca2+ Influx** balances **K+ Efflux** | L-type calcium channels & K+ channels |
| **Phase 3** | Final Repolarization | **K+ Efflux** (Dominant) | Delayed rectifier potassium channels |
| **Phase 4** | Resting Membrane Potential | **K+ Efflux** (Leakage) | K+ leak channels & Na+/K+ ATPase pump |

> **💡 Mnemonic to remember the sequence of primary ions moving in phases 0 to 3:**
> **"N**o **K**idding, **Ca**lcium **K**ills!**"**
> *   **N**o = **Na+** influx (Phase 0)
> *   **K**idding = **K+** efflux (Phase 1)
> *   **Ca**lcium = **Ca2+** influx (Phase 2)
> *   **K**ills = **K+** efflux (Phase 3)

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
