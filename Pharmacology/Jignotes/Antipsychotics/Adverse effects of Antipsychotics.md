---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 473
---

# Adverse effects of Antipsychotics

### Extrapyramidal Symptoms (EPS)
Extrapyramidal symptoms are a major class of adverse, dose-related neurological effects caused primarily by the blockade of Dopamine D2 receptors in the nigrostriatal pathway. They are significantly more common with classical Typical antipsychotics than with [[Atypical antipsychotics]]. 

> [!warning] Diagram Alert
> Flowchart depicting the timeline of EPS onset ranging from acute dystonia (hours) to tardive dyskinesia (years)

| Type of EPS | Clinical Features | Time of Onset | Management |
| :--- | :--- | :--- | :--- |
| **Acute Muscular Dystonias** | Bizarre muscle spasms, facial grimacing, tongue thrusting, torticollis, locked jaw. | Hours to first week of therapy. | Central anticholinergics/antihistaminics like IM [[Promethazine]], Hydroxyzine, Benztropine, or [[Diphenhydramine]]. |
| **Akathisia** | Motor restlessness, apparent agitation, pacing, compelling desire to move without true anxiety. | 1 to 8 weeks. | Dose reduction; switch to atypical agents; Propranolol (drug of choice), Clonazepam, or [[Anticonvulsants\|Diazepam]]. |
| **Parkinsonism** | Rigidity, tremors, bradykinesia. | 1 to 4 weeks. | Central anticholinergics like Trihexyphenidyl or Benztropine. *Note: [[Dopamine Precursor - Levodopa\|Levodopa]] is ineffective because D2 receptors are blocked.* |
| **Rabbit Syndrome** | Perioral tremors. | After a few years of therapy. | Responds to central anticholinergic drugs. |
| **Tardive Dyskinesia** | Late-onset facial dyskinesia (lip smacking, tongue protrusion) and limb dyskinesia (waving of hand, piano finger movements, foot tapping). | Months to years (Late side effect). | VMAT2 inhibitors such as Valbenazine or Deutetrabenazine. |

### Neuroleptic Malignant Syndrome (NMS)
Neuroleptic Malignant Syndrome is a rare, potentially fatal idiosyncratic reaction. It tends to occur more frequently with classical Typical antipsychotics but can occur with Atypical antipsychotics like [[Clozapine]].
*   **Clinical Presentation:** Characterized by severe muscle rigidity, hyperthermia (fever), altered mental status, stupor, and autonomic instability (fluctuating blood pressure and arrhythmias). Laboratory findings often reveal myoglobinemia, elevated [[creatine kinase]] (CK), and elevated WBCs. 
*   **Management:** Immediate discontinuation of the offending antipsychotic agent and supportive therapy. Pharmacological intervention includes the muscle relaxant Dantrolene and the dopamine agonist [[Bromocriptine]]. 

### Central Nervous System (CNS) Effects
*   **Sedation and Lethargy:** Drowsiness, mental confusion, and lethargy are common during the first few weeks of treatment. Sedation is primarily due to H1 receptor antagonism and is highly prominent with low-potency typicals (e.g., [[Chlorpromazine]]) and certain atypicals (e.g., Clozapine, [[Quetiapine]]). Rapid withdrawal of these agents can lead to rebound insomnia.
*   **Seizures:** Antipsychotics can lower the seizure threshold. This is particularly a dose-dependent risk with Clozapine (3% to 5% incidence) and [[Olanzapine]]. Valproate derivatives are generally used to manage clozapine-associated seizures, while [[Carbamazepine]] is contraindicated due to compounding bone marrow toxicities.

### Autonomic and Cardiovascular Effects
*   **Alpha-Adrenergic Blockade:** Blockade of alpha-adrenergic receptors leads to lowered blood pressure, postural hypotension, reflex tachycardia, and inhibition of ejaculation. This is more common with low-potency phenothiazines.
*   **Anticholinergic Effects:** Antimuscarinic activity causes dry mouth, urinary retention, constipation, and loss of visual accommodation. [[Thioridazine]] has the highest propensity for these effects among classical agents, while Olanzapine also commonly causes dry mouth and constipation. Paradoxically, Clozapine frequently induces severe hypersalivation despite its anticholinergic properties.
*   **Cardiac Arrhythmias:** Q-T prolongation and resultant cardiac arrhythmias are a serious risk, notably in overdose with Thioridazine, [[Pimozide]], and [[Ziprasidone]]. 

### Endocrine and Metabolic Effects
*   **Hyperprolactinemia:** Antipsychotics depress the hypothalamus, leading to increased prolactin levels. This presents clinically as amenorrhea, galactorrhea, gynecomastia, infertility, and erectile dysfunction.
*   **Metabolic Syndrome:** Significant weight gain, altered glucose profiles, and altered lipid profiles are major concerns and prominent reasons for medication nonadherence. This is most prominent with Second-generation antipsychotics and is driven by antagonism of 5-HT2C receptors and H1 receptors. 

> **Mnemonic for Weight-Neutral Atypical Antipsychotics:**
> Remember the acronym **ABCZ** for atypical agents that have approximately zero weight gain (weight neutral):
> *   **A** - [[Aripiprazole]]
> *   **B** - Brexpiprazole
> *   **C** - Cariprazine
> *   **Z** - Ziprasidone

### Idiosyncratic and Specific Drug Toxicities
*   **Clozapine:** Associated with an increased risk of [[agranulocytosis]] and severe neutropenia, mandating strict blood monitoring. It also carries a 1% risk of [[myocarditis]] (usually in the first 6 weeks) and dilated cardiomyopathy. 
*   **Thioridazine:** Known to uniquely cause brown vision.
*   **Carbamazepine Interaction:** Though an antiepileptic, it is sometimes used in psychiatric settings; it must never be combined with Clozapine due to an overlapping risk of bone marrow suppression/aplastic anemia.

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
