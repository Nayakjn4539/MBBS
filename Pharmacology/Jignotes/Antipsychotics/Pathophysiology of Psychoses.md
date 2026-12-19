---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 448
---
# Pathophysiology of Psychoses

The exact pathophysiology of psychosis and mental illness remains incompletely understood, but it is fundamentally linked to neurotransmitter dysregulation within specific pathways of the [[central nervous system]]. [[schizophrenia]] is the most common and debilitating form of psychosis, characterized by a profound defect in selective attention and a separation from reality. 

The pathophysiological basis of psychosis is traditionally explained through three major neurotransmitter hypotheses, along with structural and environmental factors.

#### 1. The Dopamine Hypothesis
The most well-established mechanism underlying psychosis is the dopamine hypothesis. It posits that psychotic symptoms arise from an imbalance of [[Dopamine Precursor - Levodopa|dopamine]] in the brain.
*   **Overactivity in the Limbic System:** Hyperactivity of dopamine transmission in the mesolimbic pathway is directly linked to the development of positive symptoms (e.g., hallucinations, delusions, agitation).
*   **Role of Receptors:** The primary receptors involved are dopamine D2 receptors. Increased stimulation of these post-synaptic receptors leads to psychotic manifestations. 
*   **Pharmacological Evidence:** This hypothesis is strongly supported by the fact that typical antipsychotics (such as haloperidol and [[chlorpromazine]]) exert their clinical efficacy primarily by blocking dopamine D2 receptors. Furthermore, psychomotor stimulants that increase synaptic dopamine (like amphetamines and [[cocaine]]) can induce states indistinguishable from acute schizophrenia.

#### 2. The Serotonin (5-HT) Hypothesis
Abnormalities in [[serotonin]] (5-hydroxytryptamine or 5-HT) transmission also contribute significantly to the pathophysiology of psychosis.
*   **Receptor Involvement:** The 5-HT2A receptors are the primary focus of this hypothesis. Overstimulation of these receptors is thought to modulate and worsen dopaminergic dysfunction.
*   **Pharmacological Evidence:** The introduction of [[atypical antipsychotics]] (such as [[clozapine]], [[olanzapine]], and [[risperidone]]) revolutionized the understanding of psychosis. These agents act as potent antagonists at both 5-HT2A receptors and dopamine D2 receptors. This dual blockade provides therapeutic efficacy with a lower propensity for extrapyramidal symptoms and offers some improvement in the negative symptoms of schizophrenia.

#### 3. The Glutamate Hypothesis (NMDA Receptor Hypofunction)
A newer but highly significant framework is the glutamate hypothesis, which focuses on the excitatory neurotransmitter glutamate.
*   **NMDA Receptor Hypofunction:** A deficit in the function of NMDA receptors (a subtype of glutamate receptors) leads to downstream dysregulation of both dopamine and [[Gamma-Aminobutyric Acid|GABA]] pathways, resulting in psychotic symptoms.
*   **Pharmacological Evidence:** The administration of dissociative drugs like phencyclidine (PCP) or ketamine, which act as antagonists at NMDA receptors, induces severe schizophrenia-like symptoms in healthy individuals. These symptoms include emotional withdrawal, concrete thinking, bizarre responses, and catatonic posturing that strongly resembles schizophrenia.

> [!warning] Diagram Alert
> neural pathways of the brain detailing the mesolimbic tract mesocortical tract and nigrostriatal pathway to illustrate sites of neurotransmitter dysfunction in schizophrenia

#### Summary of Neurotransmitter Hypotheses

| Hypothesis | Key Neurotransmitter | Primary Receptor | Clinical Evidence / Drug Interaction |
| :--- | :--- | :--- | :--- |
| **Dopamine Hypothesis** | dopamine | dopamine D2 receptors | Overactivity causes positive symptoms; blocked by typical antipsychotics. |
| **Serotonin Hypothesis** | serotonin | 5-HT2A receptors | Modulates dopamine; blocked by atypical antipsychotics to relieve positive and negative symptoms. |
| **Glutamate Hypothesis** | glutamate | NMDA receptors | Hypofunction leads to psychosis; mimicked by phencyclidine (PCP). |

#### Exogenous Triggers and Drug-Induced Psychosis
In addition to primary psychiatric disorders, psychosis can be precipitated or exacerbated by various exogenous substances.
*   **Cannabinoids:** Intoxication with marijuana (specifically tetrahydrocannabinol or THC) can produce acute psychosis, panic, and hallucinations. The use of cannabinoids has a high conversion rate (34%) from drug-induced psychosis to a formal diagnosis of schizophrenia.
*   **Stimulants:** High doses of amphetamines or cocaine promote massive release or reuptake inhibition of biogenic amines (especially dopamine), leading to severe psychotic reactions.
*   **Medical Treatments:** Psychotic episodes can also occur as an adverse effect of certain medications, such as steroid-induced psychoses resulting from [[glucocorticoids]] therapy.

***

**Mnemonic to remember the core neurotransmitters involved in the pathophysiology of psychosis:**
**D**ogs **S**eek **G**reatness
*   **D**opamine (Hyperactivity in mesolimbic pathway)
*   **S**erotonin (Modulatory dysfunction at 5-HT2A)
*   **G**lutamate (Hypofunction of NMDA receptors)

***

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
