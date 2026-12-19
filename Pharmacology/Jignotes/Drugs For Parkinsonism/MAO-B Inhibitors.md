---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Parkinsonism
up: 437
---

# MAO-B Inhibitors

### Mechanism of Action
Monoamine oxidase B (MAO-B) is a mitochondrial enzyme predominantly found in the [[central nervous system]] that is responsible for the oxidative deamination and degradation of [[Dopamine Precursor - Levodopa|dopamine]]. 
*   **Enzyme Inhibition:** By selectively inhibiting this enzyme, MAO-B inhibitors prevent the breakdown of both endogenous dopamine and exogenously synthesized dopamine (derived from administered levodopa) within the striatum. 
*   **Therapeutic Effect:** This blockade prolongs the dwell time and increases the concentration of dopamine in the synaptic cleft, thereby enhancing dopaminergic neurotransmission and alleviating the motor symptoms of [[Parkinson's disease]].

> [!warning] Diagram Alert
> flowchart showing the metabolism of dopamine by monoamine oxidase B into DOPAC and the inhibitory action of MAO-B inhibitors

### Classification and Specific Agents

| Drug | Type of Inhibition | Unique Pharmacological Features |
| :--- | :--- | :--- |
| **Selegiline** | Irreversible | Undergoes hepatic metabolism into amphetamine and methamphetamine, which possess CNS-stimulating properties. Available in oral and transdermal formulations (transdermal primarily used for depression). |
| **Rasagiline** | Irreversible | Approximately five times more potent than selegiline. It does *not* metabolize into amphetamine derivatives, leading to a different side effect profile. |
| **Safinamide** | Reversible | Acts as a reversible MAO-B inhibitor. Additionally, it blocks voltage-gated sodium channels and modulates stimulated glutamate release. |

### Clinical Indications
*   **Early Parkinson's disease (Monotherapy):** Used as initial monotherapy in mild disease to provide symptomatic relief. It may delay the need for levodopa therapy.
*   **Advanced Parkinson's disease (Adjunctive Therapy):** Used in combination with levodopa/carbidopa to prolong the action of levodopa. This helps to significantly reduce "wearing-off" phenomena, "on-off" motor fluctuations, and extends the "on" time in patients.

### Adverse Effects
Because they potentiate dopaminergic activity, these agents share several side effects with other anti-parkinsonian drugs, alongside drug-specific reactions.
*   **Central Nervous System:** Worsening of pre-existing dyskinesia (usually requires a downward dosage adjustment of concurrent levodopa), hallucinations, and confusion. 
*   **Stimulant Effects:** Because selegiline is metabolized to amphetamine, it frequently causes insomnia, anxiety, and agitation. *Clinical Pearl: Instruct the patient to take the last dose of selegiline no later than early afternoon to prevent sleep disturbances.*
*   **Gastrointestinal:** Nausea and anorexia.
*   **Cardiovascular:** Orthostatic hypotension.

### Important Drug Interactions & Contraindications
*   **Serotonin Syndrome:** A potentially fatal interaction occurs when MAO-B inhibitors are co-administered with serotonergic agents. They are strictly contraindicated for use with [[selective serotonin reuptake inhibitors]] (SSRIs), serotonin-norepinephrine reuptake inhibitors (SNRIs), Antidepressant Drugs (TCAs), and the opioid meperidine.
*   **The Cheese Reaction (Hypertensive Crisis):** The intestinal enzyme Monoamine oxidase A (MAO-A) degrades dietary tyramine (found in aged cheese, red wine, cured meats). At recommended therapeutic doses, selegiline and rasagiline are highly selective for MAO-B and do not inhibit MAO-A, meaning strict dietary tyramine restrictions are usually unnecessary. However, at higher-than-recommended doses, they lose their selectivity, inhibiting MAO-A and risking a severe hypertensive crisis due to the accumulation of systemic tyramine.

### Mnemonic
To remember the three main MAO-B inhibitors and their core properties, remember: **"MAO'S Rapid Decline"**
*   **M**AO-B inhibitors
*   **S**afinamide (reversible)
*   **S**elegiline (**S**timulates - causes insomnia due to amphetamine metabolites)
*   **R**asagiline (No amphetamines)
*   **D**elay **D**opamine **D**egradation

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
