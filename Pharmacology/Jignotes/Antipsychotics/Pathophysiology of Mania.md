---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 474
---
# Pathophysiology of Mania

Mania is a severe psychiatric condition and the defining clinical manifestation of [[Bipolar disorder]] (specifically Type I). It is characterized by profound alterations in mood, energy, and cognition. 

#### 1. Neurotransmitter Dysregulation (The Monoamine Hypothesis)
The primary driver of manic episodes is believed to be the functional hyperactivity of specific Monoamine neurotransmitters within the [[Central nervous system]], particularly in the [[Limbic system]] and [[Basal ganglia]]. 

*   **[[Dopamine Precursor - Levodopa|Dopamine]] (DA) Overactivity:** Hyperactivity of Dopaminergic neurons is central to the pathogenesis of Mania. Excessive exocytotic release of Dopamine leads to overstimulation of postsynaptic receptors.
    *   **D1 receptors:** Coupled to Gs proteins, their overstimulation excessively activates the Adenylyl cyclase-cAMP pathway.
    *   **D2 receptors:** Coupled through Gq to activate the Phospholipase C (PLC) pathway, leading to increased downstream signaling. 
*   **[[Norepinephrine]] (NE) Overactivity:** An excess of Norepinephrine transmission is also heavily implicated in the hyperarousal and elevated energy levels seen in manic patients.
*   *Note on Autoreceptors:* Presynaptic D2 and D3 Autoreceptors normally suppress Dopamine synthesis by inhibiting Tyrosine hydroxylase. In mania, a failure or desensitization of these negative feedback loops may contribute to unchecked catecholamine release.

#### 2. Intracellular Second Messenger Hyperactivity
Beyond surface receptors, the core pathophysiology of Mania heavily involves aberrant intracellular signal transduction cascades. This is evidenced by the mechanism of action of [[Lithium]], the classic antimanic agent.

*   **Overactive Phosphatidylinositol pathway (PI Pathway):** 
    *   Hyperactive Gq-coupled receptors activate Phospholipase C (PLC), which cleaves Phosphatidylinositol 4,5-bisphosphate (PIP2) into Inositol 1,4,5-trisphosphate (IP3) and Diacylglycerol (DAG).
    *   Elevated IP3 causes massive Calcium mobilization from the [[Endoplasmic reticulum]], while DAG activates Protein Kinase C (PKC). 
    *   Over-activation of Protein Kinase C isoforms is directly associated with manic-like behaviors and oxidative stress.
*   **The Inositol Depletion Theory:** In a manic state, the recycling of Inositol phosphates is overly active. Lithium exerts its therapeutic effect by blocking the breakdown of Inositol phosphates (IP), leading to a strategic depletion of Cellular inositol and dampening this hyperactive signaling cascade.
*   **Glycogen synthase kinase-3 (GSK-3β) Dysregulation:** GSK-3β is an intracellular enzyme critical for neuroplasticity, cellular metabolism, and circadian rhythms. Pathological overactivity of GSK-3β is implicated in mania, and successful antimanic treatments directly inhibit this enzyme to stabilize mood.

> [!warning] Diagram Alert
> Flowchart showing the hyperactive dopaminergic synapse, focusing on D1/D2 receptor activation, PLC-IP3-DAG cascade, PKC activation, and the specific inhibitory sites of Lithium on inositol breakdown and GSK-3β

#### 3. Cellular and Systemic Consequences
*   **[[Oxidative Stress]]:** Persistent dopaminergic hyperactivity and PKC overactivation generate significant [[Reactive oxygen species]] (ROS), leading to Oxidative stress and potential neuronal damage.
*   **Sensitization and Kindling:** Repeated episodes of mania may lead to a phenomenon akin to electrophysiological kindling, wherein neural circuits become progressively facilitated and recruited, lowering the threshold for future manic or depressive episodes.

#### Clinical Manifestations of Mania
The pathophysiological hyperactivity of these neurochemical systems directly translates to the classic signs of a manic episode:
*   Elation or irritable mood
*   Significantly reduced need for Sleep
*   Severe hyperactivity and psychomotor agitation
*   Uncontrollable thought processes (flight of ideas) and rapid, pressured speech
*   Reckless, impulsive, or violent behavior 

| Pathophysiological Target | Alteration in Mania | Pharmacological Countermeasure |
| :--- | :--- | :--- |
| **Dopamine receptors (D2)** | Overstimulated | Blocked by Antipsychotic agents (e.g., Haloperidol, [[Olanzapine]]) |
| **Phosphatidylinositol pathway** | Excess IP3 and DAG production | Lithium inhibits IP breakdown, depleting cellular inositol |
| **Protein Kinase C (PKC)** | Overactive | Indirectly dampened by mood stabilizers |
| **Glycogen synthase kinase-3 (GSK-3β)** | Dysregulated / Overactive | Directly inhibited by high intracellular Lithium concentrations |
| **Voltage-gated sodium channels** | Repetitive high-frequency neuronal firing | Blocked by anticonvulsant mood stabilizers (e.g., Valproate, [[Carbamazepine]]) |

> **💡 Mnemonic for Pathophysiology of Mania:**
> **MAD** Brain:
> **M** - **M**onoamines are excessive (Dopamine, Norepinephrine).
> **A** - **A**denylyl cyclase / cAMP pathway is overstimulated.
> **D** - **D**iacylglycerol (DAG) and IP3 pathways are hyperactive (causing PKC activation).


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
