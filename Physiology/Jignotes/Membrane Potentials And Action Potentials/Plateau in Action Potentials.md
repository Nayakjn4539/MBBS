---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 67
---
# Plateau in Action Potentials

### Definition
In certain excitable tissues, the excited membrane does not immediately repolarize after the initial depolarization. Instead, the [[membrane potential]] remains sustained near the peak of the spike potential for many milliseconds before repolarization begins. This sustained period of depolarization is known as the **plateau phase**.

> [!warning] Diagram Alert
> Graph of a cardiac ventricular action potential showing membrane potential (mV) over time (ms), highlighting the rapid depolarization, the prolonged plateau phase at the top, and the subsequent repolarization

### Location of Plateau Potentials
Action potentials with a plateau are not found in typical nerve fibers or skeletal muscle. They are primarily characteristic of:
*   **Cardiac muscle fibers**: Found in the ventricular and atrial myocardium, as well as Purkinje fibers. 
*   **Smooth muscle fibers**: Found in certain visceral smooth muscles (e.g., uterus) and some vascular smooth muscles.

### Ionic Mechanism of the Plateau
The plateau arises from a delicate balance between inward (depolarizing) and outward (repolarizing) ionic currents, driven by the unique properties of specialized ion channels:

1.  **Prolonged Opening of Slow Calcium Channels**
    *   Unlike skeletal muscle, which relies almost entirely on fast sodium channels for its action potential, cardiac and some smooth muscles also utilize **slow calcium-sodium channels** (specifically **L-type calcium channels**).
    *   While fast sodium channels open and close in a few thousandths of a second (creating the initial upstroke), the L-type calcium channels are slower to open and **remain open for several tenths of a second** (0.2 to 0.3 seconds). 
    *   The continuous influx of positively charged calcium ions (and some sodium) through these slow channels counteracts early repolarization, maintaining the prolonged state of depolarization.
2.  **Decreased Potassium Permeability**
    *   Immediately after the onset of the action potential, the membrane's permeability to **potassium ions** decreases approximately fivefold. 
    *   This decrease in potassium conductance minimizes the outward leak of positive charges, further preventing the membrane from repolarizing prematurely.
    *   At the end of the plateau, the slow calcium channels finally close, and the potassium channels open widely, allowing a massive efflux of K+ that rapidly returns the cell to its [[resting membrane potential]].

### Phases of an Action Potential with a Plateau (Cardiac Ventricular Fiber)
The classic example of an action potential with a plateau is seen in the ventricular myocyte, which is divided into five distinct phases:

*   **Phase 0 (Rapid Depolarization):** Massive, rapid influx of Na+ through voltage-gated fast sodium channels.
*   **Phase 1 (Initial Repolarization):** Transient outward movement of K+ and the closure of fast Na+ channels, causing a slight "dip" in the potential.
*   **Phase 2 (Plateau Phase):** The sustained phase where the inward movement of Ca2+ (through L-type calcium channels) perfectly balances the outward movement of K+. 
*   **Phase 3 (Final Repolarization):** Closure of Ca2+ channels and a rapid efflux of K+ through delayed rectifier potassium channels.
*   **Phase 4 (Resting Membrane Potential):** The membrane stabilizes at around -90 mV, maintained by the **Na+/K+ ATPase pump** and inward rectifying K+ channels.

> **Mnemonic to remember the phases:** 
> **U**p **E**arly, **P**lease **D**on't **R**est!
> **U**pstroke (Phase 0) -> **E**arly repolarization (Phase 1) -> **P**lateau (Phase 2) -> **D**ownstroke/repolarization (Phase 3) -> **R**esting (Phase 4).

### Physiological Significance of the Plateau
*   **Prolonged Muscle Contraction:** The plateau prolongs the duration of the action potential up to 15 times longer than that of skeletal muscle. The influx of calcium during the plateau directly participates in [[excitation-contraction coupling]], ensuring that the cardiac muscle contraction lasts for a correspondingly long period (0.2 to 0.3 seconds). This provides adequate time for the ventricles to efficiently eject blood into the circulation.
*   **Prevention of Tetanization:** The extended depolarization creates a long **effective refractory period** (ERP). This ensures the muscle cannot be re-stimulated until the current contraction is almost completely over, thereby preventing deadly [[tetanization]] (sustained, fused contractions) of the heart muscle.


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
