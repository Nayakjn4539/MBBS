---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 458
---

# Thioxanthines

### Thioxanthenes 

Thioxanthenes (often referred to interchangeably as thioxanthines) represent a distinct chemical class within the broader category of typical antipsychotics (also known as first-generation antipsychotics). 

#### Representative Drugs
*   **Flupenthixol** 
*   **Thiothixene**

| Antipsychotic Class | Drug Examples | Primary Receptor Target | Primary Clinical Efficacy |
| :--- | :--- | :--- | :--- |
| **Thioxanthenes** | Flupenthixol, Thiothixene | Dopamine D2 receptors | Positive symptoms of [[schizophrenia]] |

#### Mechanism of Action
*   **Dopamine Receptor Blockade**: Thioxanthenes act primarily by blocking dopamine D2 receptors within the [[central nervous system]]. 
*   **Target Areas**: The therapeutic efficacy is largely attributed to receptor antagonism in the [[limbic system]] and mesocortical areas.
*   By inhibiting dopaminergic transmission in the mesolimbic pathway, these agents effectively suppress the overactive signaling that drives psychosis.

> [!warning] Diagram Alert
> Flowchart depicting the blockade of dopamine D2 receptors in the mesolimbic pathway and the subsequent reduction in the positive symptoms of schizophrenia

#### Clinical Indications
*   **Schizophrenia**: Highly effective for the acute and chronic management of the positive symptoms of schizophrenia, which include hallucinations, delusions, and severe agitation.
*   **Maintenance Therapy**: Flupenthixol decanoate can be administered as a long-acting depot injection every 2 to 4 weeks, which is highly beneficial for patients with a history of medication non-adherence.
*   *Note*: Like other typical antipsychotics, they possess limited efficacy against the negative symptoms of schizophrenia (e.g., apathy, blunted affect).

#### Adverse Effects
Because they are first-generation antipsychotics, thioxanthenes exhibit a side-effect profile strongly driven by non-selective dopamine blockade in multiple brain pathways (e.g., the [[nigrostriatal pathway]] and tuberoinfundibular pathway).

1. **Extrapyramidal Symptoms (EPS)**
   *   **Acute Muscular Dystonias**: Bizarre, involuntary muscle spasms occurring early in therapy (e.g., [[torticollis]], facial grimacing, lockjaw). 
   *   **Akathisia**: A distressing sense of motor restlessness and a compelling urge to pace or move continuously.
   *   **Drug-induced Parkinsonism**: Presents with resting tremors, muscle rigidity, and bradykinesia.
   *   **Tardive Dyskinesia**: Late-onset, potentially irreversible involuntary movements, primarily involving the face and jaw (e.g., lip-smacking, tongue protrusion).

2. **[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]**
   *   Blockade of [[Dopamine Precursor - Levodopa|dopamine]] in the tuberoinfundibular pathway removes the inhibitory control on prolactin secretion from the [[pituitary gland]].
   *   This results in clinical signs such as galactorrhea, [[amenorrhea]], [[gynecomastia]], and sexual dysfunction.

3. **Neuroleptic Malignant Syndrome (NMS)**
   *   A rare, life-threatening neurological emergency.
   *   Characterized by severe muscle rigidity, extreme [[hyperthermia]], autonomic instability (fluctuating [[blood pressure]] and heart rate), and altered sensorium.

4. **Other Effects**
   *   **[[Sedation]]**
   *   **[[Postural Hypotension]]** (due to peripheral alpha-adrenergic blockade)
   *   **Anticholinergic Effects** (e.g., dry mouth, blurred vision, [[urinary retention]], [[constipation]])

#### Helpful Mnemonic
To remember the major side effect profile of typical antipsychotics like thioxanthenes, remember they **"Target D2, get EPS & NMS"**:
*   **E** - Extrapyramidal symptoms (from nigrostriatal blockade)
*   **P** - Prolactin elevation (from tuberoinfundibular blockade)
*   **S** - Sedation / Sympathetic block (leading to hypotension)
*   **NMS** - Neuroleptic malignant syndrome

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
