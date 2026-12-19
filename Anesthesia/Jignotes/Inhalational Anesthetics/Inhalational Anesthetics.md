---
status: pending
tags: []
subject: Anesthesia
topic: Inhalational Anesthetics
up: 105
---

# Inhalational Anesthetics

# Inhalational Anesthetics: Classification and Mechanism of Action

### I. Classification of Inhalational Anesthetics

Inhalational anesthetics are broadly categorized based on their physical state at room temperature, chemical structure, and historical clinical use (specifically their flammability profile). 

**1. Classification Based on Physical State and Chemical Structure**
*   **Gaseous Anesthetics:** These exist in a gaseous state at standard room temperature and ambient pressure. 
    *   *Inorganic Gas:* Nitrous Oxide (N2O).
    *   *Noble / Inert Gas:* Xenon (Xe).
*   **Volatile Liquids:** These are liquids at room temperature but possess high vapor pressures, allowing them to readily evaporate (volatilize) into a gaseous state for inhalation.
    *   *Halogenated Alkanes:* Halothane (contains fluorine, chlorine, and bromine).
    *   *Halogenated Ethers:* Isoflurane, Sevoflurane, Desflurane, Methoxyflurane, and Enflurane. 

**2. Classification Based on Clinical Era and Flammability**
Safety and the risk of operating room fires drove the transition from older to newer anesthetics. Fluorination of modern agents provides chemical stability and non-flammability.

| Era & Flammability | Characteristics | Examples |
| :--- | :--- | :--- |
| **Newer Agents**<br>*(Non-Flammable)* | <ul><li>Currently in widespread clinical use.</li><li>Halogenated heavily with fluorine to eliminate explosion risk.</li><li>Generally have lower blood solubility for faster induction and recovery.</li></ul> | <ul><li>Sevoflurane</li><li>Desflurane</li><li>Isoflurane</li><li>Halothane (rarely used today but non-flammable)</li><li>Nitrous Oxide</li><li>Xenon</li></ul> |
| **Older Agents**<br>*(Flammable or Obsolete)* | <ul><li>High risk of combustion and operating room fires.</li><li>High toxicity profiles (e.g., massive hepatotoxicity or nephrotoxicity).</li><li>Replaced completely in modern practice.</li></ul> | <ul><li>Diethyl Ether</li><li>Cyclopropane</li><li>Chloroform</li><li>Methoxyflurane</li><li>Enflurane</li><li>Trichloroethylene (Trilene)</li></ul> |

*Mnemonic to remember the widely used modern volatile agents:* **HIDES** 
**H**alothane, **I**soflurane, **D**esflurane, **E**nflurane (historical but fits the group), **S**evoflurane.

---

### II. Mechanism of Action

The exact mechanism of general anesthesia remains one of medicine's great mysteries. Anesthesia is not a single phenomenon but a collection of reversible physiological states: **unconsciousness, amnesia, analgesia, and immobility**. Modern understanding divides the mechanism of action into macroscopic (neuroanatomical) and microscopic (molecular) levels.

#### A. Historical and Lipid-Based Theories
For decades, the mechanism of inhalational anesthetics was believed to be a non-specific interaction with the lipid bilayer of neurons, largely driven by the **Meyer-Overton Rule**.

*   **Meyer-Overton Rule / Unitary Hypothesis:** This rule established that the anesthetic potency of an inhalational agent is directly proportional to its lipid solubility (measured by the oil-gas partition coefficient). 
    *   *The Concept:* Molecules dissolve into the hydrophobic lipid bilayer of nerve cell membranes, expanding the membrane (Critical Volume Hypothesis) or altering its fluidity (Theory of Fluidization), thereby physically compressing and blocking neuronal sodium channels.
    *   *The Flaw:* This theory is an oversimplification. We now know that some highly lipid-soluble molecules are actually convulsants, not anesthetics, and clinically relevant concentrations of anesthetics do not significantly perturb the lipid bilayer.

#### B. Modern Protein-Based Theories (Molecular Targets)
The paradigm shifted drastically when researchers (Franks and Lieb) demonstrated that anesthetics directly inhibit the activity of purified firefly *luciferase*—a protein—in the complete absence of lipids. 

Inhalational anesthetics are now known to bind directly to hydrophobic pockets within specific **protein receptors and ligand-gated ion channels** on the neuronal cell membrane. They produce the anesthetized state by a two-pronged approach:

**1. Enhancing Inhibitory Ion Channels (Hyperpolarization)**
*   **GABA_A Receptors:** The chief inhibitory neurotransmitter receptors in the Central Nervous System (CNS). Volatile anesthetics bind to GABA_A receptors, increasing chloride ion (Cl-) influx. This profoundly hyperpolarizes the neuron, making it highly resistant to depolarization.
*   **Glycine Receptors:** Inhibitory receptors found predominantly in the spinal cord and brainstem, whose function is also potentiated by volatile anesthetics.

**2. Blocking Excitatory Ion Channels (Preventing Depolarization)**
*   **NMDA (N-methyl-D-aspartate) Receptors:** Excitatory glutamate receptors.
    *   *Crucial Distinction:* While volatile liquids act heavily on GABA, the gaseous anesthetics **Nitrous Oxide and Xenon** primarily exert their anesthetic effects by powerfully antagonizing NMDA receptors. 
    *   *Mnemonic:* **N**o **X**tra Excitement (**N**itrous Oxide, **X**enon block NMDA).
*   **Other Excitatory Targets:** Inhalational agents also depress AMPA receptors, neuronal nicotinic acetylcholine (nACh) receptors, and presynaptic voltage-gated sodium channels, preventing the propagation of action potentials and neurotransmitter release.

#### C. Neuroanatomical Sites of Action
Different clinical end-points of general anesthesia are mediated at completely different anatomical levels of the central nervous system. 

*   **The Spinal Cord (Mediates Immobility):** 
    *   The suppression of purposeful movement in response to a painful surgical stimulus occurs almost entirely at the level of the spinal cord (specifically the dorsal horn interneurons). 
    *   *Clinical Pearl:* **Minimum Alveolar Concentration (MAC)**, the standard measure of anesthetic potency (preventing movement in 50% of subjects), is actually a measure of spinal cord depression. We know this because MAC remains unchanged in experimental models even after complete transection of the cervical spinal cord or removal of the cerebral cortex.
*   **The Brain (Mediates Unconsciousness and Amnesia):**
    *   Structures such as the cerebral cortex, hippocampus, amygdala, and the reticular activating system are targeted to produce unconsciousness and prevent recall. 
    *   Volatile anesthetics disrupt normal functional connectivity between brain regions (particularly frontoparietal networks), preventing the integration of information required for conscious awareness.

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
