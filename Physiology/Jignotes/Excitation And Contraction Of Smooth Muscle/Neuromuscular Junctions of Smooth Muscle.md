---
status: pending
tags: []
subject: Physiology
topic: Excitation And Contraction Of Smooth Muscle
up: 127
---

# Neuromuscular Junctions of Smooth Muscle

### Physiologic Anatomy of Smooth Muscle Neuromuscular Junctions

Unlike skeletal muscle, which features highly structured and specialized motor end plates, smooth muscle is innervated by autonomic nerve fibers that lack these distinct post-synaptic specializations. The transmission of impulses from nerve endings to smooth muscle fibers relies on a more generalized and widely distributed signaling mechanism.

*   **Diffuse Junctions:** Autonomic nerve fibers branch diffusely on top of a sheet of muscle fibers. They do not make direct contact with the [[Cell Membrane|cell membranes]] but instead form diffuse junctions. These junctions secrete neurotransmitter substances into the interstitial matrix coating the smooth muscle, which then diffuse a distance of a few nanometers to several micrometers to reach the receptors on the muscle cells.
*   **Layer Innervation:** In tissues where there are many layers of smooth muscle cells, the nerve fibers typically innervate only the outermost layer. Muscle excitation then travels to the inner layers via action potential conduction through [[gap junctions]] (in unitary smooth muscle) or by additional diffusion of the transmitter substance.
*   **Varicosities:** Instead of terminal branching end feet, the fine terminal axons possess multiple bulbous enlargements called varicosities distributed along their axes.
*   **Schwann Cells:** The Schwann cells that envelop the axons are interrupted at the sites of the varicosities, leaving the axonal membrane exposed so that neurotransmitters can be secreted directly into the surrounding tissue.
*   **Synapse en passant:** This unique structural arrangement—where a single autonomic neuron forms multiple synaptic contacts along its surface and passes on to make similar contacts with other effector cells—is termed a synapse en passant.

> [!warning] Diagram Alert
> Autonomic nerve fiber branching over a sheet of smooth muscle cells, highlighting varicosities with contained vesicles, interrupted Schwann cells, and neurotransmitter diffusion across the wide synaptic cleft (synapse en passant)

### Neurotransmitters and Secretory Vesicles

The vesicles housed within the varicosities of autonomic nerve fiber endings differ fundamentally from those found at the skeletal muscle neuromuscular junction.

*   **Diverse Transmitters:** While skeletal muscle vesicles exclusively contain [[acetylcholine]], the vesicles in smooth muscle varicosities can contain either acetylcholine or [[norepinephrine]], depending on whether the nerve fiber is parasympathetic or sympathetic. Occasionally, other [[neuropeptides]] and cotransmitters are also present.
*   **Vesicle Morphology:**
    *   **Clear vesicles:** Typically store acetylcholine.
    *   **Dense-core vesicles:** Typically store norepinephrine and other [[catecholamines]].
*   **Receptor Distribution:** The neurotransmitter receptors are not concentrated at a localized motor end plate. Instead, they are scattered widely along the postsynaptic membrane (the [[sarcolemma]]) of the smooth muscle cells.

### Excitation and Transmission Mechanisms

The synaptic cleft in smooth muscle is generally wider than in skeletal muscle (typically 80 to 120 nm, sometimes larger). This wide cleft allows the released neurotransmitter to affect multiple smooth muscle cells simultaneously.

#### Unitary (Syncytial/Visceral) Smooth Muscle
*   Functions as a functional syncytium due to extensive gap junctions.
*   The [[Neurotransmitter Exocytosis|neurotransmitter]] released from the varicosities depolarizes the outer layer of cells.
*   The resulting [[Action Potential|action potentials]] or ionic currents spread rapidly from cell to cell via the gap junctions, causing the entire muscle mass to contract together as a single unit.

#### Multi-Unit Smooth Muscle
*   Found in structures like the [[Uveal Tract#Ciliary Muscle|ciliary muscle]], the [[iris]], and piloerector muscles.
*   The muscle fibers are too small to generate a classic self-propagating action potential.
*   Nerve endings secrete acetylcholine or norepinephrine, which causes a local membrane depolarization known as a **junctional potential**.
*   This junctional potential spreads electrotonically over the entire fiber, providing the necessary stimulus to elicit [[Mechanism of Skeletal Muscle Contraction|muscle contraction]] without generating a full action potential.

### Comparison Table: Skeletal vs. Smooth Muscle Neuromuscular Junctions

| Feature | Skeletal Muscle | Smooth Muscle |
| :--- | :--- | :--- |
| **Innervating Nerves** | Somatic motor neurons | Autonomic nerve fibers |
| **Terminal Structure** | Terminal boutons | Varicosities along the axon |
| **Junction Type** | Localized motor end plate | Diffuse junctions |
| **Synaptic Contact** | Point-to-point communication | Synapse en passant |
| **Neurotransmitter** | Acetylcholine only | Acetylcholine, Norepinephrine, others |
| **Receptor Location** | Concentrated heavily at the motor end plate | Diffusely scattered along the sarcolemma |
| **Signal Spread** | Individual fiber excited directly | Spreads via gap junctions or electrotonically |

***

### 🧠 Mnemonic: "VANDAL" 
To remember the key characteristics of the **Smooth Muscle Neuromuscular Junction**:
*   **V** - **Varicosities** (store and release neurotransmitters along the axon)
*   **A** - **[[Autonomic nervous system]]** control
*   **N** - **N**o structured motor end plates
*   **D** - **Diffuse junctions**
*   **A** - **Acetylcholine** AND **Norepinephrine** are utilized
*   **L** - **L**arge/wide [[synaptic cleft]] (neurotransmitters diffuse over a longer distance)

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
