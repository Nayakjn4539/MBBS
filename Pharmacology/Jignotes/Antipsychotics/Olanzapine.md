---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 466
---

# Olanzapine

## Overview
*   **Class:** Atypical antipsychotic (Second-generation antipsychotic).
*   **Indications:**
    *   [[Schizophrenia]] (effective in improving both positive and negative symptoms).
    *   Schizoaffective disorders.
    *   Acute mania and maintenance therapy for [[bipolar disorder]].
    *   **Off-label use:** Used as an antiemetic for the prevention of chemotherapy-induced nausea and vomiting (specifically delayed emesis, often in combination with a corticosteroid and a 5-HT3 antagonist) and refractory non-chemotherapy-induced nausea and vomiting.

## Mechanism of Action
*   **Receptor Blockade:** Olanzapine exerts its effects by blocking multiple receptors across different systems.
    *   **Dopamine receptors (D1-D4, mainly D2):** It has a weaker D2 receptor blockade compared to typical antipsychotics, which is sufficient to treat psychotic symptoms but mild enough to prevent severe motor side effects.
    *   **Serotonin 5-HT2 receptors:** Blockade contributes to its "atypical" profile and its efficacy in treating the negative symptoms of schizophrenia.
    *   **[[Muscarinic receptors]]:** Potent antimuscarinic activity.
    *   **Histamine H1 receptors:** Antagonism leads to significant sedation.
    *   **Alpha-1 adrenergic receptors and Alpha-2 adrenergic receptors.**

> [!warning] Diagram Alert
> Flowchart illustrating the multiple receptor blockade profile of Olanzapine (D2, 5-HT2, M1, H1, Alpha) and the corresponding therapeutic or adverse effects for each pathway

## Pharmacokinetics
*   **Absorption:** Well absorbed following oral administration.
*   **Metabolism:** Primarily metabolized in the liver by the **CYP1A2** isoenzyme and glucuronyl transferase.
*   **Half-life:** The elimination half-life (t½) is 24–30 hours, which permits convenient once-daily dosing.
*   **Formulations:** Available as standard oral tablets, orally dissolving tablets (ODT), acute intramuscular (IM) injections, and as a long-acting injectable (LAI) formulation known as **olanzapine pamoate**.

## Adverse Effects
*   **Metabolic Complications:** This is the most prominent and problematic adverse effect profile of olanzapine.
    *   Significant **weight gain** and obesity.
    *   Impairment of glucose tolerance or worsening of pre-existing [[diabetes mellitus]].
    *   Elevated serum triglycerides and [[hyperlipidemia]].
    *   *Note:* A combination tablet of olanzapine with **samidorphan** (a mu-opioid receptor antagonist) has been developed to blunt the endorphin signals that reinforce eating behaviors, helping to mitigate this weight gain.
*   **Anticholinergic Effects:** Due to potent muscarinic receptor blockade, patients frequently experience dry mouth, [[constipation]], and blurred vision.
*   **Central Nervous System Effects:** 
    *   **[[Sedation]]** is very common due to strong H1 receptor blockade.
    *   **[[Seizures]]:** It is more epileptogenic than high-potency phenothiazines, carrying a dose-dependent seizure risk (incidence of about 0.9%).
*   **Cerebrovascular Effects:** The incidence of [[Stroke and Rheumatic Heart Disease|stroke]] may be increased when used in elderly patients, particularly those with dementia-related psychosis.
*   **Favorable Side-Effect Profile:**
    *   **Low Extrapyramidal Symptoms (EPS):** Because of the weaker D2 blockade, motor side effects like [[dystonia]] or parkinsonism are less frequent.
    *   **Low [[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]:** Causes very little rise in prolactin levels.
    *   **No [[Agranulocytosis]]:** Unlike its structural relative [[clozapine]], olanzapine has not been associated with severe, life-threatening drops in white blood cell counts.

### Mnemonic for Olanzapine Side Effects
**"O" for Olanzapine, "O" for Obesity and "O" for Ouch, my mouth is dry!**
*   **O**besity (Weight gain, metabolic syndrome)
*   **L**ipids increased
*   **A**nticholinergic effects (Dry mouth, constipation)
*   **N**eurological (Sedation, Seizures)
*   **Z**ero agranulocytosis
*   **A**ntipsychotic 

## Drug Interactions
*   Because olanzapine is extensively metabolized by **CYP1A2**, drugs or habits that induce this enzyme (such as tobacco smoking) can significantly increase its clearance, requiring dosage adjustments. Similarly, CYP1A2 inhibitors can raise its plasma levels, increasing the risk of toxicity.

## Dosage and Administration
*   **Typical Dose:** 5–20 mg/day for schizophrenia and mania. 
*   In the treatment of acute mania, it can be administered via IM injection, with beneficial effects becoming evident in 1-3 days. It is often combined with [[lithium]] or valproate for greater efficacy in bipolar management.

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
