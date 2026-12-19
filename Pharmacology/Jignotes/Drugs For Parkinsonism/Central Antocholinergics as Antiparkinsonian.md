---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Parkinsonism
up: 440
---

# Central Antocholinergics as Antiparkinsonian

### Central Anticholinergics in Parkinsonism

> [!warning] Diagram Alert
> A seesaw or balance scale showing the physiological balance between Dopamine (inhibitory) and Acetylcholine (excitatory) in the basal ganglia. Show the scale tipping towards Acetylcholine in Parkinson's Disease, and being restored by Central Anticholinergics

#### 1. Pathophysiology and Mechanism of Action
In idiopathic [[Parkinson's disease]], there is a progressive degeneration of dopamine-containing neurons in the [[substantia nigra]]. This leads to a marked deficiency of inhibitory [[Dopamine Precursor - Levodopa|dopamine]] in the striatum, which disturbs the normal balance between dopaminergic pathways and excitatory cholinergic neurons. The resulting relative overactivity of [[acetylcholine]] mediates the characteristic motor symptoms like hypokinesia, rigidity, and tremors. 

**Mechanism of Action:**
*   Central anticholinergic agents act as competitive muscarinic receptor antagonists.
*   They specifically block muscarinic M1 receptors located on the nigrostriatal medium spiny neurons within the corpus striatum.
*   By blocking these receptors, they counteract the excessive cholinergic activity that arises secondary to dopamine deficiency, thereby restoring the critical balance between dopamine and acetylcholine.

#### 2. Pharmacological Agents
The drugs in this class can be divided into direct antimuscarinic agents and antihistamines with prominent central anticholinergic properties. 

| Class | Examples |
| :--- | :--- |
| **True Central Anticholinergics** | • Trihexyphenidyl (also known as Benzhexol)<br>• Benztropine<br>• Biperiden<br>• Procyclidine |
| **Antihistamines** (with anticholinergic properties) | • [[Diphenhydramine]]<br>• [[Promethazine]]<br>• Orphenadrine |

*Mnemonic to remember main drugs: **"Try Benz Bi Pro"***
*   **Try** = Trihexyphenidyl
*   **Benz** = Benztropine
*   **Bi** = Biperiden
*   **Pro** = Procyclidine

#### 3. Clinical Indications
*   **Early, Mild Parkinson's Disease:** Often used as initial monotherapy in early stages, especially when tremor and rigidity are the predominant symptoms.
*   **Adjunctive Therapy:** Can be used as a supplement to Levodopa or other [[antiparkinsonian drugs]] to improve symptom control.
*   **Drug-Induced Parkinsonism:** These agents are the **drugs of choice** for managing extrapyramidal symptoms (drug-induced parkinsonism and acute muscular dystonias) caused by dopamine receptor antagonists (e.g., typical antipsychotics, [[metoclopramide]], and phenothiazines). 
    *   *Important Concept:* Levodopa and dopamine agonists are entirely ineffective for drug-induced parkinsonism because the postsynaptic D2 receptors are physically blocked by the offending drugs.

#### 4. Adverse Effects
Because these drugs are muscarinic receptor antagonists, they produce classic "atropine-like" side effects.

*   **Central Nervous System Effects:**
    *   Cognitive impairment and memory loss.
    *   Mental confusion, restlessness, and agitation.
    *   Hallucinations and toxic psychosis (especially at higher doses).
*   **Peripheral Effects:**
    *   Dry mouth.
    *   [[Constipation]].
    *   [[Urinary retention]].
    *   Blurred vision and cycloplegia.
    *   [[Tachycardia]].

#### 5. Contraindications and Precautions
*   **Elderly Patients:** Should be used with extreme caution or avoided in the elderly due to a much higher risk of drug-induced [[Vascular Dementia|dementia]], cognitive decline, and confusion.
*   **Eye Disorders:** Contraindicated in patients with narrow-angle [[glaucoma]].
*   **Prostatic Hypertrophy:** Should be avoided in patients with [[benign prostatic hyperplasia]] due to the risk of exacerbating urinary retention.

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
