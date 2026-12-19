---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 500
---
# Citalopram

Citalopram is a widely prescribed psychotropic medication belonging to the class of [[Selective Serotonin Reuptake Inhibitors]] (SSRIs). It is a first-line antidepressant utilized for the management of depression and various anxiety disorders.

### Mechanism of Action
*   Citalopram exerts its therapeutic effect by selectively blocking the serotonin transporter (SERT) located on the presynaptic neuronal membrane.
*   This blockade inhibits the reuptake of the neurotransmitter [[serotonin]] (5-HT) from the synaptic cleft back into the presynaptic terminal.
*   The resulting accumulation of serotonin in the synaptic space leads to enhanced and prolonged postsynaptic serotonergic neurotransmission.
*   Unlike older antidepressants, citalopram is highly selective for SERT and exhibits little to no significant affinity for the norepinephrine transporter (NET) or the dopamine transporter (DAT).

> [!warning] Diagram Alert
> Illustration of a serotonergic synapse showing Citalopram blocking the SERT on the presynaptic membrane, leading to an accumulation of serotonin molecules in the synaptic cleft and their binding to postsynaptic 5-HT receptors.

### Pharmacokinetics and Metabolism
*   **Metabolism:** Citalopram is extensively metabolized in the liver, primarily by the [[cytochrome P450]] isoenzyme CYP2C19. 
*   **Genetic Polymorphisms:** Because CYP2C19 is highly polymorphic, patients at the extremes of enzymatic activity require clinical consideration. Ultra-rapid metabolizers may experience failure of therapy due to rapid clearance, while poor metabolizers are at risk of drug toxicity, necessitating dose reductions.
*   **Enzyme Inhibition:** Compared to other SSRIs like [[fluoxetine]] or [[paroxetine]], citalopram is a relatively weak inhibitor of CYP enzymes. This makes it a favorable therapeutic choice for patients on complex multidrug regimens, as it carries a lower risk of pharmacokinetic drug interactions.

### Therapeutic Indications
*   Major Depressive Disorder (MDD)
*   Anxiety disorders
*   Obsessive-Compulsive Disorder (OCD)
*   Posttraumatic Stress Disorder (PTSD)

### Dosage and Administration
*   **Typical Dose:** 20–40 mg/day.
*   **Therapeutic Lag:** As with most antidepressants, citalopram exhibits a delayed onset of clinical action. While sleep disturbances may improve early in treatment, significant amelioration of mood and cognitive deficits typically requires 3 to 4 weeks of continuous therapy. 

### Adverse Effects
Citalopram is generally well-tolerated and lacks the severe anticholinergic effects, orthostatic hypotension, and intense [[sedation]] frequently associated with Antidepressant Drugs (Antidepressant Drugs).

| System / Category | Specific Adverse Effects | Frequency / Severity |
| :--- | :--- | :--- |
| **Gastrointestinal** | Nausea, [[Epidemiology & control of acute diarrheal disease\|diarrhea]], abdominal cramps | Moderately Severe (often transient) |
| **Sexual Function** | Anorgasmia, delayed ejaculation, decreased libido | Moderately Severe |
| **Central Nervous System** | Mild agitation, insomnia, vivid dreams | Minimal to Mild |
| **Metabolic / Weight** | Weight gain | Negligible |
| **Cardiovascular** | Hypotension, [[Common pre-operarive problems and management#Arrhythmias\|arrhythmias]] | Negligible |
| **Psychiatric** | Increased risk of suicidal thoughts or behavior (especially in youth); possible precipitation of mania or hypomania in patients with [[bipolar disorder]] | Rare but critical |

### Drug Interactions
*   **Monoamine Oxidase Inhibitors (MAOIs):** Absolute contraindication. Co-administration of citalopram and MAOIs blocks both the reuptake and the degradation of serotonin, triggering a potentially fatal Serotonin Syndrome. A strict washout period of at least 2 weeks is required when switching between these drug classes.
*   **Other Serotonergic Agents:** Concurrent use with other drugs that increase serotonin (e.g., SNRIs, TCAs, St. John's wort) further increases the risk of Serotonin Syndrome.

### Mnemonic for Citalopram and SSRI Side Effects
**SSRIs** make patients experience **S-S-R-I**:
*   **S**tomach upset (Nausea, diarrhea)
*   **S**exual dysfunction (Anorgasmia, decreased libido)
*   **R**estlessness (Mild agitation, insomnia)
*   **I**deation of suicide (Increased risk to monitor in young populations)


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
