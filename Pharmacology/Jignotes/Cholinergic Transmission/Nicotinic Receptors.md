---
status: pending
tags: []
subject: Pharmacology
topic: Cholinergic Transmission
up: 67
---

# Nicotinic Receptors

## Basic Characteristics and Mechanisms of Action
*   **Receptor Structure**: Nicotinic Receptors are rosette-like pentameric structures consisting of five homologous subunits arranged around a central cation channel. The subunits are drawn from a pool of multiple types ($\alpha$, $\beta$, $\gamma$, $\delta$, $\epsilon$). 
*   **Mechanism**: They function as ligand-gated ion channels. The activation requires the simultaneous binding of two molecules of [[Acetylcholine]] (ACh) to the extracellular agonist-binding sites located at the interfaces of the $\alpha$ subunits. 
*   **Ion Flux**: Binding induces a rapid conformational change that opens the channel pore, allowing a massive influx of Sodium ions ($Na^+$) and [[Calcium|Calcium ions]] ($Ca^{2+}$), alongside an efflux of Potassium ions ($K^+$).
*   **Cellular Response**: This cation flux results in rapid membrane depolarization, generating an excitatory postsynaptic potential (EPSP) or end-plate potential (EPP), which propagates the action potential. 

> [!warning] Diagram Alert
> pentameric structure of the nicotinic receptor showing five subunits surrounding a central cation pore and the binding sites for acetylcholine

## Types of Nicotinic Receptors

Nicotinic receptors are broadly classified based on their anatomical location, subunit composition, and pharmacological specificity into **$N_M$** (Muscle type) and **$N_N$** (Neuronal type). The Neuronal type is further localized into Autonomic Ganglia and the Central Nervous System.

### 1. $N_M$ Receptors (Muscle Type)
*   **Location**: Found postsynaptically at the neuromuscular junction of the skeletal muscle on the motor endplate.
*   **Subunit Composition**: The adult form is a pentamer of $(\alpha 1)_2\beta 1\delta\epsilon$. In the fetal form, a $\gamma$ subunit replaces the $\epsilon$ subunit.
*   **Function**: Mediates the depolarization of the muscle endplate, leading directly to skeletal muscle contraction.
*   **Specific Agonists**: 
    *   Phenyl trimethyl ammonium (PTMA)
    *   Suxamethonium (Succinylcholine) - causes a depolarization block useful for brief surgical paralysis.
*   **Specific Antagonists**:
    *   d-Tubocurarine 
    *   Pancuronium, Vecuronium, Atracurium (nondepolarizing competitive blockers used in general anaesthesia)
    *   Alpha-Bungarotoxin (a snake venom toxin)

### 2. $N_N$ Receptors (Ganglionic Type)
*   **Location**: Present in all autonomic ganglia (both sympathetic ganglia and parasympathetic ganglia) and the [[adrenal medulla]].
*   **Subunit Composition**: Pentamers of exclusively $\alpha$ or $\alpha$ and $\beta$ subunits, predominantly $(\alpha 3)_2(\beta 2)_3$.
*   **Function**: Responsible for the primary pathway of fast transmission in ganglia (depolarization of postganglionic neurons) and triggers the release of [[catecholamines]] (like [[epinephrine]]) from the adrenal medulla.
*   **Specific Agonists**:
    *   Dimethyl phenyl piperazinium (DMPP)
    *   Epibatidine
*   **Specific Antagonists**:
    *   Hexamethonium
    *   Mecamylamine
    *   Trimethaphan

### 3. $N_N$ Receptors (CNS Type)
*   **Location**: Widely distributed throughout the [[Central Nervous System]], located both presynaptically and postsynaptically.
*   **Subunit Composition**: Highly heterogeneous pentamers, commonly forming combinations like $(\alpha 4)_2(\beta 2)_3$ or homomeric channels like $(\alpha 7)_5$.
*   **Function**: Mediates pre- and postsynaptic excitation. Presynaptic receptors facilitate the release of other neurotransmitters such as glutamate, [[Dopamine Precursor - Levodopa|dopamine]], and [[serotonin]]. Involved heavily in cognitive functions, memory, and the reward pathways associated with addiction.
*   **Specific Agonists**:
    *   Varenicline (acts as a partial agonist at $\alpha 4\beta 2$ and full agonist at $\alpha 7$; clinically used for smoking cessation)
    *   Cytisine
*   **Specific Antagonists**:
    *   Methylaconitine
    *   Alpha-Bungarotoxin (selectively blocks the homomeric $\alpha 7$ subtypes in the brain)

## Summary Table of Nicotinic Receptors

| Feature | $N_M$ Receptors | $N_N$ Receptors (Ganglionic) | $N_N$ Receptors (CNS) |
| :--- | :--- | :--- | :--- |
| **Primary Location** | Neuromuscular junction | Autonomic ganglia, Adrenal medulla | Central Nervous System |
| **Subunit Architecture** | $(\alpha 1)_2\beta 1\delta\epsilon$ | $(\alpha 3)_2(\beta 2)_3$ | $(\alpha 4)_2(\beta 2)_3$, $(\alpha 7)_5$ |
| **Physiological Effect** | Skeletal muscle contraction | Postganglionic impulse, Catecholamine release | Neurotransmitter release, Excitation |
| **Selective Agonists** | Phenyl trimethyl ammonium, Suxamethonium | Dimethyl phenyl piperazinium | Varenicline, Cytisine |
| **Selective Antagonists** | d-Tubocurarine, Pancuronium, Vecuronium | Hexamethonium, Mecamylamine, Trimethaphan | Methylaconitine |

*(Note: Acetylcholine and [[Nicotine]] act as non-selective agonists for all nicotinic receptor subtypes.)*

## Memory Aids and Mnemonics

**Mnemonic for Receptor Locations:**
*   **$N_M$**: **M** stands for **M**uscle (located at the neuromuscular junction).
*   **$N_N$**: **N** stands for **N**erves and **N**odes (located at autonomic ganglia, adrenal medulla, and the Central Nervous System).

**Mnemonic for Ganglionic Blockers ($N_N$ Antagonists):**
*   **"Hexa and Meca block the Gang"**
    *   **Hexa** = Hexamethonium
    *   **Meca** = Mecamylamine
    *   **Gang** = Blockers of the Autonomic ganglia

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
