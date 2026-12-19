---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Contraction
up: 88
---

# Walk-Along Mechanism of Contraction

### Walk-Along (Cross-Bridge) Mechanism of Contraction

The walk-along mechanism (also known as the sliding filament theory or cross-bridge cycle) explains how the molecular interaction between thick and thin myofilaments generates tension and shortens the sarcomere to produce [[Mechanism of Skeletal Muscle Contraction|muscle contraction]]. 

> [!warning] Diagram Alert
> flowchart showing the sequential steps of the cross bridge cycle including atp binding hydrolysis and calcium dependent actin interaction

#### Key Molecular Players
*   **[[Myosin]] (Thick Filament):** Functions as the motor protein. Each myosin molecule features a long tail and a globular myosin head that possesses intrinsic myosin ATPase activity and an actin-binding site.
*   **[[Actin]] (Thin Filament):** A helical polymer of globular actin (G-actin) molecules, each containing an active site for myosin attachment.
*   **[[Tropomyosin]]:** A regulatory filamentous protein that wraps around the actin filament. In a resting state, it physically blocks the actin active sites, preventing myosin-actin interaction.
*   **[[Cardiac troponins|Troponin]]:** A complex of three regulatory proteins attached to tropomyosin. Specifically, Troponin C acts as the calcium sensor that initiates contraction.
*   **[[Adenosine triphosphate]] (ATP):** Provides the necessary chemical energy to fuel the mechanical work and allows for the detachment of the cross-bridge.
*   **[[Calcium|Calcium ions]] (Ca2+):** The intracellular trigger that unmasks the binding sites on actin.

#### Step-by-Step Sequence of the Walk-Along Mechanism
The contraction cycle occurs rapidly and repeatedly as long as cytosolic calcium remains elevated and sufficient ATP is available. 

1.  **Resting State (The "Cocked" Phase)**
    *   Prior to contraction, the myosin head is in a high-energy, perpendicular ("cocked") position. 
    *   It holds a partially hydrolyzed ATP molecule in the form of bound Adenosine Diphosphate and inorganic phosphate (Pi).
    *   Interaction cannot occur because the tropomyosin strand covers the actin active sites.
2.  **Exposure of Active Sites**
    *   An action potential triggers the release of calcium ions from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] into the sarcoplasm. 
    *   Free calcium ions bind to Troponin C, causing a conformational change in the troponin-tropomyosin complex. This pulls tropomyosin deep into the actin groove, exposing the actin active sites.
3.  **Cross-Bridge Formation (Coupling)**
    *   With the active sites exposed, the energized myosin head immediately binds to the actin filament, forming a cross-bridge.
4.  **The Power Stroke (Pulling)**
    *   Binding to actin induces a conformational change in the myosin head, causing it to tilt or bend toward the hinge of the myosin arm. 
    *   This tilt provides the mechanical **power stroke**, dragging the thin filament toward the center (M-line) of the sarcomere. Each power stroke shortens the sarcomere by approximately 10 nm.
    *   During this tilting motion, the bound ADP and inorganic phosphate (Pi) are released into the sarcoplasm.
5.  **Detachment**
    *   Once the power stroke is complete, the myosin head remains tightly bound to actin until a new ATP molecule binds to the empty nucleotide-binding site on the myosin head.
    *   The binding of new ATP dramatically decreases the affinity of myosin for actin, causing the cross-bridge to detach.
6.  **Re-Cocking of the Myosin Head**
    *   The intrinsic myosin ATPase immediately cleaves the newly bound ATP into ADP and inorganic phosphate.
    *   The energy released from this hydrolysis is used to "re-cock" the myosin head back to its high-energy, perpendicular position, ready to begin the next cycle.

*Mnemonic to remember the sequence of the cross-bridge cycle:*
**C**razy **C**ats **P**lay **D**uring **R**ecess
*   **C**ocked (Resting, energized state with ADP+Pi)
*   **C**oupling (Ca2+ binds, Myosin attaches to Actin)
*   **P**ower stroke (Myosin head bends, pulling Actin, releasing ADP+Pi)
*   **D**etachment (New ATP binds, Myosin releases Actin)
*   **R**ecocking (ATP hydrolyzed, head returns to energized state)

#### Summary of the Myosin-Nucleotide Complex States

| Cycle Phase | State of the Myosin Head | Nucleotide Bound | Interaction with Actin |
| :--- | :--- | :--- | :--- |
| **Resting State** | Cocked (high-energy) | ADP + inorganic phosphate | Blocked by tropomyosin |
| **Coupling** | Cocked (high-energy) | ADP + inorganic phosphate | Strongly bound (forming cross-bridge) |
| **Power Stroke** | Tilted (low-energy) | None (Released during stroke) | Strongly bound |
| **Detachment** | Tilted (low-energy) | ATP | Detached |
| **Re-cocking** | Returning to cocked state | ADP + inorganic phosphate | Detached |

#### Applied Clinical Physiology
*   **Rigor Mortis:** Several hours after death, cellular ATP stores are completely depleted. Without ATP to bind to the myosin head, the myosin cross-bridges cannot detach from the actin filament. The muscles enter a state of severe, continuous rigidity known as rigor mortis, which persists until the muscle proteins undergo autolysis and degradation.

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
