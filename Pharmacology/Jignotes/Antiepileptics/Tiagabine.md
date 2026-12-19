---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 429
---

# Tiagabine

Tiagabine is a narrow-spectrum antiepileptic drug primarily utilized in the management of specific seizure disorders. It exerts its anticonvulsant effects by specifically modulating the inhibitory [[Neurotransmitter Exocytosis|neurotransmitter]] pathways in the [[central nervous system]].

#### Mechanism of Action
The primary mechanism of action of tiagabine is the enhancement of GABA activity in the brain by preventing its clearance from the synapse. 
* **Target:** It acts as a selective, competitive inhibitor of the GABA transporter 1 (GAT-1). 
* **Site of Action:** GAT-1 is typically expressed on presynaptic GABAergic nerve terminals and, to a lesser extent, on neighboring astrocytes (glial cells).
* **Effect:** By blocking GAT-1, tiagabine decreases the reuptake of [[gamma-aminobutyric acid]] (GABA) into neurons and glial cells. 
* **Result:** This elevates the extracellular GABA concentration within the [[synaptic cleft]], thereby potentiating and significantly prolonging GABA-mediated synaptic responses (inhibitory impulses) in the brain.

> [!warning] Diagram Alert
> Flowchart illustrating the synaptic cleft where Tiagabine blocks the GAT-1 transporter on the presynaptic neuron and astrocyte, leading to an accumulation of GABA molecules binding to postsynaptic GABA receptors.

#### Clinical Indications
Tiagabine is categorized as a narrow-spectrum agent and is highly specific in its clinical utility.
* **Primary Use:** Indicated exclusively for the treatment of focal seizures (historically known as [[partial seizures]]).
* **Contraindications/Limitations:** It is *not* indicated for [[absence seizures]] and may not be effective for broadly generalized seizure disorders.

#### Pharmacokinetics
The pharmacokinetic profile of tiagabine dictates its dosing frequency and interaction potential.

| Pharmacokinetic Parameter | Characteristic Details |
| :--- | :--- |
| **Half-Life ($t_{1/2}$)** | Short half-life of 5–9 hours, necessitating multiple daily doses. |
| **Protein Binding** | Exhibits high plasma protein binding. |

#### Mnemonic for Tiagabine
> **Tia-GABA-in** 
> **Tia**gabine traps **GABA** **in** the synaptic cleft by blocking the **GAT-1** transporter!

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
