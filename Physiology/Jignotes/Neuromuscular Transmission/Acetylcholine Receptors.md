---
status: pending
tags: []
subject: Physiology
topic: Neuromuscular Transmission
up: 105
---

# Acetylcholine Receptors

### Structure and Location of Acetylcholine Receptors

The acetylcholine receptors (AChR) located at the neuromuscular junction (NMJ) are of the **nicotinic type** ($N_M$ receptors). These are highly specialized ligand-gated ion channels responsible for transducing chemical signals from the motor neuron into electrical impulses in the skeletal muscle fiber.

*   **Location:** They are densely concentrated at the crests of the junctional folds on the motor end plate (the specialized postsynaptic portion of the [[sarcolemma]]).
*   **Density:** An average motor end plate contains approximately 15 to 40 million acetylcholine receptors, equating to roughly 10,000 receptors per square micrometer of membrane.
*   **Molecular Weight:** The receptor is a large protein complex with a molecular weight of approximately 275,000.

> [!warning] Diagram Alert
> structure of the nicotinic acetylcholine receptor showing its five transmembrane subunits arranged around a central pore

### Subunit Composition

The nicotinic cholinergic receptor is a **pentamer**, meaning it is composed of five protein subunits that span the cell membrane and arrange themselves in a circle to form a central tubular channel. The composition of these subunits changes as a human matures from a fetus into an adult. 

| Feature | Fetal Acetylcholine Receptor | Adult Acetylcholine Receptor |
| :--- | :--- | :--- |
| **Subunit Composition** | Two $\alpha$, one $\beta$, one $\delta$, and one $\gamma$ | Two $\alpha$, one $\beta$, one $\delta$, and one $\epsilon$ |
| **Key Difference** | Contains a gamma subunit | The gamma subunit is replaced by an epsilon subunit |
| **Binding Sites** | Two binding sites on the two alpha subunits | Two binding sites on the two alpha subunits |

> **Funny Mnemonic for Adult AChR Subunits:** 
> **A**ll **A**dults **B**rilliantly **D**odge **E**xercise!
> (**A**lpha, **A**lpha, **B**eta, **D**elta, **E**psilon)

### Mechanism of Activation

The opening of the acetylcholine receptor is strictly chemically gated. 
1. **Resting State:** In the absence of [[acetylcholine]], the channel pore remains constricted, preventing the passage of ions.
2. **Binding:** For the channel to open, **two** molecules of acetylcholine must simultaneously attach to the two specific binding sites located on the two alpha subunits.
3. **Conformational Change:** This binding induces a rapid conformational change in the protein complex, widening the central pore to a diameter of about 0.8 nm.
4. **Degradation:** The action is extremely brief because acetylcholine is rapidly hydrolyzed into acetate and choline by the enzyme acetylcholinesterase, allowing the channel to close swiftly and preventing sustained, uncontrolled muscle contraction.

### Ion Permeability and Electrophysiology

Once the central pore opens, it acts as a non-selective cation channel:
*   **High Permeability to Cations:** The channel is large enough to allow important cations, specifically sodium ions ($Na^+$), potassium ions ($K^+$), and calcium ions ($Ca^{2+}$), to pass through.
*   **Anion Exclusion:** The inner surfaces of the channel possess strong, fixed negative charges. This completely repels anions (like chloride), preventing them from passing through the pore.
*   **Net Sodium Influx:** Although both $Na^+$ and $K^+$ can move through the open channel, there is a massive net influx of $Na^+$. This happens because the resting [[membrane potential]] (-80 to -90 mV) is highly negative, electrically pulling the positive sodium ions inward while resisting the outward flow of potassium ions. 
*   **[[End Plate Potential]]:** The massive influx of $Na^+$ creates a localized depolarizing potential known as the end plate potential (EPP), which typically reaches 50 to 75 mV and is powerful enough to ignite a propagated muscle action potential.

### Pharmacology and Applied Physiology

Various toxins, drugs, and disease states can directly target the [[nicotinic receptors]] at the neuromuscular junction, either blocking transmission or causing abnormal excitation.

#### 1. Receptor Blockers (Competitive Inhibitors)
These substances bind to the acetylcholine binding sites on the alpha subunits but do not induce the conformational change required to open the channel. Because they occupy the sites, they prevent endogenous acetylcholine from acting.
*   **Curare (D-tubocurarine):** A classic competitive antagonist that causes flaccid muscle paralysis.
*   **Alpha-bungarotoxin:** A potent toxin derived from snake venom that binds almost irreversibly to the receptor.
*   **Gallamine:** Another synthetic competitive blocker used in pharmacology.

#### 2. Clinical Condition: [[Myasthenia Gravis]]
*   **Pathophysiology:** An autoimmune disease where the body mistakenly produces autoantibodies against its own nicotinic acetylcholine receptors at the motor end plate. 
*   **Mechanism:** These antibodies block the receptors and induce their destruction via endocytosis. This drastically reduces the total number of functional receptors, dropping the safety factor of neuromuscular transmission. 
*   **Clinical Presentation:** Results in profound muscle weakness and rapid fatigue, especially in ocular, facial, and bulbar muscles. The end plate potential generated is often too weak to initiate a full [[action potential]] in the muscle fiber.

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
