---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Parkinsonism
up: 441
---

# Antihistaminics as Antiparkinsonian

### Antihistaminics as Antiparkinsonian Drugs

Certain first-generation Antihistaminics possess significant central anticholinergic properties and sedative properties. Because of these combined characteristics, they play a very specific and highly useful role in the pharmacological management of Parkinsonism.

> [!warning] Diagram Alert
> Flowchart showing the relative imbalance of Acetylcholine and Dopamine in the basal ganglia in Parkinsonism and the restorative blockade by central anticholinergic antihistamines

### Mechanism of Action
*   **Pathophysiologic Basis:** Normal motor function relies on a fine balance between inhibitory [[Dopamine Precursor - Levodopa|Dopamine]] and excitatory [[Acetylcholine]] in the [[basal ganglia]] (specifically the striatum). In [[Parkinson's disease]], the degeneration of dopaminergic neurons leads to a deficiency of Dopamine, creating a relative overactivity of Acetylcholine. 
*   **Receptor Blockade:** Certain Antihistaminics readily cross the Blood-Brain Barrier and act as competitive antagonists at central [[muscarinic receptors]].
*   **Restoration of Balance:** By blocking these receptors, they reduce the exaggerated cholinergic transmission, thereby helping to restore the normal neurochemical balance necessary for smooth motor control. 

### Beneficial Clinical Effects
These drugs do not alleviate all symptoms of the disease (e.g., they are relatively ineffective for bradykinesia). Their primary clinical benefits include:
1. **Reduction of Tremor:** Highly effective against resting tremors via central action.
2. **Reduction of Rigidity:** Helps decrease muscle stiffness via central action.
3. **Control of Sialorrhoea:** Effectively dries up the excessive salivation and drooling often seen in patients, owing to their peripheral anticholinergic (drying) effects.

### Commonly Used Drugs
*Mnemonic to remember the specific antihistamines used: Open the **POD** for Parkinson's!*
*   **P** - [[Promethazine]]
*   **O** - Orphenadrine
*   **D** - [[Diphenhydramine]]

### Therapeutic Indications
| Indication | Clinical Role and Rationale |
| :--- | :--- |
| **Drug-induced parkinsonism** | They are considered the **drugs of choice** for treating extrapyramidal symptoms (such as acute muscular dystonias and parkinsonism) caused by Dopamine receptor antagonists (e.g., typical antipsychotics like haloperidol or prokinetics like [[metoclopramide]]). In these cases, [[Dopamine Precursor - Levodopa\|Levodopa]] is ineffective because the postsynaptic Dopamine receptors are physically blocked by the offending drug. |
| **Idiopathic Parkinson's disease** | Used as an adjunct to primary Levodopa therapy or as monotherapy in early, mild cases of the disease where tremor and sialorrhoea are the predominant complaints. |

### Adverse Effects
Because their antiparkinsonian efficacy relies heavily on their ability to block muscarinic receptors, their side effect profile closely mirrors that of [[Atropine]], along with significant central nervous system depression.

*Mnemonic for Anticholinergic Side Effects: The **ABCD**s*
*   **A** - **Anorexia** / Arrhythmias
*   **B** - **Blurred vision** (due to cycloplegia and mydriasis)
*   **C** - **[[Constipation]]** (due to decreased gastrointestinal motility)
*   **D** - **Dry mouth** (Xerostomia)
*   **S** - **[[Sedation]]** (drowsiness) and **[[Urinary retention]]** 

### Contraindications & Precautions
*   **[[Benign prostatic hyperplasia]] (BPH):** Concomitant use can precipitate acute urinary retention.
*   **Closed-angle glaucoma:** Pupillary dilation can dangerously elevate intraocular pressure.
*   **Elderly Patients:** Should be used with extreme caution due to a high risk of drug-induced cognitive impairment, delirium, hallucinations, and the worsening of underlying [[Vascular Dementia|dementia]] symptoms caused by the central anticholinergic burden.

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
