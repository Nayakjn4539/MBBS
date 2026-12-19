---
status: pending
tags: []
subject: Physiology
topic: Excitation And Contraction Of Smooth Muscle
up: 122
---

# Latch Mechanism and Stress-Relaxation

### Overview of Smooth Muscle Excitation-Contraction Coupling

Unlike skeletal or cardiac muscle, `smooth muscle lacks organized `sarcomeres and troponin. Instead, the contraction process relies heavily on the phosphorylation of myosin and specific intracellular proteins.

1. **Initiation**: [[Calcium]] enters the `sarcoplasm through `voltage-gated calcium channels, `ligand-gated calcium channels, or is released from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] (via `inositol 1,4,5-trisphosphate or `ryanodine receptors).
2. **Binding**: Intracellular `calcium` binds to [[calmodulin]] (a calcium-binding protein), forming a calcium-calmodulin complex.
3. **Enzyme Activation**: This complex activates [[myosin light chain kinase]] (MLCK).
4. **Phosphorylation**: Active `MLCK phosphorylates the `myosin regulatory light chain.
5. **Cross-Bridge Cycling**: Phosphorylated [[myosin]] binds to [[actin]], initiating the cross-bridge cycle and resulting in [[Mechanism of Skeletal Muscle Contraction|muscle contraction]].
6. **Relaxation**: [[Myosin phosphatase]] dephosphorylates the `myosin head, leading to detachment from `actin` and [[Excitation-Contraction Coupling#Muscle Relaxation|muscle relaxation]].

> [!warning] Diagram Alert
> flowchart showing smooth muscle excitation-contraction coupling from calcium entry to cross-bridge cycling and relaxation

---

### The Latch Mechanism

The **latch mechanism** (or latch state) is a unique property of `smooth muscle`that allows it to maintain prolonged, tonic contraction with extremely low energy expenditure. This is highly advantageous for structures that must maintain constant`vascular tone or structural integrity over long periods, such as [[blood vessels]] and `sphincters.

#### Pathophysiology of the Latch State

- **Enzymatic Balance:** The frequency of `cross-bridge cycling is directly dependent on the simultaneous activities of `myosin light chain kinase`and`myosin phosphatase`.
- **Decreased Enzyme Activity:** As the activation of both of these enzymes decreases, the cycling frequency of the `myosin heads significantly drops.
- **Prolonged Attachment:** Despite the drop in cycling rate, the deactivation of the enzymes allows the `myosin heads` to remain attached to the `actin filament for a much longer proportion of the cycling period.
- **Energy Conservation:** Because the `myosin heads` detach very slowly, continuous tension is maintained. [[Adenosine Triphosphate|ATP]] is only consumed when a head detaches and re-attaches. Consequently, `ATP`utilization can fall to less than 1/300th of the rate required by`skeletal muscle for the same sustained force.

**Mnemonic for Latch Mechanism:**
**LATCH**
**L**ow **A**TP consumption
**T**ension is maintained
**C**ross-bridge cycling slows down
**H**igh holding force (sustained contraction)

---

### Stress-Relaxation (Plasticity)

**Stress-relaxation** (and its counterpart, reverse stress-relaxation) refers to the ability of `visceral smooth muscle to adjust its resting length in response to stretch without significantly altering its internal [[transmural pressure]] or resting tension. This property is frequently referred to as `plasticity.

#### Mechanism and Clinical Significance

- **Stretch Response:** When a hollow organ (e.g., the [[urinary bladder]] or `stomach) is abruptly filled, the `smooth muscle` wall is stretched, leading to an immediate spike in tension and internal pressure.
- **Accommodation (Stress-Relaxation):** Within seconds to minutes, the `smooth muscle fibers yield and rearrange their `myofilaments. The tension gradually returns almost to its original baseline level, even though the `muscle fibers are now elongated. This allows the organ to accommodate large volumes without a massive increase in pressure.
- **Emptying Response (Reverse Stress-Relaxation):** When the volume within the organ is suddenly decreased (e.g., emptying the bladder), the pressure drastically drops. However, the `smooth muscle` shortens and re-establishes its `basal tone within moments, returning the pressure to its baseline level.

> [!warning] Diagram Alert
> line graph showing an initial spike in pressure followed by a gradual return to baseline representing stress-relaxation in a hollow organ

---

### Comparing Latch Mechanism and Stress-Relaxation

| Feature                  | Latch Mechanism                                                                                     | Stress-Relaxation (Plasticity)                                                      |
| :----------------------- | :-------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------- |
| **Primary Function**     | Sustained `muscle contraction` with minimal energy loss                                             | Accommodation to stretch without altering organ pressure                            |
| **Energy Consumption**   | Highly efficient; severely reduced `ATP` usage                                                      | Not primarily a metabolic conservation mechanism                                    |
| **Underlying Mechanism** | Reduced detachment rate of `myosin cross-bridges due to decreased `phosphatase and `kinase activity | Rearrangement of `myofilaments` and sliding of `actin` and `myosin` over each other |
| **Target Structures**    | Primarily `vascular smooth muscle, `sphincters`                                                     | Primarily hollow viscera (e.g., `stomach`, `intestines, `urinary bladder`)      |
| **Clinical Relevance**   | Maintenance of [[blood pressure]] via `vascular tone`                                               | Prevention of `organ rupture and allowing reservoir storage capacity                |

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
