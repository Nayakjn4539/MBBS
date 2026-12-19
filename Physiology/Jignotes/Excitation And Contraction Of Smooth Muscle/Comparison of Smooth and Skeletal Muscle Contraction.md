---
status: pending
tags: []
subject: Physiology
topic: Excitation And Contraction Of Smooth Muscle
up: 121
---

# Comparison of Smooth and Skeletal Muscle Contraction

#### 1. Morphological and Structural Differences
The structural arrangement of the contractile apparatus and cellular organelles differs significantly between skeletal muscle and smooth muscle.

| Feature | Skeletal Muscle | Smooth Muscle |
| :--- | :--- | :--- |
| **Striations** | Present (organized sarcomeres) | Absent (scattered myofilaments) |
| **Nucleus** | Multinucleated, peripherally placed | Uninucleated, centrally placed |
| **T-Tubules** | Present (located at A-I junction) | Absent (replaced by [[caveolae]]) |
| **Control** | Voluntary (somatic nervous system) | Involuntary ([[autonomic nervous system]]) |
| **Cell Shape** | Long, cylindrical | Spindle-shaped with tapering ends |
| **Anchoring Structures**| Z-lines | Dense bodies |

#### 2. Neuromuscular Junction and Innervation
*   **Skeletal Muscle:** Innervated by large alpha motor neurons that form a highly specialized and structured neuromuscular junction known as the motor end plate. The neurotransmitter is exclusively [[acetylcholine]].
*   **Smooth Muscle:** Lacks highly structured end plates. Autonomic nerve fibers branch diffusely on top of a sheet of muscle fibers and contain varicosities (bulbous enlargements) that release neurotransmitters (e.g., acetylcholine, [[norepinephrine]]) into the matrix. 

#### 3. Electrical Properties and Action Potentials
*   **Skeletal Muscle:** Action potentials are true "all-or-none" spike potentials lasting 1 to 5 milliseconds. The resting membrane potential is stable at approximately −90 mV. There are no [[gap junctions]] (each fiber contracts independently).
*   **Smooth Muscle:** Membrane potentials fluctuate and are highly variable (−30 mV to −70 mV). Electrical activity can manifest as spike potentials, action potentials with plateaus, or slow waves (pacemaker potentials). Single-unit smooth muscles function as a syncytium due to the presence of numerous gap junctions that allow rapid ion exchange between cells.

#### 4. Excitation-Contraction Coupling (Molecular Mechanism)
The molecular trigger for contraction represents the most profound difference between the two muscle types.

**Skeletal Muscle Contraction (Thin-Filament Regulated):**
1. An action potential travels down the T-tubules, opening dihydropyridine receptors which mechanically open ryanodine receptors on the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] (SR).
2. [[Calcium]] is released entirely from the intracellular SR.
3. Calcium binds to [[Cardiac troponins|Troponin C]] on the thin filament.
4. This causes a conformational change that moves [[tropomyosin]] out of the way, exposing the [[myosin]] binding sites on [[actin]].
5. Myosin binds to actin, forming cross-bridges and initiating the power stroke.

**Smooth Muscle Contraction (Thick-Filament Regulated):**
1. Calcium enters the cell primarily from the extracellular fluid (ECF) via voltage-gated or ligand-gated channels, which induces secondary release from the SR.
2. Smooth muscle lacks [[troponin]]. Instead, calcium binds to the regulatory protein [[calmodulin]].
3. The calcium-calmodulin complex activates an enzyme called [[myosin light chain kinase]] (MLCK).
4. MLCK phosphorylates the regulatory light chain of the myosin head.
5. Phosphorylation activates the myosin cross-bridges to bind with actin and initiate contraction.
6. Relaxation requires the dephosphorylation of the myosin head by the enzyme [[myosin phosphatase]].

> [!warning] Diagram Alert
> flowchart comparing excitation contraction coupling and calcium utilization in skeletal vs smooth muscle

> **Mnemonic for Smooth Muscle Contraction:**
> **C**alcium **C**alls **M**y **L**ittle **K**inase
> (**C**alcium binds **C**almodulin, activating **M**yosin **L**ight-chain **K**inase)

#### 5. Mechanical and Contractile Properties
*   **Speed of Contraction:** Skeletal muscle contracts and relaxes rapidly. Smooth muscle contracts very slowly and its cross-bridge cycling rate is much lower.
*   **Energy Utilization:** Smooth muscle requires significantly less [[Adenosine Triphosphate|ATP]] to maintain the same amount of tension as skeletal muscle.
*   **Latch-Bridge Mechanism:** A unique property of smooth muscle where dephosphorylated myosin cross-bridges remain attached to actin for prolonged periods. This allows smooth muscle to maintain sustained, high-tension contractions (tonus) with minimal energy expenditure.
*   **Length-Tension Relationship & Plasticity:** Skeletal muscle has a strict length-tension curve and optimal resting length due to its highly organized sarcomeres. Smooth muscle exhibits **plasticity**—the ability to accommodate varying lengths while still maintaining the ability to contract effectively (e.g., expansion of the urinary bladder or uterus).

#### 6. Fatigue
*   **Skeletal Muscle:** Prone to [[muscle fatigue]] rapidly, especially during intense anaerobic exercise due to the accumulation of metabolites (e.g., lactic acid) and depletion of ATP and glycogen.
*   **Smooth Muscle:** Highly resistant to fatigue. Because of the latch-bridge mechanism and low energy requirements, it can maintain continuous tonic contractions for hours or days without tiring.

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
