---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 142
---

# Excitation-Contraction Coupling 1

### Excitation-Contraction Coupling in Cardiac Muscle

**[[Excitation-contraction coupling]]** refers to the precise physiological mechanism by which an electrical [[action potential]] translates into the mechanical contraction of the myocardium. Because the heart must beat continuously and synchronously to pump blood efficiently, this process is highly regulated and heavily dependent on intracellular and extracellular [[calcium]] levels.

> [!warning] Diagram Alert
> flowchart showing the sequence of excitation-contraction coupling in cardiac muscle from action potential propagation to calcium release and subsequent muscle contraction

#### The "On" Switch: Steps of Cardiac Muscle Contraction
The sequence of events leading to the contraction of a cardiac muscle fiber operates via a unique mechanism:

1. **Signal Propagation:** A wave of excitation (the action potential) spreads rapidly along the [[sarcolemma]] from cell to cell via [[gap junctions]] and travels deep into the interior of the cardiac muscle cell along the membranes of the T tubules. 
2. **Extracellular Calcium Influx:** During the plateau phase (Phase 2) of the action potential, the permeability of the sarcolemma to Ca2+ drastically increases. Extracellular Ca2+ flows down its electrochemical gradient into the cell through voltage-gated L-type calcium channels (also known as dihydropyridine receptors) located on the sarcolemma and T tubules.
3. **Calcium-induced calcium release (CICR):** The entry of this relatively small amount of extracellular Ca2+ acts as a critical trigger. It binds to and opens ryanodine receptors (RyR) located on the adjacent [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] (SR). This causes a massive, rapid release of stored Ca2+ from the sarcoplasmic reticulum into the sarcoplasm.
4. **Binding to the Thin Filament:** The sudden elevation in cytosolic Ca2+ concentration allows Ca2+ to bind to troponin C on the thin filaments.
5. **Exposure of Binding Sites:** The binding of Ca2+ induces a conformational change in the troponin-tropomyosin complex, causing [[tropomyosin]] to slip into the groove of the [[actin]] filament. This uncovers the myosin binding sites on the actin molecules.
6. **Cross-Bridge Cycling and Power Stroke:** Energized [[myosin]] heads (which have already partially hydrolyzed [[adenosine triphosphate]]) bind to the exposed sites on actin. The myosin heads undergo a ratchet action (power stroke), releasing adenosine diphosphate and inorganic phosphate, and pulling the thin filaments toward the center of the sarcomere to generate [[Mechanism of Skeletal Muscle Contraction|muscle contraction]]. 

#### The "Off" Switch: Mechanisms of Cardiac Relaxation
For the heart to fill with blood during diastole, the cardiac muscle must completely relax. Relaxation is an active process that requires the prompt removal of Ca2+ from the sarcoplasm.

*   **SERCA Pump Activity:** The majority of cytosolic Ca2+ is actively pumped back into the sarcoplasmic reticulum by an ATP-dependent transporter called the sarcoplasmic endoplasmic reticulum Ca2+ ATPase (SERCA). 
*   **Regulation by Phospholamban:** The action of the SERCA pump is regulated by the protein phospholamban (PLN). In its unphosphorylated state, phospholamban inhibits SERCA, slowing relaxation. (When phosphorylated by sympathetic stimulation, this inhibition is lifted, speeding up heart relaxation).
*   **Extrusion to Extracellular Fluid:** The remaining Ca2+ is extruded from the cell across the sarcolemma primarily by the Na+-Ca2+ exchanger (NCX), which couples the outward movement of 1 Ca2+ ion to the inward movement of 3 Na+ ions. A secondary sarcolemmal Ca2+ pump also assists in removing Ca2+.

#### Differences Between Cardiac and Skeletal Muscle Excitation-Contraction

| Feature | Cardiac Muscle | [[Physiological Anatomy of Skeletal Muscle\|Skeletal Muscle]] |
| :--- | :--- | :--- |
| **Source of Calcium** | Requires both extracellular Ca2+ influx and SR Ca2+ release. | Relies almost entirely on intracellular Ca2+ released from the SR. |
| **Mechanism of SR Ca2+ Release** | Chemical coupling: Relies on calcium-induced calcium release (CICR). | Mechanical coupling: Physical interaction between dihydropyridine receptors and ryanodine receptors. |
| **T-Tubule Location** | Positioned at the Z lines. | Positioned at the A-I junctions. |
| **Tetanization** | Cannot be tetanized due to a long [[Refractory Period\|absolute refractory period]]. | Can be tetanized to produce a sustained contraction. |

#### Applied Physiology: Cardiac Glycosides (Digitalis)
Drugs such as ouabain and other digitalis glycosides are commonly used to treat a failing heart because they increase the strength of cardiac contraction (positive inotropic effect). 
*   **Mechanism:** These drugs inhibit the Na+-K+ ATPase pump on the sarcolemma of the cardiomyocytes.
*   **Result:** This inhibition leads to a buildup of intracellular Na+. The decreased Na+ concentration gradient reduces the driving force for the Na+-Ca2+ exchanger (NCX). 
*   **Clinical Effect:** Consequently, less Ca2+ is transported out of the cell, leading to higher intracellular Ca2+ stores in the sarcoplasmic reticulum. Upon the next action potential, a greater amount of Ca2+ is released, producing a much stronger muscle contraction.

*Mnemonic to remember the relaxation phase transporters:*
**S**ERCA **S**tores, **N**CX **N**avigates (Ca2+ out of the cell)!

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
