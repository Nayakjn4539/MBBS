---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 463
---

# Atypical Antipsychotics

### Atypical Antipsychotics (Second-Generation Antipsychotics)

Atypical Antipsychotics, also known as Second-Generation Antipsychotics (SGAs), are a primary pharmacological class used for the management of psychotic disorders. Unlike typical (first-generation) antipsychotics, they have a lower propensity to cause Extrapyramidal Symptoms (EPS) and provide efficacy against both the positive and negative symptoms of [[Schizophrenia]].

#### Mechanism of Action
*   **Dual Receptor Antagonism:** The primary mechanism involves combined 5-HT2A receptor antagonism and weak D2 receptor antagonism. 
*   **EPS Mitigation:** The blockade of central 5-HT2A receptors leads to an increase in [[Dopamine Precursor - Levodopa|Dopamine]] release in certain brain regions (like the striatum), which mitigates the Extrapyramidal Symptoms typically caused by D2 blockade.
*   **Partial Agonists (Exceptions):** [[Aripiprazole]], Brexpiprazole, and Cariprazine possess a unique mechanism. They act as partial agonists at D2 receptors and 5-HT1A receptors, while acting as antagonists at 5-HT2A receptors.

> [!warning] Diagram Alert
> Flowchart illustrating the dual blockade of D2 and 5-HT2A receptors and the resultant downstream effects on dopamine pathways

#### Key Drugs in the Class
*   [[Clozapine]]
*   [[Olanzapine]]
*   [[Risperidone]] 
*   [[Paliperidone]] (The active metabolite of Risperidone)
*   [[Quetiapine]]
*   [[Ziprasidone]]
*   Lurasidone
*   Aripiprazole
*   Amisulpride

#### Therapeutic Uses
*   **Schizophrenia:** Effective for positive symptoms (delusions, hallucinations) and negative symptoms (apathy, blunted affect, social withdrawal). Risperidone is particularly noted for improving negative symptoms.
*   **[[Bipolar Disorder]] and Acute Mania:** Used as monotherapy or as an adjunct (e.g., combined with [[Lithium]] or Valproate) for mood stabilization and acute manic episodes.
*   **Major Depressive Disorder:** Certain SGAs (like Aripiprazole) are used as adjunctive treatments for refractory depression.
*   **[[Parkinson's disease]]:** Clozapine and Quetiapine are preferred for treating drug-induced Psychosis in Parkinson's patients due to their minimal EPS liability.
*   **Agitation and Insomnia:** Olanzapine (IM formulation) can rapidly control agitation. Quetiapine is highly sedating and is sometimes (questionably) prescribed off-label for insomnia.

#### Pharmacokinetics
*   **Absorption:** Most are well-absorbed orally. However, the absorption of Ziprasidone, Lurasidone, and Paliperidone is significantly increased when taken with food.
*   **Metabolism:** Extensively metabolized in the liver via the Cytochrome P450 system (specifically CYP2D6, CYP1A2, and CYP3A4). 
*   **Long-Acting Injectables (LAI):** Several drugs (e.g., Risperidone, Paliperidone, Olanzapine, Aripiprazole) are formulated as long-acting microspheres or lipid-based injections administered every 2–4 weeks to improve patient compliance.

#### Adverse Effects and Toxicity

**1. Metabolic Effects**
SGAs are notorious for causing [[Metabolic Syndrome]], which includes significant weight gain, dyslipidemia, hyperglycemia, and new-onset [[Diabetes Mellitus]]. Patients require regular monitoring of lipid and glucose profiles.
*   **High Risk:** Clozapine, Olanzapine
*   **Moderate Risk:** Risperidone, Quetiapine
*   **Low/Weight Neutral Risk:** Use the mnemonic **ABCZ** 
    *   **A** - Aripiprazole
    *   **B** - Brexpiprazole
    *   **C** - Cariprazine
    *   **Z** - Ziprasidone

**2. Endocrine Effects**
*   Blockade of dopamine in the tuberoinfundibular pathway leads to [[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]].
*   Symptoms include amenorrhea, galactorrhea, gynecomastia, infertility, and erectile dysfunction.
*   Highest risk is associated with Risperidone and Paliperidone.

**3. Cardiovascular & Autonomic Effects**
*   **Orthostatic hypotension:** Due to alpha-1 adrenergic receptor blockade.
*   **QTc prolongation:** Can lead to dangerous arrhythmias (Torsades de pointes). Highest risk is seen with Ziprasidone and Quetiapine.
*   **Anticholinergic effects:** Dry mouth, constipation, and blurred vision (prominent with Clozapine and Olanzapine).

**4. Neurological Effects**
*   **Sedation:** Due to histamine H1 receptor blockade. Highly sedating agents include Quetiapine, Olanzapine, and Clozapine.
*   **Neuroleptic Malignant Syndrome (NMS):** A rare but life-threatening reaction characterized by muscle rigidity, hyperthermia, altered mental status, and autonomic instability. Treated by discontinuing the drug and administering Dantrolene or [[Bromocriptine]].

#### Specific Drug Highlights

| Drug | Clinical Pearls & Distinguishing Features |
| :--- | :--- |
| **Clozapine** | Reserved for treatment-resistant Schizophrenia. Has the lowest risk for EPS. **Major toxicities:** High risk of [[Agranulocytosis]] (requires strict regular WBC/ANC monitoring), dose-dependent [[Seizures]], severe weight gain, and sialorrhea. |
| **Risperidone** | Best for negative symptoms. At higher doses, it behaves like a typical antipsychotic, increasing the risk of EPS. Highest risk for Hyperprolactinemia. |
| **Olanzapine** | Excellent efficacy but notorious for causing massive weight gain and severe metabolic disturbances. |
| **Quetiapine** | Highly sedating (strong H1 blockade). Very low EPS risk, making it a drug of choice for psychosis in Parkinson's disease. |
| **Aripiprazole** | Unique D2 partial agonist. Weight-neutral and non-sedating. Common side effect is akathisia (restlessness). |
| **Ziprasidone** | Weight-neutral. Must be taken with a heavy meal (500 kcal). Carries a significant risk for QTc prolongation. |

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
