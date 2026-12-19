---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 471
---

# Quetiapine

Quetiapine is a short-acting atypical antipsychotic (second-generation antipsychotic) widely used in psychiatric practice. It is well-known for its broad receptor-binding profile, which gives it efficacy across multiple psychiatric conditions, combined with a highly sedating side-effect profile.

#### Mechanism of Action
Quetiapine exerts its therapeutic effects and side effects through a complex interaction with multiple neurotransmitter receptors:

| Receptor Blocked | Clinical Effect / Significance |
| :--- | :--- |
| **D2 receptors** | Antagonism provides efficacy against positive symptoms of [[schizophrenia]]. It has low affinity for this receptor, which explains the minimal extrapyramidal symptoms (EPS) and very low risk of [[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]. |
| **5-HT2 receptors** | Antagonism provides efficacy against negative symptoms of schizophrenia and contributes to its classification as an atypical antipsychotic. |
| **H1 histamine receptors** | Potent antagonism leads to pronounced [[sedation]] and sleepiness. |
| **Alpha1-adrenergic receptors** | Blockade is responsible for cardiovascular side effects like [[postural hypotension]]. |
| **5-HT1A receptors & Alpha2-adrenergic receptors** | Blockade contributes to mood stabilization and antidepressant effects. |

#### Pharmacokinetics
*   **Half-life:** Short half-life of approximately 6 hours, traditionally requiring twice-daily dosing (though once-daily extended-release formulations are available).
*   **Metabolism:** Extensively metabolized in the liver, primarily by the CYP3A4 isoenzyme. 
*   **Drug Interactions:** Due to its metabolic pathway, caution is required when co-administering with CYP3A4 inhibitors (such as macrolides and azole antifungals like [[ketoconazole]]) or CYP3A4 inducers (such as [[carbamazepine]] and [[phenytoin]]).

#### Therapeutic Uses
Quetiapine is versatile and is utilized as monotherapy or adjunctive therapy for various conditions:
*   **Schizophrenia:** Effective for managing both positive and negative symptoms.
*   **[[Bipolar Disorder]]:** Highly effective in treating acute mania, bipolar depression, and acting as maintenance therapy. It is one of the preferred atypical agents for bipolar disorder.
*   **Psychosis Secondary to Mood Disorders:** Frequently utilized when psychotic features accompany mood disturbances.
*   **Major Depressive Disorder:** Used as an add-on therapy or monotherapy for depressed psychotics when standard antidepressants are insufficient.
*   **Generalized Anxiety Disorder:** Low doses are found useful as an adjuvant to SSRIs.
*   **Off-label use for Insomnia:** Due to its high sedative potential, a major portion of the daily dose is usually given at night. It is sometimes (questionably) used as a hypnotic agent in clinical settings, particularly for psychotic patients who are unable to sleep well.
*   **Pediatrics:** FDA-approved for acute mania in children and adolescents aged 10 to 17 years.

#### Adverse Effects
While generally safer regarding motor side effects compared to typical antipsychotics, quetiapine has a distinct adverse effect profile:
*   **Central Nervous System:** Pronounced sedation, drowsiness, and lethargy (most common side effect).
*   **Cardiovascular:** 
    *   Postural hypotension (orthostatic hypotension) and palpitations, particularly during dose titration.
    *   QTc prolongation, which carries a risk of [[cardiac arrhythmias]] (especially at high doses or in overdose).
*   **Metabolic:** Moderate weight gain and elevation in [[Blood glucose homeostasis|blood sugar]] levels (potentially worsening or unmasking [[diabetes mellitus]]).
*   **Autonomic:** [[Urinary retention]] or occasionally urinary incontinence, along with dry mouth and constipation.
*   **Geriatric Risk:** Like other atypical antipsychotics, it carries a warning for increased mortality in elderly patients with dementia-related psychosis.

> [!warning] Diagram Alert
> Flowchart depicting the multi-receptor binding profile of Quetiapine (D2, 5-HT2, H1, Alpha-1) mapping to their corresponding clinical benefits and adverse effects

#### Dosage and Administration
*   **Starting Dose:** Initially 50 mg/day.
*   **Titration:** Gradually increased based on clinical response and tolerability, usually up to a typical maximum of 400 mg/day (though higher doses are sometimes used depending on the specific psychiatric indication and formulation).

**Mnemonic:**
To remember the key features of Quetiapine, think of the word **QUIET**:
*   **Q** - **Q**Tc prolongation
*   **U** - **U**nique (Low EPS and Prolactin)
*   **I** - **I**nducers / Inhibitors of CYP3A4 affect its metabolism
*   **E** - **E**xtra sleep (**H1 blockade** causing severe sedation)
*   **T** - **T**reats Bipolar and Schizophrenia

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
