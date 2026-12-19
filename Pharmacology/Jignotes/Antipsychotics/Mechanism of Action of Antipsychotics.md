---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 449
---

# Mechanism of Action of Antipsychotics

### Basis of Antipsychotic Action: The Dopamine Hypothesis

The primary mechanism of all antipsychotic drugs (also known as neuroleptics) revolves around the **dopamine hypothesis** of [[schizophrenia]] and psychosis. This hypothesis posits that psychotic symptoms result from an overactivity of [[Dopamine Precursor - Levodopa|dopamine]] in specific regions of the [[central nervous system]]. 

Antipsychotics exert their therapeutic effects primarily by altering neurotransmission through the blockade of the dopamine D2 receptor.

> [!warning] Diagram Alert
> flowchart showing the four dopaminergic pathways in the brain and the clinical effect of dopamine blockade in each pathway

### Classification and Specific Mechanisms

#### 1. Typical Antipsychotics (First-Generation Antipsychotics)
Conventional or first-generation antipsychotics (e.g., [[chlorpromazine]], haloperidol, fluphenazine) act primarily as competitive antagonists at the dopamine D2 receptor.

*   **Target Area:** Their therapeutic efficacy in treating **positive symptoms** (e.g., hallucinations, delusions, agitation) relies strictly on blocking $D_2$ receptors in the mesolimbic pathway.
*   **Receptor Occupancy:** A high degree of $D_2$ receptor blockade (often >80%) is required for clinical efficacy, which intrinsically links them to a higher risk of adverse motor effects.
*   **Limitations:** Because they non-selectively block $D_2$ receptors across all brain pathways, they severely suppress dopamine in the [[nigrostriatal pathway]] (causing extrapyramidal symptoms) and the tuberoinfundibular pathway (causing [[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]). 

#### 2. Atypical Antipsychotics (Second-Generation Antipsychotics)
Second-generation antipsychotics (e.g., [[clozapine]], [[olanzapine]], [[risperidone]], [[quetiapine]]) share a dual mechanism of action. They act as antagonists at both the serotonin 5-HT2A receptor and the dopamine D2 receptor.

*   **Receptor Profile:** They characteristically possess a higher affinity for the serotonin 5-HT2A receptor than for the dopamine D2 receptor. 
*   **Clinical Advantages:** 
    *   **Negative Symptoms:** The modulation of [[serotonin]] receptors helps alleviate the **negative symptoms** (e.g., apathy, blunted affect, anhedonia) of schizophrenia.
    *   **Reduced Motor Side Effects:** The $5-HT_{2A}$ antagonism facilitates the release of dopamine in the nigrostriatal pathway, which competes with the $D_2$ blockade. This significantly lowers the risk of extrapyramidal symptoms and tardive dyskinesia.

#### 3. Partial Agonists (Third-Generation Antipsychotics)
Some newer agents (e.g., [[aripiprazole]], cariprazine) utilize a unique mechanism.
*   They act as **partial agonists** at the dopamine D2 receptor and the serotonin 5-HT1A receptor.
*   They act as antagonists at the serotonin 5-HT2A receptor.
*   **Effect:** By acting as partial agonists, they stabilize dopamine levels—lowering excessive activity in the mesolimbic pathway while boosting deficient activity in the mesocortical pathway.

> [!warning] Diagram Alert
> mechanism of action of typical versus atypical antipsychotics at the synaptic cleft

### Off-Target Receptor Blockade and Associated Side Effects

Both typical and atypical antipsychotic agents are "dirty drugs," meaning they bind to multiple other neurotransmitter receptors outside of their intended targets. This broad receptor blockade is responsible for their diverse and often burdensome side effect profiles.

**Table: Mechanisms of Off-Target Side Effects**

| Receptor Blocked | Anatomical Site/Pathway | Clinical Consequence |
| :--- | :--- | :--- |
| **Dopamine D2 receptor** | Mesolimbic pathway | Decreased positive symptoms *(Therapeutic effect)* |
| **Dopamine D2 receptor** | Nigrostriatal pathway | Extrapyramidal symptoms (e.g., acute dystonia, akathisia, parkinsonism), tardive dyskinesia |
| **Dopamine D2 receptor** | Tuberoinfundibular pathway | Hyperprolactinemia, galactorrhea, [[amenorrhea]], [[gynecomastia]] |
| **Serotonin 5-HT2A receptor** | Mesocortical pathway | Decreased negative symptoms, lower incidence of EPS *(Therapeutic effect)* |
| **Alpha-1 adrenergic receptor** | Peripheral vasculature | Orthostatic hypotension, dizziness, failure of ejaculation |
| **Histamine H1 receptor** | Central nervous system | Sedation, weight gain, increased appetite |
| **Muscarinic M1 receptor** | Parasympathetic nervous system & Central nervous system | Anticholinergic effects: dry mouth, blurred vision, [[urinary retention]], constipation, confusion |

> **Mnemonic for Receptors Blocked by Antipsychotics:**
> Think **"DASH-M"** to remember the blockade targets that cause effects and side effects!
> **D** - **Dopamine D2 receptor** (EPS, prolactin elevation)
> **A** - **Alpha-1 adrenergic receptor** (Hypotension)
> **S** - **Serotonin 5-HT2A receptor** (Negative symptom relief)
> **H** - **Histamine H1 receptor** (Heavy/Weight gain, sedation)
> **M** - **Muscarinic M1 receptor** (Dry mouth, constipation)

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
