---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Excitation
up: 113
---


# Excitation-Contraction Coupling in Skeletal Muscle

## Definition
Excitation-contraction coupling is the physiological process by which an electrical stimulus (an [[action potential]]) on the surface membrane of a muscle fiber is transduced into a mechanical response (muscle contraction). In skeletal muscle, this process fundamentally relies on the precise interaction between the [[sarcolemma]], the [[transverse tubules]] (T tubules), the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] (SR), and the intracellular [[calcium]] ions.

> [!warning] Diagram Alert
> Flowchart illustrating the sequence of events from action potential generation at the motor end plate to the sliding of myofilaments and subsequent relaxation

## Step-by-Step Mechanism

### 1. Excitation and Depolarization
*   **Signal Arrival:** An action potential travels down the motor neuron to the neuromuscular junction (NMJ).
*   **Neurotransmitter Release:** Depolarization of the presynaptic terminal opens voltage-gated calcium channels, leading to the exocytosis of [[acetylcholine]] (ACh) into the [[synaptic cleft]].
*   **End Plate Potential:** ACh binds to nicotinic acetylcholine receptors on the motor end plate, causing an influx of Na+ and generating an [[end plate potential]] (EPP). 
*   **Action Potential Generation:** If the EPP reaches threshold, voltage-gated Na+ channels open, initiating a propagated action potential in the sarcolemma.

### 2. Internal Conduction via T Tubules
*   **Propagation:** The action potential spreads rapidly along the sarcolemma and dives deep into the interior of the muscle fiber via the transverse tubules (T tubules).
*   **Voltage Sensing:** Located within the T tubule membrane are specialized voltage-sensitive proteins known as dihydropyridine receptors (DHPRs).
*   **Conformational Change:** The depolarization of the T tubule causes a mechanical conformational change in the dihydropyridine receptors.

### 3. Calcium Release from the Sarcoplasmic Reticulum
*   **Receptor Interaction:** In skeletal muscle, the dihydropyridine receptors are physically coupled to ryanodine receptors (RyR), which are ligand-gated Ca2+ channels located on the terminal cisternae of the adjacent sarcoplasmic reticulum.
*   **Calcium Efflux:** The physical unplucking of the ryanodine receptors by the activated DHPRs triggers a massive release of stored Ca2+ from the sarcoplasmic reticulum into the sarcoplasm (intracellular fluid).

### 4. Cross-Bridge Cycle and Muscle Contraction
The actual shortening of the sarcomere occurs via the sliding filament theory, driven by the cross-bridge cycle:
1.  **Calcium Binding:** Cytosolic Ca2+ binds to troponin C, a subunit of the troponin complex located on the thin filaments (actin filaments).
2.  **Uncovering Active Sites:** This binding induces a conformational change that rolls the [[tropomyosin]] molecule away from the myosin-binding active sites on the [[actin]] molecules.
3.  **Cross-Bridge Formation:** Energized [[myosin]] heads (which hold ADP and Pi from previous ATP hydrolysis) bind tightly to the exposed active sites on actin, forming cross-bridges.
4.  **Power Stroke:** The myosin head pivots, releasing ADP and inorganic phosphate (Pi). This bending pulls the thin filaments toward the center of the sarcomere (the M-line), resulting in muscle shortening.
5.  **Detachment:** A new molecule of [[adenosine triphosphate]] (ATP) binds to the myosin head, causing its affinity for actin to decrease, leading to cross-bridge detachment.
6.  **Re-cocking:** The myosin ATPase on the myosin head hydrolyzes the ATP into ADP and Pi. The energy released "re-cocks" the myosin head into its energized, ready state. 
*As long as Ca2+ and ATP are present, this cycle repeats, causing the muscle to generate tension.*

> **Mnemonic for Cross-Bridge Cycle:**
> **A P R R** -> **A**ttach (Myosin binds Actin) -> **P**ull (Power stroke) -> **R**elease (ATP binds, Myosin detaches) -> **R**ecock (ATP hydrolysis).

## Muscle Relaxation
Relaxation of the skeletal muscle is an active process that requires energy (ATP):
*   **Calcium Reuptake:** The sarcoplasmic endoplasmic reticulum calcium ATPase (SERCA) pump actively transports Ca2+ from the sarcoplasm back into the sarcoplasmic reticulum against its concentration gradient.
*   **Calcium Storage:** Inside the SR, Ca2+ is bound by storage proteins like calsequestrin.
*   **Site Masking:** As cytosolic Ca2+ levels drop, Ca2+ dissociates from troponin C.
*   **Restoration:** Tropomyosin shifts back to its resting position, covering the myosin-binding sites on actin. 
*   Without cross-bridge formation, the muscle fiber passively returns to its resting length.

## Key Proteins in Excitation-Contraction Coupling

| Protein | Location | Primary Function |
| :--- | :--- | :--- |
| **Dihydropyridine receptor (DHPR)** | Transverse tubules | Voltage sensor that detects T tubule depolarization. |
| **Ryanodine receptor (RyR)** | Sarcoplasmic reticulum | Calcium release channel that floods the sarcoplasm with Ca2+. |
| **Troponin C** | Thin filaments | Binds calcium to initiate the conformational shift of tropomyosin. |
| **Myosin ATPase** | Thick filaments | Hydrolyzes ATP to provide energy for the power stroke and cross-bridge cycle. |
| **SERCA pump** | Sarcoplasmic reticulum | Actively pumps Ca2+ back into the SR to initiate relaxation. |

## Clinical Correlates

### Malignant Hyperthermia
[[Malignant hyperthermia]] is a life-threatening, autosomal dominant genetic disorder involving a defect in the ryanodine receptors (RyR) of the sarcoplasmic reticulum. 
*   **Trigger:** Administration of certain volatile anesthetics (e.g., halothane) or muscle relaxants (e.g., succinylcholine).
*   **Pathophysiology:** The mutant ryanodine receptors become inappropriately activated, leading to uncontrolled, massive release of Ca2+ into the sarcoplasm. 
*   **Clinical Presentation:** Severe muscle rigidity, dramatic increase in metabolic rate, hyperventilation, cellular acidosis, and life-threatening [[hyperthermia]]. 

### Muscle Channelopathies
Mutations in voltage-gated ion channels within the sarcolemma can severely alter excitation-contraction coupling:
*   **Myotonia**: Characterized by delayed muscle relaxation after voluntary contraction. Often caused by mutations in skeletal muscle voltage-gated Na+ channels or Cl- channels.
*   **Congenital myasthenia**: Caused by inheritable defects in channels necessary for signal transmission at the neuromuscular junction, such as mutations in nicotinic acetylcholine receptors.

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
