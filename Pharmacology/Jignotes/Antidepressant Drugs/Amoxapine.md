---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 514
---

# Amoxapine

**Amoxapine** is a tetracyclic compound that is primarily classified as an antidepressant, but it possesses a unique pharmacological profile due to its structural and functional similarities to antipsychotic drugs. 

#### Chemical Background
*   **Chemical relationship**: It is chemically related to the antipsychotic drug [[Loxapine]]. 
*   **Active Metabolite**: Amoxapine itself is one of the active metabolites formed in the body after the administration of Loxapine.

#### Mechanism of Action
Unlike most traditional antidepressants, Amoxapine exhibits a dual mechanism of action, giving it both antidepressant properties and neuroleptic properties (antipsychotic properties):
1.  **Noradrenaline reuptake inhibition**: It blocks the reuptake of [[Norepinephrine|noradrenaline]] (NA) into the presynaptic nerve terminals, increasing the availability of this neurotransmitter in the synaptic cleft to elevate mood.
2.  **Dopamine D2 receptor blockade**: Uniquely, it also acts as an antagonist at dopamine D2 receptors in the brain, contributing to its antipsychotic effects.

> [!warning] Diagram Alert
> illustration showing a synapse where amoxapine simultaneously blocks the presynaptic noradrenaline reuptake transporter and the postsynaptic dopamine D2 receptor

#### Clinical Uses
Due to its mixed pharmacological nature, Amoxapine is specifically suited for certain clinical scenarios:
*   **Psychotic depression**: It is highly useful for patients suffering from severe depression accompanied by psychotic features, especially those who are unresponsive to other standard antidepressants.
*   **Attention deficit-hyperactivity disorder (ADHD)**: Along with [[Imipramine]] and Nortriptyline, it is considered among the first-line agents for children with [[Attention Deficit Hyperactivity Disorder|ADHD]]. It is preferred in this context because it possesses fewer depressant properties compared to other drugs in the tricyclic/tetracyclic class.

#### Adverse Effects and Toxicity
The blockade of dopamine D2 receptors introduces a side effect profile that is more characteristic of antipsychotic agents rather than standard antidepressants:
*   **Extrapyramidal side effects**: Patients taking Amoxapine are at a significant risk of developing movement disorders such as drug-induced parkinsonism, [[dystonia]], or akathisia due to the dopamine blockade in the [[nigrostriatal pathway]].
*   **Overdose Toxicity**: The drug is highly epileptogenic in toxic doses. An overdose of Amoxapine classically precipitates severe **[[seizures]]** and can lead to life-threatening **[[Treatment of Epilepsies#Status Epilepticus|status epilepticus]]**. 

| Feature | Amoxapine Profile |
| :--- | :--- |
| **Class** | Tetracyclic antidepressant |
| **Receptor Targets** | Noradrenaline transporter, Dopamine D2 receptors |
| **Major Indications** | Psychotic depression, Attention deficit-hyperactivity disorder |
| **Notable Side Effects** | Extrapyramidal side effects |
| **Overdose Risk** | Seizures, Status epilepticus |

#### Mnemonic
To easily remember the unique features of Amoxapine, remember: **AMOXapine is a MOCK-antipsychotic**
*   **A** - **A**DHD use (in children)
*   **M** - **M**etabolite of Loxapine
*   **O** - **O**verdose causes severe seizures
*   **X** - e**X**trapyramidal side effects (due to D2 blockade)
*   **P** - **P**sychotic depression treatment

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
