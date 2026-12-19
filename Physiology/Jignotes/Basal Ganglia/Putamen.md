---
status: pending
tags: []
subject: Physiology
topic: Basal Ganglia
up: 1267
---

# Putamen

### Functional Anatomy and Organization of the Putamen

The putamen is a large, subcortical nuclear mass that forms a major component of the basal ganglia. It plays a critical role in the planning, programming, and execution of complex, learned motor activities.

*   **Structural Relationships:** 
    *   **With the Caudate Nucleus:** The putamen and the [[caudate nucleus]] collectively form the striatum (the major input station of the basal ganglia).
    *   **With the Globus Pallidus:** The putamen and the [[globus pallidus]] collectively form the lenticular nucleus.
*   **Histology:** Approximately 95% of the neurons in the striatum (including the putamen) are medium spiny neurons. These are inhibitory neurons that utilize [[Gamma-Aminobutyric Acid|GABA]] (gamma-aminobutyric acid) as their primary neurotransmitter. 

> [!warning] Diagram Alert
> Anatomical relations of the basal ganglia showing the putamen, caudate nucleus, globus pallidus, and thalamus in a three-dimensional view

---

### The Putamen Circuit (Motor Execution Pathway)

The putamen circuit functions in close association with the corticospinal system to control and execute complex, learned patterns of motor activity (e.g., writing letters of the alphabet, hammering nails, cutting paper with scissors, throwing a baseball). These are skilled movements largely performed subconsciously.

#### Pathway of the Putamen Circuit
1.  **Input:** Fibers originate mainly from the premotor and supplementary areas of the motor cortex, as well as the somatosensory areas of the [[sensory cortex]].
2.  **Processing:** Signals pass to the putamen (largely bypassing the caudate nucleus).
3.  **Relay:** From the putamen, inhibitory GABAergic signals travel to the internal segment of the globus pallidus (GPi).
4.  **Thalamic Integration:** Signals then project to the ventroanterior (VA) and ventrolateral (VL) relay nuclei of the [[thalamus]].
5.  **Output:** Finally, the pathway returns excitatory signals to the primary motor cortex and associated premotor/supplementary areas, completing the loop.

| Structure | Role in Putamen Circuit | Primary Neurotransmitter |
| :--- | :--- | :--- |
| **Cerebral Cortex** | Initiates motor plan | [[Glutamic acid\|Glutamate]] (Excitatory) |
| **Putamen** | Receives and processes cortical input | GABA (Inhibitory) |
| **Globus Pallidus (Internal)** | Relays processed signal to thalamus | GABA (Inhibitory) |
| **Thalamus (VA/VL nuclei)** | Final relay station back to cortex | Glutamate (Excitatory) |

> [!warning] Diagram Alert
> Flowchart of the Putamen Circuit showing excitatory and inhibitory connections from the cortex, through the basal ganglia, to the thalamus, and back to the cortex

---

### Neurochemistry and Receptors in the Putamen

The putamen receives dense modulatory input that dictates the balance between the direct and indirect motor pathways:
*   **[[Nigrostriatal Pathway]]:** The putamen receives essential dopaminergic inputs from the substantia nigra pars compacta (SNc).
*   **Dopamine Receptors:** 
    *   **D1 dopamine receptors:** Activation by [[Dopamine Precursor - Levodopa|dopamine]] excites the *direct pathway* (facilitating movement).
    *   **D2 dopamine receptors:** Activation by dopamine inhibits the *indirect pathway* (also facilitating movement).

---

### Applied Physiology and Clinical Significance

Disruption of the neural pathways involving the putamen results in severe movement disorders, generally manifesting as hyperkinetic or hypokinetic states depending on the specific lesion.

*   **[[Chorea]]:** Multiple small lesions directly within the putamen lead to spontaneous, uncontrolled, flicking movements in the hands, face, and other parts of the body. This is the hallmark of choreiform movement disorders.
*   **[[Parkinson's Disease]]:** Degeneration of the dopaminergic neurons in the [[substantia nigra]] that project to the putamen (the nigrostriatal pathway) results in Parkinson's disease. This leads to a hypokinetic state characterized by akinesia (difficulty initiating movement), rigidity, resting tremors, and postural instability.
*   **Loss of Motor Skills:** Severe damage to the putamen circuit strips the cortical motor system of its ability to execute learned patterns. A patient's ability to perform skilled tasks (like writing) becomes crude, as if they were learning the task for the very first time.

> **Mnemonic:** 
> **L**enticular Nucleus = **P**utamen + **G**lobus Pallidus. *(Think: **L**et **P**igs **G**o)*
> **S**triatum = **P**utamen + **C**audate. *(Think: **S**uper **PC**)*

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
