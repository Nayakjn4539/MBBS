---
status: pending
tags: []
subject: Pharmacology
topic: Cholinergic Transmission
up: 69
---

# Co-transmission and Neuromodulation of Cholinergics

### Co-Transmission in Cholinergic Neurons

In the central and peripheral nervous systems, the release of a single primary neurotransmitter from a nerve terminal is rarely an isolated event. It is the rule, rather than the exception, that neurons release more than one transmitter or modulator simultaneously []. In cholinergic neurons, [[Acetylcholine]] (Cholinergic Transmission) is the primary neurotransmitter, but it is frequently accompanied by the release of secondary co-transmitters [].

These co-transmitters can either augment or diminish the physiological effects of the primary neurotransmitter, acting on both presynaptic and postsynaptic receptors [,].

#### Storage of Acetylcholine and Co-transmitters
Cholinergic nerve terminals possess distinct types of synaptic vesicles for the storage of their chemical mediators []. These vesicles protect the transmitters from enzymatic degradation and prevent them from leaking out of the neuron [].

1. **Electron-lucent vesicles**: 
   * Small, measuring approximately 40 to 50 nm in diameter [].
   * These primarily store ACh and [[Adenosine triphosphate]] (ATP) [].
2. **Dense-cored vesicles**:
   * Larger, measuring 80 to 150 nm in diameter [].
   * These primarily store peptide co-transmitters in addition to the classic neurotransmitters [].

Inside the core of these storage vesicles, ACh and ATP are dissolved in the fluid phase along with metal ions (such as [[Calcium|Calcium ions]] and Magnesium ions) and a specialized proteoglycan known as vesiculin []. Vesiculin is negatively charged, firmly anchored to the inner vesicular membrane by its protein moiety, and is believed to sequester the positively charged ACh and calcium within the vesicle []. The ratio of ACh to ATP within these vesicles is tightly regulated at approximately 11:1 [].

> [!warning] Diagram Alert
> Illustration of a cholinergic varicosity showing the two types of synaptic vesicles (electron-lucent and dense-cored) releasing ACh, ATP, and peptide co-transmitters via exocytosis into the synaptic cleft.

#### Major Cholinergic Co-transmitters

| Co-transmitter | Storage Location | Key Characteristics and Actions |
| :--- | :--- | :--- |
| **Adenosine triphosphate (ATP)** | Electron-lucent vesicles & Dense-cored vesicles | Co-packaged and released simultaneously with ACh [,]. Metabolites of ATP also act significantly on purinergic receptors during synaptic transmission []. |
| **[[Vasoactive intestinal peptide]] (VIP)** | Dense-cored vesicles | A prominent peptide co-transmitter found at certain cholinergic neuroeffector junctions (e.g., parasympathetic nerve endings) [,]. |
| **[[Nitric oxide]] (NO)** | Synthesized on demand (Not stored in vesicles) | Acts as an atypical minor transmitter alongside ACh in parasympathetic autonomic signaling []. It diffuses freely to act on neighboring effector cells. |

*Mnemonic to remember major parasympathetic/cholinergic co-transmitters:*
**VAN** drives the parasympathetic system!
* **V** - Vasoactive intestinal peptide (VIP)
* **A** - Adenosine triphosphate (ATP)
* **N** - Nitric oxide (NO)

---

### Neuromodulation of Cholinergic Terminals

Neuromodulation differs from classical, fast synaptic transmission by producing slow, long-lasting adjustments to neuronal function []. Neuromodulators diffuse broadly and influence synaptic plasticity, regulating presynaptic transmitter release or postsynaptic excitability over time []. 

Unlike classical transmitters, some neuromodulators (like Nitric oxide and arachidonic acid metabolites) are not pre-packaged into vesicles and can be released from non-neuronal sources, such as surrounding glial cells []. 

#### Presynaptic Regulation of Acetylcholine Release
Cholinergic nerve terminals are highly responsive to their chemical microenvironment. The release of ACh is modulated by an array of endogenous substances interacting with presynaptic receptors (autoreceptors and heteroreceptors) situated on the terminal membrane [].

Substances known to modulate cholinergic transmission include:
* **[[Adenosine]]** []
* **[[Dopamine Precursor - Levodopa|Dopamine]]** []
* **[[Serotonin]]** (5-hydroxytryptamine / 5-HT) []
* **[[gamma-aminobutyric acid]] (GABA)** []
* **Opioid peptides** []
* **Endocannabinoids** []
* **[[Prostaglandins]]** []
* **Neuropeptide Y (NPY)** []

By acting on the terminal's heteroreceptors, these modulators can either facilitate or inhibit the subsequent exocytosis of synaptic vesicles, thereby tightly controlling the output of ACh and its co-transmitters into the synapse [,].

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
