---
status: pending
tags: []
subject: Physiology
topic: Excitation And Contraction Of Smooth Muscle
up: 120
---

# Smooth Muscle Contraction

### Basics of Smooth Muscle Contraction
Unlike skeletal muscle, smooth muscle is an involuntary, non-striated muscle that lacks highly organized sarcomeres and Z-lines. Instead, its [[actin]] and [[myosin]] filaments are anchored to dense bodies. Contraction in smooth muscle is primarily thick-filament regulated and depends entirely on the phosphorylation of the myosin head, utilizing a unique set of regulatory proteins where [[calmodulin]] takes the place of [[troponin]]. 

### Sources of Intracellular Calcium
The trigger for smooth muscle contraction is an elevation in cytosolic [[calcium]] levels. Unlike skeletal muscle, smooth muscle relies heavily on extracellular sources of calcium.

*   **[[Extracellular Fluid]] (ECF):** The primary source of calcium. Influx occurs via voltage-gated Ca2+ channels (activated by depolarization) or ligand-gated Ca2+ channels (activated by hormones/neurotransmitters).
*   **Sarcoplasmic Reticulum (SR):** The intracellular store of calcium. Release is triggered by second messengers like Inositol 1,4,5-trisphosphate (IP3) binding to IP3 receptors, or via calcium-induced calcium release mediated by Ryanodine receptors (RYR).

### Steps of Excitation-Contraction Coupling
> [!warning] Diagram Alert
> Flowchart showing the sequence of smooth muscle contraction, highlighting calcium influx, calmodulin binding, MLCK activation, and myosin phosphorylation

1.  **Calcium Influx:** An electrical, chemical (hormones/neurotransmitters), or mechanical stimulus (stretch) causes an increase in cytosolic calcium.
2.  **Calmodulin Binding:** Four calcium ions bind to one molecule of the regulatory protein calmodulin (CaM) to form a highly active calcium-calmodulin complex.
3.  **MLCK Activation:** The calcium-calmodulin complex binds to and activates the enzyme [[Myosin Light Chain Kinase]] (MLCK).
4.  **Myosin Phosphorylation:** Activated MLCK utilizes one molecule of [[adenosine triphosphate]] (ATP) to phosphorylate the regulatory light chain on the myosin head.
5.  **Cross-Bridge Formation:** Phosphorylation dramatically increases the myosin ATPase activity. The energized myosin head can now bind to the actin filament.
6.  **Contraction:** The myosin cross-bridges slide along the actin filaments, creating muscle tension and cellular shortening.

*Mnemonic to remember the steps of smooth muscle contraction:* 
**C**alcium **C**atches **M**LCK, **P**roducing **A**ctive **C**ontraction!
*   **C**alcium (influx into cytosol)
*   **C**almodulin (complex formation)
*   **M**LCK (activation of the kinase)
*   **P**hosphorylation (of the myosin light chain)
*   **A**ctin (binding of myosin to actin)
*   **C**ontraction (cross-bridge cycling)

### Mechanism of Relaxation
Relaxation of smooth muscle is an active process that requires the removal of calcium and the dephosphorylation of myosin.

1.  **Calcium Removal:** 
    *   Pumped back into the sarcoplasmic reticulum by the SERCA pump (Ca++ ATPase).
    *   Extruded out of the cell into the ECF via the Na+-Ca++ exchanger and a sarcolemmal Ca++ ATPase.
2.  **Complex Dissociation:** As cytosolic calcium drops, it dissociates from calmodulin, which inactivates MLCK.
3.  **Myosin Dephosphorylation:** The enzyme Myosin Light Chain Phosphatase (MLCP) continuously removes the phosphate group from the myosin light chain.
4.  **Detachment:** Without phosphorylation, myosin ATPase activity drops, the cross-bridges detach, and the muscle relaxes. 

### The Latch-Bridge Mechanism
smooth muscle possesses a unique property that allows it to maintain a sustained, tonic contraction for long periods (e.g., maintaining [[blood pressure]] or sphincter tone) while consuming very little energy.

*   **Definition:** A state where dephosphorylated myosin cross-bridges remain attached to actin.
*   **Mechanism:** If the myosin head is dephosphorylated by Myosin Light Chain Phosphatase *while* it is still attached to actin, the detachment rate of the cross-bridge becomes extremely slow.
*   **Significance:** This creates a "latch" state where muscle tension is maintained continuously without the need for repeated ATP hydrolysis.

### Comparison of Muscle Contraction Mechanisms

| Feature | Smooth Muscle | Skeletal Muscle |
| :--- | :--- | :--- |
| **Major Calcium Source** | Extracellular Fluid and Sarcoplasmic Reticulum | Almost entirely Sarcoplasmic Reticulum |
| **Calcium Binding Target** | Calmodulin | [[Cardiac troponins\|Troponin C]] |
| **Primary Regulatory Enzyme** | Myosin Light Chain Kinase (MLCK) | None required for cross-bridge attachment |
| **Site of Regulation** | Thick filament regulated (myosin phosphorylation) | Thin filament regulated (tropomyosin movement) |
| **Energy Consumption** | Low (utilizes latch-bridge mechanism) | High |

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
