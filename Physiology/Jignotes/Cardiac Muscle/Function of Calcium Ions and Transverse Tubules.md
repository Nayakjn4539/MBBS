---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 143
---

# Function of Calcium Ions and Transverse Tubules

### Excitation-Contraction Coupling in Cardiac Muscle

The mechanism by which an [[action potential]] triggers the contraction of cardiac muscle cells is termed [[excitation-contraction coupling]]. In the heart, this process relies heavily on both extracellular calcium and the intracellular storage of calcium, coordinated by a highly specialized membrane system.

> [!warning] Diagram Alert
> Flowchart illustrating the steps of excitation-contraction coupling in cardiac muscle, showing the action potential traveling down a T tubule, calcium influx via L-type channels, calcium-induced calcium release from the SR, and subsequent cross-bridge formation.

#### Role of Transverse Tubules (T Tubules)
The [[transverse tubules]] (T tubules) are deep invaginations of the [[sarcolemma]] (cell membrane) that allow surface electrical signals to penetrate deep into the interior of the cardiac muscle cell.
*   **Anatomic Location:** In cardiac muscle, the T tubules are positioned at the Z lines of the sarcomere, whereas in mammalian skeletal muscle, they are located at the A-I junctions.
*   **Structural Differences:** The connections between the T tubules and the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] (SR) are less dense and not as highly developed in the heart as they are in skeletal muscle.
*   **Signal Propagation:** When a cardiac action potential spreads along the sarcolemma, it rapidly travels down the T tubules, ensuring that the electrical signal reaches the core of the muscle fiber almost instantly. 

#### Function of Calcium Ions (Ca2+) and Calcium-Induced Calcium Release (CICR)
The defining characteristic of cardiac muscle contraction is its absolute dependence on the influx of extracellular calcium ions to trigger a larger release of intracellular calcium. This cascade is known as calcium-induced calcium release (CICR).

1. **Calcium Influx:** During the plateau phase (Phase 2) of the cardiac action potential, membrane depolarization opens voltage-gated, L-type calcium channels (also known as dihydropyridine receptors or DHPRs) located in the sarcolemma and T tubules. Extracellular calcium ions flow down their electrochemical gradient into the [[cytosol]].
2. **Triggering the Sarcoplasmic Reticulum:** The initial influx of calcium is relatively small but crucial. It binds to and activates the ryanodine receptors (RyR) located on the adjacent membrane of the sarcoplasmic reticulum (the heart's internal calcium store).
3. **Massive Calcium Release:** Activation of the ryanodine receptors causes the sarcoplasmic reticulum to rapidly release a large burst of calcium ions into the myoplasm (calcium sparks).

#### Molecular Mechanism of Contraction
Once cytosolic calcium levels are highly elevated, the interaction between the contractile proteins [[actin]] and [[myosin]] is initiated. 
*   **Thin Filament Regulation:** At low intracellular calcium concentrations, myosin binding sites on the actin filaments are blocked by the troponin-tropomyosin complex.
*   **Calcium Binding:** The released calcium ions bind specifically to troponin C. 
*   **Conformational Change:** This binding induces a conformational change that pulls [[tropomyosin]] deeper into the groove of the actin strand, exposing the myosin binding sites.
*   **Power Stroke (Cross-Bridge Cycle):** The energized myosin heads bind to the exposed sites on actin. Upon the release of adenosine diphosphate (ADP) and inorganic phosphate (Pi), the myosin head pivots, pulling the thin filaments toward the center of the sarcomere. The binding of a new [[adenosine triphosphate]] (ATP) molecule allows the myosin head to detach and reset for another cycle.

#### Mechanism of Cardiac Muscle Relaxation
Relaxation of the cardiac muscle requires the active, rapid removal of calcium ions from the cytosol to allow the troponin-tropomyosin complex to re-block the actin binding sites.
*   **Reuptake into the SR:** The majority of cytosolic calcium (about 80%) is pumped back into the sarcoplasmic reticulum by an ATP-dependent pump known as SERCA (sarcoplasmic/endoplasmic reticulum Ca2+-ATPase). This pump is regulated by the protein phospholamban.
*   **Extrusion to the Extracellular Fluid:** The remaining calcium is removed from the cell primarily by the sodium-calcium exchanger (NCX) on the sarcolemma, which utilizes the inward sodium gradient to push calcium out (a form of secondary active transport), and to a lesser extent by a sarcolemmal Ca2+-ATPase.

> **Mnemonic for Cardiac Calcium Handling: E-C-C-R**
> *   **E**ntry: Extracellular Ca2+ enters via L-type channels (DHPR).
> *   **C**ICR: Ca2+-Induced Ca2+ Release from the SR via RyR.
> *   **C**ontraction: Ca2+ binds to Troponin C, causing actin-myosin cross-bridging.
> *   **R**emoval: Relaxation occurs as Ca2+ is removed by SERCA and NCX.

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
