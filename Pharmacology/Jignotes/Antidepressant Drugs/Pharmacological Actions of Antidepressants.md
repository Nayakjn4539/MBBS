---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 518
---
# Pharmacological Actions of Antidepressants

### General Principles of Pharmacological Action
The primary pharmacological action of antidepressant drugs aims to correct the pathophysiological processes underlying depression. Their actions are primarily explained through two major interconnected hypotheses:

*   **Monoamine Hypothesis:** Depression is associated with a functional deficiency of biogenic amines such as [[norepinephrine]] (NE), [[serotonin]] (5-HT), and [[Dopamine Precursor - Levodopa|dopamine]] (DA). Antidepressants act acutely to increase the concentrations of these neurotransmitters within the [[synaptic cleft]] by blocking their reuptake via the serotonin transporter (SERT) and norepinephrine transporter (NET), or by inhibiting their degradation by the enzyme [[Monoamine Oxidase Inhibitors\|monoamine oxidase]] (MAO).
*   **Neurotrophic Hypothesis:** This hypothesis explains the *therapeutic lag* (2–4 weeks) seen with clinical antidepressant use. Prolonged enhancement of monoaminergic transmission indirectly upregulates the synthesis of brain-derived neurotrophic factor (BDNF). The release of BDNF activates membrane [[receptor tyrosine kinases]] (RTKs), specifically tropomyosin receptor kinase B (TrkB), initiating cellular responses that promote neurogenesis, axonal and dendritic proliferation, and the formation of new synaptic connections.

> [!warning] Diagram Alert
> diagram of a presynaptic neuron and synaptic cleft illustrating the blockade of SERT and NET, inhibition of MAO, and downstream postsynaptic activation of BDNF and TrkB receptors leading to neurogenesis

### Systemic Pharmacological Actions

#### 1. Central Nervous System (CNS) Actions
The effects on the [[central nervous system]] vary widely based on the patient's baseline state and the specific drug class used:
*   **In Depressed Patients:** Chronic administration elevates mood, restores functional abilities, and relieves depressive symptoms. Sleep disturbances generally improve earlier than mood and cognitive deficits. 
*   **In Normal Individuals:** Antidepressants do not typically produce euphoria. They may instead cause [[sedation]], dysphoria, or mild cognitive dulling.
*   **CNS Stimulation:** Drugs like [[bupropion]] enhance dopamine and norepinephrine transmission, mimicking weak amphetamine-like CNS stimulation, which can lower the seizure threshold and cause severe anxiety or insomnia. 
*   **Rapid Glutamatergic Modulation:** Ketamine (an NMDA receptor antagonist) blocks NMDA receptors on GABAergic interneurons, causing the disinhibition of glutamatergic neurons. This leads to a rapid surge in glutamate release, stimulating AMPA receptors and BDNF secretion, which provides rapid antidepressant and anti-suicidal effects.

#### 2. Autonomic Nervous System (ANS) Actions
Many traditional antidepressants, specifically the Antidepressant Drugs (Antidepressant Drugs), lack receptor selectivity and interact with autonomic pathways:
*   **Anticholinergic Effects:** TCAs potently block [[muscarinic receptors]], leading to dry mouth, blurred vision, [[constipation]], and [[urinary retention]]. 
*   **Alpha-1 Adrenergic Blockade:** Blockade of peripheral alpha-1 receptors leads to orthostatic hypotension, a frequent cause of falls in the elderly.
*   **Histamine H1 Receptor Blockade:** Leads to pronounced sedation and significant weight gain.

> **Mnemonic for TCA Autonomic & CNS Side Effects:**
> **A B C D E**
> *   **A**rrhythmias / Alpha-1 block (orthostatic hypotension)
> *   **B**lurred vision
> *   **C**onstipation
> *   **D**ry mouth
> *   **E**motional dulling / Excessive sedation

#### 3. Cardiovascular System (CVS) Actions
Cardiovascular actions are prominent in older drug classes and require careful monitoring:
*   **Orthostatic Hypotension:** Primarily caused by TCAs, MAOIs, and some [[atypical antidepressants]] (like [[trazodone]]).
*   **[[Tachycardia]] and Arrhythmogenesis:** Due to marked anticholinergic effects and direct interference with cardiac conduction pathways (prolonging the QT interval and QRS complex), leading to potentially fatal [[cardiac arrhythmias]] in overdose.

---

### Pharmacological Profiles by Drug Class

The table below breaks down the specific pharmacological actions categorized by the major classes of antidepressant medications.

| Drug Class | Mechanism of Action | Representative Agents | Key Pharmacological Actions & Clinical Notes |
| :--- | :--- | :--- | :--- |
| **[[Selective Serotonin Reuptake Inhibitors]] (SSRIs)** | Selectively inhibit SERT, blocking serotonin reuptake without significantly affecting norepinephrine. | [[Fluoxetine]], [[Sertraline]], [[Paroxetine]], [[Citalopram]] | High efficacy with minimal ANS/CVS actions. May cause insomnia, gastrointestinal disturbances, and sexual dysfunction. Do not co-administer with MAOIs due to risk of serotonin syndrome. |
| **Serotonin/Norepinephrine Reuptake Inhibitors (SNRIs)** | Inhibit both SERT and NET, increasing synaptic serotonin and norepinephrine. | [[Venlafaxine]], [[Duloxetine]], [[Desvenlafaxine]] | Efficacious for depression and chronic pain/neuropathic pain. Lack significant antihistaminic and anticholinergic side effects compared to TCAs. |
| **Tricyclic Antidepressants (TCAs)** | Non-selectively block reuptake of norepinephrine and serotonin; also block muscarinic, alpha-1, and H1 receptors. | Amitriptyline, [[Imipramine]], Nortriptyline | High potential for orthostatic hypotension, weight gain, [[Common pre-operarive problems and management#Arrhythmias\|arrhythmias]], and severe anticholinergic effects. Used for major depression and [[Anaesthesia and Pain Relief#Chronic Pain\|chronic pain]]. |
| **Monoamine Oxidase Inhibitors (MAOIs)** | Irreversibly or reversibly inhibit MAO enzyme in mitochondria, preventing oxidative deamination of NE, DA, and 5-HT. | Phenelzine, Tranylcypromine, Selegiline | Permits neurotransmitters to accumulate and leak into the synaptic space. Associated with severe drug-food interactions. Ingestion of tyramine (in aged cheese, red wine) causes a massive catecholamine release resulting in a hypertensive crisis. |
| **Atypical Antidepressants** | Diverse and novel pharmacological mechanisms that do not fit into the standard reuptake inhibitor profiles. | Bupropion, [[Mirtazapine]], Trazodone | **Bupropion:** Increases DA and NE; causes anxiety and lowers seizure threshold but lacks sexual side effects. <br>**Mirtazapine:** Blocks presynaptic alpha-2 receptors (increasing NA and 5-HT release) and blocks 5-HT2 receptors and 5-HT3 receptors; highly sedating. <br>**Trazodone:** 5-HT2 antagonist; strong sedation and risk of [[priapism]]. |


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
