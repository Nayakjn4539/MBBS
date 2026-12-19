---
status: pending
tags: []
subject: Physiology
topic: Basal Ganglia
up: 1275
---

# Parkinsons Disease

### Overview and Etiology

[[Parkinson's Disease|Parkinson disease]] is a common, progressive neurodegenerative disorder resulting from the selective degeneration of dopaminergic neurons situated in the substantia nigra pars compacta. 

*   **Idiopathic:** The exact cause of the neuronal degeneration is mostly unknown.
*   **Genetic Factors:** Familial cases exist, often involving mutations in genes for proteins associated with ubiquitination, such as alpha-synuclein and parkin.
*   **Toxin-induced:** Certain neurotoxins can precipitate the disease. A well-known experimental and illicit drug contaminant, MPTP, is converted into the highly toxic MPP+ by the enzyme monoamine oxidase B (MAO-B). This toxic metabolite rapidly accumulates in and destroys the neurons of the basal ganglia.
*   **Drug-induced:** Chronic use of specific medications, such as phenothiazines or D2 receptor blockers, can induce Parkinsonism by blocking dopamine activity.

### Pathophysiology

The basal ganglia are critical for planning and programming motor movements, converting abstract thought into voluntary action. The pathogenesis of Parkinson disease disrupts this intricate circuitry:

*   Normally, [[Dopamine Precursor - Levodopa|dopamine]] released from the substantia nigra pars compacta into the striatum (specifically the [[putamen]]) has two concurrent modulatory effects.
*   It stimulates D1 dopamine receptors (which excite the direct pathway to inhibit the globus pallidus internus (GPi)) and inhibits D2 dopamine receptors (which inhibit the indirect pathway to the globus pallidus externus (GPe)).
*   When this dopaminergic input is lost, there is a net decrease in inhibition and a resulting increase in excitatory drive from the [[subthalamic nucleus]] to the GPi. 
*   This culminates in an overwhelming increase in inhibitory output to the [[thalamus]] and brainstem, fundamentally disorganizing and slowing motor execution.
*   Histologically, the disease is characterized by the presence of Lewy bodies—intraneuronal inclusion bodies containing aggregated alpha-synuclein and parkin.

> [!warning] Diagram Alert
> schematic representation of the basal ganglia circuitry detailing the direct and indirect pathways, highlighting the loss of dopaminergic input from the substantia nigra pars compacta to the striatum

### Clinical Features

The clinical presentation of Parkinson disease features a mix of hypokinetic and hyperkinetic movement abnormalities, alongside prominent non-motor symptoms. 

**Mnemonic for cardinal motor signs:** **TRAP**
*   **T**remor: A resting tremor (often described as "pill-rolling") typically at a frequency of 3 to 8 Hz. Uniquely, it is present at rest and disappears during voluntary activity.
*   **R**igidity: Manifests as lead pipe rigidity (a plastic, dead-feeling resistance to passive limb motion) or cogwheel rigidity (a series of intermittent "catches" during passive movement). This differs from spasticity, as motor neuron discharge increases to both the agonist and antagonist muscles simultaneously.
*   **A**kinesia / Bradykinesia: Severe difficulty in initiating movement and a marked slowness of execution. Patients lose spontaneous and unconscious movements, such as the natural swinging of arms during walking or facial expressions, resulting in a mask-like face.
*   **P**ostural instability: Impaired postural reflexes lead to poor balance and frequent falls.

**Other Associated Features:**
*   **Gait Abnormalities:** Patients typically exhibit a festinant gait, characterized by bending forward and taking short, shuffling steps as if perpetually trying to catch their center of gravity.
*   **Additional Motor Symptoms:** [[Dysphagia]] (difficulty swallowing), speech disorders (stiff, staccato speech), and fatigue.
*   **Non-Motor Symptoms:** Include sleep disturbances, depression, anxiety, widespread autonomic dysfunction, and cognitive impairment or [[Vascular Dementia|dementia]] in advanced stages.

### Management 

There is currently no cure for Parkinson disease; therapeutic strategies are aimed at alleviating symptoms by restoring the neurotransmitter balance within the basal ganglia.

#### Pharmacological Therapy

| Drug Class | Examples | Mechanism of Action |
| :--- | :--- | :--- |
| **Dopamine Precursors** | L-dopa (Levodopa) + carbidopa (Sinemet) | L-dopa crosses the [[Blood-Brain Barrier\|blood-brain barrier]] to repair dopamine deficiency in the brain. Carbidopa is added to prevent premature peripheral conversion to dopamine, reducing side effects like nausea, vomiting, and cardiac arrhythmias. |
| **Dopamine Agonists** | [[bromocriptine]], apomorphine, pramipexole, ropinirole | Directly stimulate dopamine receptors within the basal ganglia. |
| **MAO-B Inhibitors** | selegiline, deprenyl | Selectively inhibit monoamine oxidase B, preventing the breakdown of endogenous dopamine and extending its action. |
| **COMT Inhibitors** | entacapone | Block the degradation of L-dopa via catechol-O-methyltransferase, allowing more to reach the brain. |
| **Anticholinergics** | *Various formulations* | Decrease [[acetylcholine]] levels in the striatum to reestablish the critical dopamine-to-acetylcholine ratio, helping to control tremor. |

*(Note: The beneficial effects of L-dopa typically wane after 5 to 7 years of use due to continued neuronal degeneration.)*

#### Surgical Interventions

Surgical options are generally reserved for patients who have exhausted or no longer respond to pharmacological therapies, or who suffer from severe drug-induced dyskinesias.
*   **Deep brain stimulation (DBS):** Electrical stimulation of target areas to reduce the required doses of L-dopa and diminish adverse side effects like dyskinesias. It is highly effective in managing tremors, slowness, and gait problems.
*   **Lesioning Procedures:** Pallidotomy (targeted destruction of the GPi) or thalamotomy (destruction of the subthalamic nucleus) can be performed to artificially restore the output balance of the basal ganglia.
*   **Tissue Transplantation:** Experimental grafting of fetal striatal tissue or adrenal medullary tissue (glomus cell implantation) aims to regenerate dopaminergic pathways, though results vary and can sometimes produce excess dopamine-related dyskinesias.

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
