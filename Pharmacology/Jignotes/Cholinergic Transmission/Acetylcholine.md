---
status: pending
tags: []
subject: Pharmacology
topic: Cholinergic Transmission
up: 65
---

# Acetylcholine

### Synthesis of Acetylcholine
*   **Precursor Uptake:** The synthesis begins with the uptake of choline from the extracellular fluid into the axoplasm of the cholinergic neuron via a specialized Na+-dependent choline transporter.
*   **Rate-Limiting Step:** The transport of choline into the nerve terminal is the rate-limiting step in the synthesis of acetylcholine.
*   **Enzymatic Reaction:** Inside the cytoplasm, choline reacts with acetyl coenzyme A, which is synthesized in the numerous [[mitochondria]] present in the axonal terminals. 
*   **Catalyst:** This reaction is catalyzed by the cytosolic enzyme choline acetyltransferase.
*   **Pharmacological Inhibition:** The uptake of choline into the neuron can be blocked by the research drug hemicholinium, thereby limiting synthesis.

### Storage of Acetylcholine
*   **Vesicular Transport:** Once synthesized, acetylcholine is packaged and stored into presynaptic vesicles by an active transport process mediated by the vesicular acetylcholine transporter.
*   **Pharmacological Inhibition:** The transport of acetylcholine into storage vesicles is blocked by the drug vesamicol, which prevents the repletion of stores following transmitter release.
*   **Vesicular Contents:** A mature synaptic vesicle is densely packed and contains acetylcholine, [[adenosine triphosphate]], metal ions such as calcium and magnesium, and a proteoglycan called vesiculin. The ratio of acetylcholine to adenosine triphosphate within the core of the vesicle is approximately 11:1.
*   **Vesicle Types:** Cholinergic terminals generally contain electron-lucent vesicles that are 40 to 50 nm in diameter, and dense-cored vesicles that are 80 to 150 nm in diameter and often co-store peptides like [[vasoactive intestinal peptide]].

> [!warning] Diagram Alert
> flowchart depicting a cholinergic nerve terminal showing choline uptake, synthesis of acetylcholine by choline acetyltransferase, vesicular packaging by vesicular acetylcholine transporter, exocytosis, and breakdown by acetylcholinesterase in the synaptic cleft

### Release of Acetylcholine
*   **Action Potential & Calcium Influx:** When an [[action potential]] reaches the presynaptic nerve ending, it depolarizes the membrane, causing voltage-sensitive calcium channels to open and leading to a rapid influx of intracellular calcium ions.
*   **Vesicular Fusion:** Elevated intracellular calcium acts as a trigger, binding to the calcium sensor synaptotagmin and promoting the interaction of SNARE proteins such as SNAP-25, syntaxin, and synaptobrevin.
*   **Exocytosis:** The SNARE complex tethers the synaptic vesicle to the plasma membrane, facilitating membrane fusion and the [[exocytosis]] of acetylcholine into the [[synaptic cleft]].
*   **Toxin Modulation:** 
    *   **[[Botulinum toxin]]:** Cleaves SNARE proteins such as synaptobrevin, effectively blocking the fusion of vesicles and preventing acetylcholine release, which typically results in respiratory paralysis.
    *   **Black widow spider venom:** Causes a massive, uncontrolled release of stored acetylcholine from the synaptic vesicles, emptying them into the synaptic gap.

### Destruction and Recycling of Acetylcholine
*   **Enzymatic Degradation:** Unlike some neurotransmitters that rely heavily on reuptake, acetylcholine is instantly and rapidly hydrolyzed in the synaptic cleft by the enzyme acetylcholinesterase.
*   **Breakdown Products:** Acetylcholine is cleaved into choline and acetate.
*   **Recycling:** More than 50 percent of the newly liberated choline is recaptured by the high-affinity choline transporter back into the presynaptic nerve terminal to be reused for the synthesis of new acetylcholine molecules.

| Drug/Toxin | Site of Action | Mechanism |
| :--- | :--- | :--- |
| **Hemicholinium** | Choline transporter | Blocks uptake of choline into the nerve terminal |
| **Vesamicol** | Vesicular acetylcholine transporter | Blocks packaging of acetylcholine into synaptic vesicles |
| **Botulinum toxin** | SNARE proteins | Inhibits exocytotic release of acetylcholine |
| **Black widow spider venom** | Synaptic vesicles | Induces massive release of acetylcholine |
| **Anticholinesterases** | Acetylcholinesterase | Prevents the breakdown of acetylcholine in the synaptic cleft |

> **Mnemonic to remember drugs acting on Cholinergic Transmission:**
> **H**arry **V**ery **B**adly **A**cts
> *   **H**emicholinium (Halts synthesis by blocking choline uptake)
> *   **V**esamicol (Vesicle packaging blocked)
> *   **B**otulinum (Blocks release)
> *   **A**nti-ChEs (Acetylcholine accumulation by blocking destruction)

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
