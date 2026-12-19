---
status: pending
tags: []
subject: Physiology
topic: Basal Ganglia
up: 1270
---

# Subthalamic Nucleus

### Subthalamic Nucleus (STN)

The subthalamic nucleus is a small, lens-shaped, biconvex neural structure located in the diencephalon, lying ventral to the [[thalamus]] and dorsal to the [[substantia nigra]]. It is a critical component of the basal ganglia network, primarily functioning to plan, program, and regulate voluntary motor movements by suppressing unwanted motor actions. 

#### Functional Anatomy and Connectivity
Unlike most nuclei within the basal ganglia which are inhibitory, the subthalamic nucleus is the primary source of excitatory output within the intrinsic basal ganglia circuitry.

*   **Afferent Connections (Inputs):** 
    *   Receives major inhibitory projections from the globus pallidus externus (GPe). This projection uses [[Gamma-Aminobutyric Acid|GABA]] as its neurotransmitter.
    *   Receives direct excitatory inputs from the cerebral cortex (the "hyperdirect pathway"), using glutamate.
*   **Efferent Connections (Outputs):**
    *   Sends strong excitatory projections to the globus pallidus internus (GPi) and the substantia nigra pars reticulata (SNpr).
    *   These efferent fibers utilize glutamate as their neurotransmitter.

> [!warning] Diagram Alert
> Flowchart of the Basal Ganglia Indirect Pathway highlighting the Subthalamic Nucleus connecting GPe to GPi

#### Role in the Indirect Pathway of Motor Control
The subthalamic nucleus is the central relay node of the **indirect pathway** of the basal ganglia, which serves to inhibit or halt competing motor programs. 

1.  **Cortical Activation:** The cerebral cortex sends excitatory signals to the striatum (specifically the [[putamen]] and [[caudate nucleus]]).
2.  **Striatal Inhibition:** The striatum sends inhibitory (GABAergic) signals to the globus pallidus externus (GPe).
3.  **Disinhibition of STN:** The inhibited GPe reduces its normal, tonic inhibitory output to the subthalamic nucleus.
4.  **STN Excitation:** Released from inhibition, the subthalamic nucleus fires vigorously, sending excitatory (glutamatergic) signals to the globus pallidus internus (GPi) and substantia nigra pars reticulata (SNpr).
5.  **Thalamic Inhibition:** The stimulated GPi and SNpr increase their inhibitory (GABAergic) outflow to the ventral anterior nucleus (VA) and ventral lateral nucleus (VL) of the thalamus.
6.  **Motor Suppression:** Decreased thalamic firing leads to reduced excitation of the motor cortex, effectively suppressing unwanted or competing movements.

#### Summary of Neurotransmitters in STN Pathways
| Pathway Origin | Target | Neurotransmitter | Action |
| :--- | :--- | :--- | :--- |
| Globus Pallidus Externus (GPe) | Subthalamic Nucleus (STN) | GABA | Inhibitory |
| Subthalamic Nucleus (STN) | Globus Pallidus Internus (GPi) | Glutamate | Excitatory |
| Subthalamic Nucleus (STN) | Substantia Nigra pars reticulata | Glutamate | Excitatory |

#### Applied Physiology & Clinical Significance

**1. [[Hemiballismus]] (Ballism)**
*   **Pathophysiology:** Caused by a localized lesion (most commonly a lacunar stroke or hemorrhage) directly damaging the subthalamic nucleus. 
*   **Mechanism:** Destruction of the STN eliminates its excitatory drive to the GPi. The GPi becomes underactive and fails to adequately inhibit the thalamus. The resulting uninhibited thalamocortical drive leads to severe motor overactivity.
*   **Clinical Features:** Characterized by sudden, violent, flailing, and involuntary movements of the proximal limbs on the side *contralateral* to the STN lesion. 

**2. [[Parkinson's Disease]]**
*   **Pathophysiology:** Progressive degeneration of dopaminergic neurons in the substantia nigra pars compacta (SNpc) reduces [[Dopamine Precursor - Levodopa|dopamine]] levels in the striatum. 
*   **Mechanism:** Loss of dopamine (which normally suppresses the indirect pathway via D2 receptors) leads to an overactive indirect pathway. This causes the GPe to be overly inhibited, leaving the subthalamic nucleus pathologically overactive. The hyperactive STN excessively drives the GPi, profoundly inhibiting the thalamus and resulting in the characteristic bradykinesia and rigidity of Parkinsonism.
*   **Treatment Application:** Because the STN is pathologically hyperactive in Parkinson's disease, it is a primary surgical target for Deep Brain Stimulation (DBS). High-frequency electrical stimulation of the STN overrides or jams its abnormal firing patterns, relieving rigidity and restoring smoother motor function.

> **Mnemonic for STN Function:**
> **S**tops **T**hose **N**aughty movements!
> *(The STN excites the GPi, which puts the "brakes" on the thalamus, thereby stopping unwanted/unplanned movements.)*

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
