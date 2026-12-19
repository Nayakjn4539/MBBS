---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 478
---

# Atypical Antipsychotics for Bipolar Disorder

### Role of [[Atypical Antipsychotics]] in [[Bipolar Disorder]]

Atypical Antipsychotics (also known as Second-Generation Antipsychotics or SGAs) have become a cornerstone in the pharmacological management of Bipolar Disorder. They are favored over older Typical Antipsychotics because they carry a significantly lower risk of Extrapyramidal Symptoms and Tardive Dyskinesia, while offering broad-spectrum efficacy across different phases of the illness.

#### 1. Management of Acute Mania
Atypical Antipsychotics are highly effective and rapid-acting in controlling the agitation, aggression, and psychotic features characteristic of an Acute Manic Episode.
*   **First-Line Oral Agents:** [[Olanzapine]], [[Risperidone]], [[Aripiprazole]], [[Quetiapine]], [[Ziprasidone]], and Asenapine.
*   **Speed of Onset:** Aripiprazole is often considered a drug of choice (DOC) for Acute Mania due to its exceptionally fast onset of action. 
*   **Parenteral Therapy:** For severe cases requiring urgent control (e.g., violent behavior), intramuscular (IM) Olanzapine is highly effective. (Note: IM Haloperidol, a typical agent, is also commonly used in emergencies).
*   **Combination Therapy:** They can be used as monotherapy or combined with classic Mood Stabilizers like [[Lithium]] or Valproate to achieve a faster and more robust response in severe or treatment-resistant cases.

#### 2. Management of Bipolar Depression
While most antipsychotics excel at treating mania, only a select few possess specific antidepressant properties that make them effective for the depressive phase of Bipolar Disorder.
*   **Approved Monotherapies:** Quetiapine, Lurasidone, Cariprazine, Lumateperone, and Amisulpride.
*   **Approved Combination Therapy:** The combination formulation of Olanzapine and [[Fluoxetine]] (an SSRI) is specifically FDA-approved for treating Bipolar Depression.

#### 3. Maintenance Therapy
To prevent relapses into either manic or depressive episodes, several SGAs are utilized for long-term maintenance.
*   Drugs like Olanzapine, Aripiprazole, and Quetiapine are extensively used.
*   They are often used as an adjunct to classic Mood Stabilizers or as monotherapy depending on patient tolerance and the predominant polarity of their illness.

> [!warning] Diagram Alert
> flowchart showing the clinical algorithm for selecting atypical antipsychotics based on the phase of bipolar disorder (acute mania, bipolar depression, or maintenance therapy)

### Mechanisms of Action in Mood Stabilization

The efficacy of SGAs in Bipolar Disorder relies on a complex interplay of receptor antagonism and partial agonism across multiple neurotransmitter pathways. 

| Drug | Putative Antidepressant / Mood Stabilizing Mechanism |
| :--- | :--- |
| **General SGAs** | Blockade of Dopamine D2 Receptors (controls manic psychosis) and Serotonin 5-HT2A Receptors. |
| **Olanzapine, Quetiapine** | 5-HT2C Antagonism (especially via Norquetiapine, the active metabolite of Quetiapine). |
| **Lurasidone, Amisulpride** | 5-HT7 Antagonism. |
| **Aripiprazole, Cariprazine, Brexpiprazole** | Dopamine D3 Partial Agonism (blocks autoreceptors on the cell body of mesocortical DA neurons, increasing prefrontal glutamatergic activity). |
| **Lumateperone** | Combination of 5-HT2A Antagonism and Dopamine D1 Activation. |

### Adverse Effects and Clinical Monitoring

While Atypical Antipsychotics successfully circumvent the severe motor side effects of older drugs, they introduce a significant burden of metabolic complications that require strict monitoring of lipid profiles and fasting glucose.

*   **[[Metabolic Syndrome]]:** Includes pronounced weight gain, [[Hyperlipidemia]], and [[Diabetes Mellitus]] (insulin resistance).
    *   *Highest Risk:* Olanzapine and [[Clozapine]] (Note: Clozapine is rarely used for bipolar disorder unless it is highly refractory).
*   **Weight-Neutral Antipsychotics:** 
    *   *Mnemonic:* Remember **ABCZ** (+ L) for drugs with the lowest risk of weight gain.
        *   **A** - Aripiprazole
        *   **B** - Brexpiprazole
        *   **C** - Cariprazine
        *   **Z** - Ziprasidone
        *   **L** - Lurasidone
*   **Extrapyramidal Symptoms (EPS):** Risk is generally low but remains dose-dependent. Risperidone has the highest risk of EPS among the atypicals at higher doses.
*   *[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]]:** Notably seen with Risperidone and its active metabolite [[Paliperidone]].

### Summary Table: Utility of Select Agents in Bipolar Phases

| Atypical Antipsychotic | Efficacy in Acute Mania | Efficacy in Bipolar Depression | Efficacy in Maintenance Therapy |
| :--- | :--- | :--- | :--- |
| **Aripiprazole** | Yes (Fastest acting) | Adjunct only | Yes |
| **Quetiapine** | Yes | Yes | Yes |
| **Olanzapine** | Yes | Yes (Only combined with Fluoxetine) | Yes |
| **Lurasidone** | No | Yes | No |
| **Cariprazine** | Yes | Yes | No |
| **Ziprasidone** | Yes | No | Yes (Usually as an adjunct) |
| **Risperidone** | Yes | No | Yes (Often via depot injection) |

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
