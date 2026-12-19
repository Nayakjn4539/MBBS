---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Parkinsonism
up: 439
---


# Glutamate Antagonists in Parkinsonism: [[Amantadine]]

Amantadine was originally discovered and utilized as an antiviral drug (specifically against Influenza A), but was serendipitously found to possess significant antiparkinsonian action. It is currently the primary glutamate antagonist used in the pharmacological management of [[Parkinson's disease]].

### Mechanism of Action
Amantadine has a pleiotropic mechanism of action that alters the neurochemical imbalance seen in Parkinson's disease through several distinct pathways:
*   **Glutamate Antagonism:** It acts as an antagonist at the N-methyl-d-aspartate (NMDA) receptors, thereby inhibiting the excitotoxic actions of glutamate within the [[basal ganglia]]. 
*   **Dopaminergic Action:** It promotes the presynaptic synthesis and increases the release of [[Dopamine Precursor - Levodopa|dopamine]] into the [[synaptic cleft]].
*   **Anticholinergic Action:** It mildly blocks cholinergic receptors, helping to restore the balance between dopamine and [[acetylcholine]].

> [!warning] Diagram Alert
> Illustration of a dopaminergic synapse in the striatum showing Amantadine blocking the postsynaptic NMDA receptor, promoting dopamine release from the presynaptic vesicle, and blocking adjacent cholinergic receptors

### Clinical Indications
While Amantadine is generally less efficacious than levodopa, it has a more favorable side-effect profile for specific clinical scenarios:
*   **Early, Mild Parkinson's disease:** Used as a monotherapy for symptomatic relief in the early stages of the disease.
*   **Levodopa-induced dyskinesias:** It is considered the drug of choice for treating the abnormal, involuntary movements (dyskinesias) that develop after prolonged levodopa therapy. 
*   **Motor Fluctuations:** Used in short courses as an adjunct to levodopa to suppress rapid motor fluctuations (such as the "on-off" phenomenon) in advanced disease.

### Pharmacokinetics & Dosing
*   **Dosage:** It is generally administered as a fixed dose of 100 mg twice daily (BD) rather than being titrated to effect.
*   **Duration:** The clinical effect of a single oral dose lasts for approximately 8 to 12 hours.
*   **Tolerance:** A major clinical limitation is that tolerance to its therapeutic effects develops readily, often within weeks to months, leading to a gradual loss of efficacy.

### Adverse Effects
Amantadine produces several distinct side effects, particularly affecting the central nervous system, autonomic nervous system, and peripheral vasculature. 

| Organ System | Adverse Effects | Clinical Notes |
| :--- | :--- | :--- |
| **Central Nervous System** | Insomnia, restlessness, agitation, confusion, nightmares, hallucinations. | At high doses, it can induce acute toxic psychosis. |
| **Cardiovascular & Skin** | [[Livedo reticularis]], peripheral edema (especially ankle edema), orthostatic hypotension. | **Livedo reticularis** presents as a purplish, mottled discoloration of the skin. It occurs due to the local release of [[catecholamines]], resulting in postcapillary vasoconstriction. |
| **Autonomic Nervous System** | Dry mouth, [[urinary retention]]. | Driven by its mild anticholinergic effects. Toxicity is accentuated if combined with other anticholinergic drugs. |

### Mnemonic
To easily remember the pharmacological profile and adverse effects of **Amantadine**, use the mnemonic **A-M-A-N-T-A-D-I-N-E**:

*   **A** - Ankle edema
*   **M** - Muscarinic receptor block (dry mouth, urinary retention)
*   **A** - Agitation & acute psychosis
*   **N** - NMDA receptor antagonist
*   **T** - Tolerance develops quickly
*   **A** - Antiviral drug origin
*   **D** - Dopamine release promoter
*   **I** - Induced dyskinesia treatment (DOC for Levodopa-induced dyskinesias)
*   **N** - Nightmares
*   **E** - Erythema-like skin mottling (Livedo reticularis)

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
