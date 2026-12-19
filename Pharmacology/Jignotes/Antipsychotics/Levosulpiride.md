---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 462
---

# Levosulpiride

### Levosulpiride and Substituted Benzamides

**Overview and Classification**
*   Levosulpiride belongs to the class of [[Atypical Antipsychotics]] and is chemically classified as a substituted Benzamide derivative.
*   Other notable pharmacologically similar drugs in this specific subclass include Sulpiride and Amisulpride.
*   These agents exhibit a dual functionality in clinical practice: they act as an Antipsychotic in psychiatry and as a Prokinetic and Antiemetic in gastroenterology.

**Mechanism of Action**
*   The primary mechanism involves acting as a highly selective antagonist at Dopamine D2 receptors and Dopamine D3 receptors.
*   Unlike typical antipsychotics and other broad-spectrum atypical agents, substituted benzamides lack significant affinity for muscarinic, alpha-adrenergic, or histaminergic receptors.

> [!warning] Diagram Alert
> flowchart showing selective D2/D3 receptor blockade in the mesolimbic pathway leading to reduction in positive symptoms of schizophrenia, alongside blockade in the chemoreceptor trigger zone (CTZ) leading to antiemetic effects

**Therapeutic Indications**
*   *Psychiatric Uses:*
    1.  **[[Schizophrenia]]**: Effective in managing the symptoms of schizophrenia.
    2.  **Unipolar depression**: Used as an adjunctive treatment, typically administered at lower dosages.
*   *Non-Psychiatric Uses:*
    1.  **Postoperative nausea and vomiting (PONV)**: Used effectively for the prophylaxis and acute treatment of PONV.
    2.  **Gastrointestinal motility disorders**: Utilized as a Prokinetic agent.

**Adverse Effects**
While Atypical Antipsychotics generally have a safer overall profile regarding motor side effects compared to classical neuroleptics, the benzamide class presents with a highly specific side effect profile:
*   *Neurological:* They carry higher rates of Extrapyramidal symptoms (EPS) compared to other atypical agents, which can manifest as dystonia, parkinsonism, or akathisia.
*   *Endocrine:* There is a notably high propensity to cause [[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]] due to the strong D2 blockade in the tuberoinfundibular pathway.
*   *Cardiovascular:* They pose a significant risk for [[QT interval]] prolongation, potentially leading to dangerous arrhythmias.
*   *Favorable Metabolic Profile:* Unlike many other atypical agents (such as olanzapine or clozapine), benzamides carry a very low risk of Metabolic adverse effects, making them weight-neutral and safer regarding dyslipidemia and insulin resistance.

**Contraindications and Precautions**
To prevent severe, life-threatening complications, these agents must be strictly avoided or used with extreme caution in patients with:
*   Preexisting [[Common pre-operarive problems and management#Arrhythmias|Arrhythmias]] or cardiac conduction disorders.
*   Electrolyte abnormalities.
*   Congestive heart failure.
*   Renal impairment.
*   Concomitant use of other medications known to prolong the QT interval (e.g., [[Ondansetron]]).

**Mnemonic for Benzamide Antipsychotics Profile**
*Remember the acronym **HEQ-M** for the unique side-effect profile of benzamide derivatives (like Amisulpride/Sulpiride/Levosulpiride):*
*   **H** - **H**yperprolactinemia (High risk)
*   **E** - **E**PS (Higher risk among atypical antipsychotics)
*   **Q** - **Q**T prolongation
*   **M** - **M**etabolic effects are LOW

### Summary Table: Benzamide Atypical Antipsychotics

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Atypical Antipsychotics (Benzamide derivatives) |
| **Primary Target** | Dopamine D2 receptors and Dopamine D3 receptors |
| **Key Indications** | Schizophrenia, Unipolar depression, PONV, GI motility disorders |
| **Major Toxicities** | Hyperprolactinemia, Extrapyramidal symptoms, QT prolongation |
| **Metabolic Risk** | Low risk of Metabolic adverse effects |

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
