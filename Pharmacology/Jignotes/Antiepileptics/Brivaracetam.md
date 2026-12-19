---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 422
---

# Brivaracetam

**Overview of the Drug**
Brivaracetam is a newer-generation agent belonging to the class of Antiepileptic Drugs (AEDs) used in the pharmacotherapy of [[Epilepsy]]. It is structurally related to [[Levetiracetam]] but possesses unique pharmacological properties that differentiate it in terms of target affinity and additional mechanisms. 

**Mechanism of Action**
Brivaracetam suppresses abnormal neuronal hyperexcitability and prevents the spread of seizure activity through a dual mechanism:
*   **Primary Target (SV2A Modulation):** Similar to Levetiracetam, it is a potent SV2A modulator. It binds with extremely high affinity to Synaptic Vesicle Protein 2A (SV2A) located on the presynaptic terminals of neurons. This interaction modulates the fusion of Synaptic Vesicles with the cell membrane, subsequently altering and reducing the release of excitatory neurotransmitters such as [[Glutamic acid|Glutamate]] into the [[Synaptic Cleft]].
*   **Secondary Target (Sodium Channel Blockade):** An important additional mechanism of action (MoA) is its ability to act as a Voltage-gated Sodium Channel blocker. It inhibits the inward Na+ current within cortical neurons, which limits the repetitive, high-frequency firing of action potentials that are characteristic of an epileptic focus.

> [!warning] Diagram Alert
> A cellular flowchart illustrating a presynaptic terminal showing Brivaracetam binding to the SV2A vesicle protein to prevent neurotransmitter exocytosis, alongside a zoomed-in view of the neuronal membrane where Brivaracetam is blocking a voltage-gated sodium channel (preventing Na+ influx).

**Comparison: Brivaracetam vs. Levetiracetam**

| Pharmacological Feature | Brivaracetam | Levetiracetam |
| :--- | :--- | :--- |
| **Drug Class** | [[Anticonvulsants]] / Antiepileptic Drugs | Anticonvulsants / Antiepileptic Drugs |
| **Main Molecular Target** | SV2A (High Affinity) | SV2A (Moderate Affinity) |
| **Additional Mechanism** | Inhibits Na+ current (Sodium Channel Blocker) | No significant Na+ channel blockade |
| **Clinical Goal** | Control of Seizure phenotypes | Control of Seizure phenotypes |

**Therapeutic Utility**
By simultaneously targeting vesicular neurotransmitter release and stabilizing neuronal membranes via sodium channel inhibition, Brivaracetam effectively shifts the balance of the [[Central Nervous System]] to favor inhibition over excitation, making it a valuable tool in controlling focal and generalized [[Seizures]]. 

**Mnemonic to Remember Brivaracetam's Action:**
***BRIV***aracetam:
*   **B**inds **SV2A** (with high affinity)
*   **R**educes neurotransmitter release
*   **I**nhibits **V**oltage-gated **Na+ channels**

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
