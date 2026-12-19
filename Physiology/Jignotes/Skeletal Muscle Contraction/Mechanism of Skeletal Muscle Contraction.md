---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Contraction
up: 83
---

# Mechanism of Skeletal Muscle Contraction

The mechanism of skeletal muscle contraction is best explained by the **Sliding Filament Theory** (proposed by Andrew Fielding Huxley in 1954). According to this theory, contraction occurs due to the sliding of thin [[actin]] filaments over thick [[myosin]] filaments, which pulls the Z lines closer together and shortens the sarcomere.

> [!warning] Diagram Alert
> overlapping thick and thin filaments in a relaxed versus contracted sarcomere showing the sliding filament theory

#### 1. [[Excitation-Contraction Coupling]]
Excitation-contraction coupling is the physiological process by which an electrical stimulus (action potential) is converted into a mechanical response (contraction).

*   **Action Potential Arrival:** An [[action potential]] arrives at the neuromuscular junction, causing the release of [[acetylcholine]] (ACh) from the presynaptic motor neuron into the synaptic cleft.
*   **Generation of End Plate Potential:** ACh binds to nicotinic receptors on the motor end plate, causing an influx of $Na^+$ and generating an [[end plate potential]] that triggers an action potential in the [[sarcolemma]].
*   **Propagation Down T-Tubules:** The action potential travels along the sarcolemma and plunges deep into the muscle fiber via the [[transverse tubules]] (T tubules).
*   **Receptor Interaction:** Depolarization of the T tubules activates voltage-sensing dihydropyridine receptors (DHPRs).
*   **Calcium Release:** The conformational change in DHPRs mechanically opens ryanodine receptors (RyR) on the adjacent terminal cisternae of the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] (SR).
*   **Flooding the Sarcoplasm:** Massive amounts of [[calcium]] ($Ca^{2+}$) rapidly diffuse out of the sarcoplasmic reticulum and into the sarcoplasm, bathing the myofibrils.

> [!warning] Diagram Alert
> mechanism of excitation-contraction coupling showing the T-tubule, DHPR, RyR, and Sarcoplasmic reticulum

#### 2. Role of the Regulatory Proteins
To understand the interaction between actin and myosin, the role of the regulatory proteins on the thin filament must be defined:
*   **[[Tropomyosin]]:** In a relaxed state, this fibrous protein wraps around the actin filament, covering the active myosin-binding sites.
*   **Troponin Complex:** Consists of three subunits:
    *   *Troponin I:* **I**nhibits the actin-myosin interaction.
    *   *Troponin T:* Tethers the complex to **T**ropomyosin.
    *   *Troponin C:* Binds **C**alcium.

> **Mnemonic for Troponin Subunits:**
> **I** = **I**nhibits binding.
> **T** = Ties to **T**ropomyosin.
> **C** = Catches **C**alcium.

#### 3. The Cross-Bridge Cycle (Walk-Along or Ratchet Theory)
When sarcoplasmic $Ca^{2+}$ levels rise, $Ca^{2+}$ binds to [[Cardiac troponins|Troponin C]]. This causes a conformational change that pulls tropomyosin deep into the groove of the actin double helix, exposing the active sites. The muscle is now ready to contract through a 4-step cycle:

1.  **Attachment (Cross-Bridge Formation):** The energized myosin head (carrying ADP and inorganic phosphate, $P_i$) binds firmly to the exposed active site on the actin filament.
2.  **Power Stroke:** The release of $P_i$ and ADP causes the myosin head to pivot or bend towards the center of the sarcomere (the M-line). This bending physically pulls the actin filament along with it.
3.  **Detachment:** A new molecule of [[adenosine triphosphate]] (ATP) binds to the myosin head. This binding severely decreases the affinity of myosin for actin, causing the cross-bridge to detach. 
4.  **Re-cocking (Energizing the Myosin Head):** The myosin ATPase on the myosin head immediately hydrolyzes the newly bound ATP into ADP and $P_i$. The energy released from hydrolysis is used to "re-cock" the myosin head back to its high-energy, perpendicular resting state, ready for the next cycle.

*Note: The cycle continues repeatedly as long as calcium remains elevated and ATP is available.*

> [!warning] Diagram Alert
> the four steps of the cross-bridge cycle and ATP hydrolysis

#### 4. Structural Changes in the Sarcomere During Contraction
As millions of cross-bridges cycle simultaneously, the thin filaments are pulled toward the center of the sarcomere. 

| Sarcomere Band/Line | Structural Change During Contraction |
| :--- | :--- |
| **Z lines** | Come closer together (overall sarcomere length shortens). |
| **I band (Isotropic)** | Shortens significantly. |
| **H zone (Hensen's)** | Shortens and may completely disappear. |
| **A band (Anisotropic)** | **Remains constant** in length. |

> **Mnemonic for Sarcomere Changes:**
> **A** band = **A**lways the same length.
> **I** band = **I**tsy-bitsy (gets smaller).
> **H** zone = **H**ides (disappears).
> **Z** lines = **Z**ip together.

#### 5. Mechanism of [[Excitation-Contraction Coupling#Muscle Relaxation|Muscle Relaxation]]
Relaxation is an **active process** (requires ATP). 
*   Once the neural stimulus stops, acetylcholinesterase degrades ACh at the neuromuscular junction, ending the muscle action potential.
*   The SERCA pump (Sarcoplasmic Endoplasmic Reticulum Calcium ATPase) actively pumps $Ca^{2+}$ back into the sarcoplasmic reticulum against its concentration gradient.
*   Within the SR, $Ca^{2+}$ is bound by the calcium-binding protein calsequestrin, helping to store large amounts of calcium.
*   As cytosolic $Ca^{2+}$ levels fall, $Ca^{2+}$ dissociates from Troponin C.
*   Tropomyosin slides back over the active sites on actin, preventing further cross-bridge formation. The muscle passively returns to its resting length.

#### 6. Applied Physiology & Clinical Correlates

*   **Rigor Mortis:** Several hours after death, cellular ATP is completely depleted. Without ATP, the myosin head cannot detach from actin, and the SERCA pump cannot pump $Ca^{2+}$ back into the SR. The muscle remains locked in a state of rigid contracture until muscle proteins begin to undergo autolysis (cellular degradation).
*   **[[Malignant Hyperthermia]]:** A potentially fatal genetic condition triggered by certain anesthetics (e.g., halothane) and the muscle relaxant succinylcholine. It is caused by a mutated, leaky ryanodine receptor (RyR) in the SR, leading to massive, unregulated release of calcium. This causes sustained, widespread muscle contraction, generating extreme heat, [[Metabolic Acidosis|lactic acidosis]], and rapid depletion of ATP.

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
