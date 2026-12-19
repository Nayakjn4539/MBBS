---
status: pending
tags: []
subject: Pharmacology
topic: Anticholinergic Drugs
up: 84
---

# Antiparkinsonian Drugs

### **Antiparkinsonian Drugs (Central Anticholinergics)**

**Overview & List of Drugs**
These are central anticholinergic agents that possess a higher affinity for central muscarinic receptors than peripheral ones, making them suitable for treating neurological conditions like [[Parkinson's disease]] and antipsychotic-induced movement disorders.
The major drugs in this class include:
*   **Trihexyphenidyl** (also known as **Benzhexol**)
*   **Benztropine**
*   **Biperiden**
*   **Procyclidine**
*   *Antihistamines with central anticholinergic properties:* **[[Diphenhydramine]]** and **[[Promethazine]]**.

**Mechanism of Action**
*   Within the [[basal ganglia]] (specifically the striatum), normal motor function relies on a delicate balance between the inhibitory neurotransmitter **[[Dopamine Precursor - Levodopa|dopamine]]** and the excitatory neurotransmitter **[[acetylcholine]]**.
*   In Parkinson's disease (due to dopaminergic neuron degeneration) or **drug-induced parkinsonism** (due to dopamine D2 receptor blockade by antipsychotics), there is a relative excess of cholinergic activity on the medium spiny neurons.
*   Central anticholinergic agents act as **muscarinic receptor antagonists** (specifically targeting **M1 receptors**) in the striatum.
*   By blocking acetylcholine, they counteract the excessive cholinergic activity, helping to restore the balance and mitigate symptoms of parkinsonism and [[dystonia]].
*   *Chemical Note:* Benztropine combines a benzhydryl group with a tropane group, creating a compound that is more anticholinergic than trihexyphenidyl but less antihistaminic than diphenhydramine, making it less sedating in routine usage. 

> [!warning] Diagram Alert
> flowchart showing the imbalance of dopamine and acetylcholine in the striatum in Parkinson's disease and the site of action of anticholinergic drugs

**Therapeutic Uses**
1. **Parkinson's disease (PD):** Used as adjunctive therapy, especially in early or mild cases. They are moderately effective at reducing tremors and rigidity but have little effect on bradykinesia.
2. **Drug-induced parkinsonism:** They are the *drug of choice* for managing **extrapyramidal symptoms** (EPS) caused by typical antipsychotic drugs. *Note: Levodopa is completely ineffective in this scenario because the D2 receptors are already blocked by the antipsychotic agent*.
3. **Acute muscular dystonias:** Bizarre, painful muscle spasms (e.g., facial grimacing, torticollis, locked jaw) can occur shortly after starting antipsychotics. Parenteral administration of central anticholinergics like **promethazine**, **diphenhydramine**, or **benztropine** (1–2 mg IM) clears the reaction rapidly.
4. **Akathisia:** Characterized by intense motor restlessness and a compelling desire to move. Central anticholinergics may reduce the intensity of these symptoms in some patients.
5. **Rabbit syndrome:** A rare form of late-onset extrapyramidal side effect involving perioral tremors that often responds well to central anticholinergic drugs.

**Adverse Effects**
The use of central anticholinergics is often limited by their adverse effect profile, especially in the elderly:
*   **Peripheral Antimuscarinic Effects:** Dry mouth, [[urinary retention]], cycloplegia (blurred vision), [[constipation]], and [[tachycardia]].
*   **Central Nervous System Effects:** They can have a negative impact on cognition and memory, potentially causing confusion, delirium, or hallucinations.
*   **Exacerbation of Tardive Dyskinesia (TD):** They may worsen the symptoms of TD (a late-onset complication of antipsychotic therapy).
*   **Cholinergic rebound:** Abrupt withdrawal of these drugs can lead to a severe rebound of symptoms.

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
