---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 149
---

# Ventricular Action Potential

### Phases of the Ventricular Action Potential
The ventricular action potential is a **fast-response action potential** that occurs in the ventricular myocytes and the specialized Purkinje fibers of the myocardium. It consists of five distinct phases (0 through 4) driven by the sequential opening and closing of specific ion channels.

> [!warning] Diagram Alert
> Ventricular action potential graph showing phases 0 to 4 with corresponding Na+, Ca2+, and K+ currents against a time and millivolt axis

*   **Phase 0 (Rapid Depolarization):** 
    *   The arrival of an electrical impulse via [[gap junctions]] brings the cell to threshold.
    *   There is a sudden and massive opening of **voltage-gated sodium channels**.
    *   This causes a rapid influx of $Na^+$ into the cell ($I_{Na}$), causing the [[membrane potential]] to abruptly spike from a resting value of about -90 mV to an overshoot of about +20 to +30 mV.
*   **Phase 1 (Initial Rapid Repolarization):**
    *   The fast voltage-gated sodium channels rapidly close and transition into an inactivated state.
    *   A specific set of transient outward potassium channels ($I_{to}$, e.g., Kv4.2, Kv4.3) open briefly.
    *   This results in a transient efflux of $K^+$, producing a slight initial drop in the membrane potential.
*   **Phase 2 (Plateau Phase):**
    *   This phase is a unique and defining feature of the cardiac action potential. 
    *   It is maintained by the slow opening of **L-type calcium channels** (long-lasting Ca2+ channels), allowing an influx of $Ca^{2+}$ ($I_{Ca,L}$).
    *   Simultaneously, there is an efflux of $K^+$ through delayed rectifier potassium channels ($I_{K}$). 
    *   The inward $Ca^{2+}$ current perfectly balances the outward $K^+$ current, holding the membrane potential at a nearly constant, depolarized state (plateau) for 0.2 to 0.3 seconds.
    *   *Clinical Significance:* The $Ca^{2+}$ influx during this phase triggers the release of more $Ca^{2+}$ from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] (calcium-induced calcium release), linking electrical excitation to mechanical contraction ([[excitation-contraction coupling]]).
*   **Phase 3 (Late Rapid Repolarization):**
    *   The L-type calcium channels eventually close.
    *   Various delayed rectifier potassium channels remain open, causing a massive efflux of $K^+$ out of the cell.
    *   This outward positive current rapidly restores the membrane potential back toward its negative resting level.
*   **Phase 4 (Resting Membrane Potential):**
    *   The cell returns to a stable [[resting membrane potential]] averaging -85 to -90 mV.
    *   High $K^+$ conductance is maintained via inward rectifying potassium channels ($I_{K1}$).
    *   The [[sodium-potassium pump]] ($Na^+/K^+$-ATPase) actively restores the ionic gradients by pumping 3 $Na^+$ out of the cell for every 2 $K^+$ pumped in.

### Summary of Ionic Movements

| Phase | Description | Major Ion Movement | Primary Channels Involved |
| :--- | :--- | :--- | :--- |
| **0** | Rapid Depolarization | Massive **$Na^+$ Influx** | Fast voltage-gated $Na^+$ channels |
| **1** | Early Repolarization | Transient **$K^+$ Efflux** | Transient outward $K^+$ channels ($I_{to}$) |
| **2** | Plateau | **$Ca^{2+}$ Influx** balances **$K^+$ Efflux** | L-type calcium channels, Delayed rectifier $K^+$ channels |
| **3** | Late Repolarization | Massive **$K^+$ Efflux** | Delayed rectifier $K^+$ channels |
| **4** | Resting Potential | **$K^+$ Efflux** (maintenance), Pump Activity | Inward rectifying $K^+$ channels ($I_{K1}$), Sodium-potassium pump |

> **Mnemonic for the primary ions driving each phase:** 
> "**N**o **K**idding, **C**alcium **K**eeps **P**umping!"
> * **N**o (Na+ influx - Phase 0)
> * **K**idding (K+ efflux - Phase 1)
> * **C**alcium (Ca2+ influx - Phase 2)
> * **K**eeps (K+ efflux - Phase 3)
> * **P**umping (Na+/K+ Pump - Phase 4)

### Key Characteristics of the Ventricular Action Potential

*   **Amplitude:** The total voltage change is approximately 105 mV to 120 mV (rising from -90 mV to a positive overshoot of +20 to +30 mV).
*   **Duration:** The duration is exceptionally long—ranging from 200 to 300 milliseconds. This is roughly 15 times longer than a typical [[skeletal muscle action potential]].
*   **Prevention of Tetany:** Because the plateau phase prolongs the action potential, the refractory period lasts almost as long as the mechanical contraction itself. This prevents summation of twitches and protects the [[heart]] from going into tetany (a sustained, continuous contraction), which would be fatal as it would prevent ventricular filling.

### Refractory Periods

The prolonged nature of the action potential dictates the excitability of the cardiac muscle fiber to subsequent stimuli:
1.  **Refractory Period (ARP):** Extends from the beginning of Phase 0 until repolarization reaches roughly -50 mV in Phase 3. During this time, the fast $Na^+$ channels are in an inactivated state and cannot be reopened by *any* stimulus, regardless of its strength. This ensures a period of relaxation (diastole) must follow every contraction.
2.  **Refractory Period (RRP):** Follows the ARP and extends until complete repolarization. During this window, a stronger-than-normal stimulus can trigger a new action potential, though it typically results in a weaker contraction (e.g., an extrasystole or premature beat).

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
