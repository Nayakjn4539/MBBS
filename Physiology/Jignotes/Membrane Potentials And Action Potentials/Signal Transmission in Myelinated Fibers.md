---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 73
---

# Signal Transmission in Myelinated Fibers

### Structural Organization of Myelinated Fibers
Signal transmission in myelinated nerves relies on a highly specialized structural organization that allows for rapid communication over long distances. 

*   **Axon Core:** The central core of a myelinated nerve fiber is the axon (or axis cylinder), which is filled with a viscid intracellular fluid called axoplasm. 
*   **Myelin Sheath:** Surrounding the axon is a thick lipid-rich layer called the myelin sheath, which acts as a powerful electrical insulator. 
*   **Myelin-Forming Cells:** The myelin sheath is synthesized and deposited by [[Leprosy|Schwann cells]] in the [[peripheral nervous system]] and by oligodendrocytes in the [[central nervous system]].
*   **[[Sphingomyelin]]:** The cellular membranes of these glial cells contain sphingomyelin, which provides the excellent insulating properties that prevent free flow of ions across the axonal membrane.
*   **Nodes of Ranvier:** The myelin sheath is not continuous; it is interrupted at intervals of 1 to 3 millimeters by uninsulated microscopic gaps (0.5 to 1.0 µm in length) known as the nodes of Ranvier. 

> [!warning] Diagram Alert
> structural features of a myelinated axon showing the myelin sheath schwann cells nodes of ranvier and the jumping path of saltatory conduction

### Mechanism of Transmission: Saltatory Conduction
Because the myelin sheath acts as a strong insulator, almost no ions can flow through the myelinated segments of the axon. Therefore, [[Action Potential|action potentials]] are generated exclusively at the nodes of Ranvier.

*   **Concentration of Ion Channels:** The nodes of Ranvier have a phenomenally high density of voltage-gated sodium channels (up to 12,000 per µm²), whereas the myelinated internodal segments have very few.
*   **Current Flow:** When an action potential is triggered at one node, the resulting positive electrical current flows longitudinally through the internal axoplasm and extracellular fluid to the adjacent node.
*   **"Jumping" Action:** This current quickly depolarizes the next node to threshold, triggering a new action potential. Thus, the electrical impulse "jumps" from node to node down the length of the nerve fiber, a phenomenon called [[saltatory conduction]].

### Advantages of Saltatory Conduction
The evolutionary adaptation of myelination confers two major physiological advantages:
1.  **Increased Conduction Velocity:** By jumping over long internodal segments rather than spreading continuously along every segment of the membrane, saltatory conduction increases the speed of nerve impulse transmission by 5- to 50-fold.
2.  **Energy Conservation:** Because depolarization is restricted solely to the tiny nodes of Ranvier, the total transmembrane exchange of sodium and potassium ions is vastly reduced. Consequently, the [[Na+-K+ ATPase]] requires significantly less [[adenosine triphosphate]] (ATP) to re-establish the resting ionic concentration gradients following a series of action potentials.

### Comparison of Nerve Fibers

| Feature | Myelinated Fibers | Unmyelinated Fibers |
| :--- | :--- | :--- |
| **Sheath Presence** | Surrounded by a thick myelin sheath | Lacks a true myelin sheath (enveloped by Schwann cell cytoplasm without concentric wrappings) |
| **Nodes** | Possess nodes of Ranvier | No nodes present |
| **Channel Distribution** | voltage-gated sodium channels concentrated at nodes | Channels distributed evenly along the axolemma |
| **Mode of Conduction** | Saltatory conduction (jumping) | Continuous, uniform conduction |
| **Conduction Velocity** | Very fast (up to 120 m/s) | Slow (typically 0.5 - 2 m/s) |
| **Energy Requirement** | Low (highly efficient) | High (requires more ATP to restore gradients) |

### Clinical Correlation: Demyelinating Diseases
Structural integrity of the myelin sheath is mandatory for normal signal transmission. Any disease causing demyelination forces the action potential to leak out or slow down, often causing conduction block.
*   **[[Multiple Sclerosis]] (MS):** An autoimmune demyelinating disease of the central nervous system resulting in patchy destruction of [[Signal Transmission in Myelinated Fibers|myelin]] formed by oligodendrocytes. It causes varying sensory and motor deficits including ataxia, muscle weakness, and visual disturbances.
*   **[[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy|Guillain-Barré Syndrome]]:** An acute autoimmune polyneuropathy affecting the peripheral nervous system, leading to the destruction of myelin formed by Schwann cells.

*Funny/Easy-to-Remember Mnemonic:*
To remember which glial cells form myelin in which part of the nervous system, remember **COPS**:
**C**NS = **O**ligodendrocytes
**P**NS = **S**chwann cells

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
