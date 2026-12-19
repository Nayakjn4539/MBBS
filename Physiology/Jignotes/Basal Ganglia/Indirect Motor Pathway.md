---
status: pending
tags: []
subject: Physiology
topic: Basal Ganglia
up: 1272
---

# Indirect Motor Pathway

### Indirect Motor Pathway of the Basal Ganglia

The basal ganglia utilizes two major pathways to modulate and refine voluntary movement: the direct pathway (which facilitates movement) and the indirect pathway. The **indirect motor pathway** serves as the "brakes" of the motor system. Its primary physiological function is to suppress competing, unwanted, or inappropriate motor programs, ensuring that only the desired movements are executed.

#### Core Anatomical Components
The pathway involves a specific sequence of neural structures:
*   **Cerebral cortex**: Initiates the motor command.
*   **Striatum**: Composed of the [[caudate nucleus]] and [[putamen]]. Serves as the primary input station.
*   **Globus pallidus externus (GPe)**: An intermediate relay station unique to the indirect pathway.
*   **[[Subthalamic nucleus]] (STN)**: The only intrinsic excitatory nucleus in the basal ganglia circuit.
*   **Globus pallidus internus (GPi)** & **Substantia nigra pars reticulata (SNpr)**: The major output nuclei.
*   **[[Thalamus]]**: Specifically the ventral anterior nucleus (VA) and ventral lateral nucleus (VL), which relay signals back to the cortex.

> [!warning] Diagram Alert
> flowchart showing the sequence of the indirect motor pathway of the basal ganglia including the specific neurotransmitters released at each synapse

#### Step-by-Step Mechanism of Action
The indirect pathway involves a complex chain of excitation, inhibition, and disinhibition. 

1. **Cortical Excitation:** The cerebral cortex sends excitatory signals utilizing glutamate to activate the medium spiny neurons of the striatum.
2. **Striatal Inhibition:** The activated striatum releases the inhibitory neurotransmitter [[Gamma-Aminobutyric Acid|GABA]] onto the globus pallidus externus (GPe).
3. **Disinhibition of the STN:** Under resting conditions, the GPe tonically inhibits the subthalamic nucleus (STN) using GABA. Because the striatum inhibits the GPe, the STN is freed from this tonic inhibition (a process known as **disinhibition**). 
4. **STN Excitation:** The newly active STN fires excitatory glutamate signals to the globus pallidus internus (GPi).
5. **Thalamic Inhibition:** The excited GPi releases a massive amount of inhibitory GABA onto the thalamus (VA/VL nuclei).
6. **Cortical Suppression:** The inhibited thalamus is unable to send excitatory signals back to the motor cortex. 
* **Net Result:** Inhibition of thalamocortical projections, leading to the suppression of movement.

| Origin Structure | Target Structure | Neurotransmitter | Action on Target |
| :--- | :--- | :--- | :--- |
| Cerebral cortex | Striatum | Glutamate | Excitatory |
| Striatum | Globus pallidus externus | GABA | Inhibitory |
| Globus pallidus externus | Subthalamic nucleus | GABA | Inhibitory (Disinhibited in active pathway) |
| Subthalamic nucleus | Globus pallidus internus | Glutamate | Excitatory |
| Globus pallidus internus| Thalamus (VA/VL) | GABA | Inhibitory |
| Thalamus (VA/VL) | Motor cortex | Glutamate | Excitatory (Suppressed in active pathway) |

#### Modulation by Dopamine
The substantia nigra pars compacta (SNpc) provides crucial dopaminergic modulation to the striatum. 
* [[Dopamine Precursor - Levodopa|Dopamine]] released from the SNpc binds to **D2 receptors** located on the striatal neurons of the indirect pathway.
* Unlike D1 receptors (which are excitatory), D2 receptors are coupled to inhibitory G-proteins (Gi). 
* **Effect:** Dopamine binding to D2 receptors *inhibits* the indirect pathway. By inhibiting the pathway that normally suppresses movement, dopamine effectively promotes or facilitates movement.

#### Clinical Pathophysiology
Dysfunction in the indirect pathway throws off the delicate balance of motor control, leading to distinct movement disorders:

*   **[[Parkinson's disease]] (Hypokinetic Disorder):** Caused by the degeneration of dopaminergic neurons in the substantia nigra pars compacta. The loss of dopamine removes the normal D2-mediated inhibition of the indirect pathway. The indirect pathway becomes overactive, leading to excessive inhibition of the thalamus and resulting in bradykinesia, akinesia, and rigidity.
*   **[[Huntington's disease]] (Hyperkinetic Disorder):** The earliest detectable damage is the loss of GABAergic medium spiny neurons in the striatum that project to the GPe. This releases the GPe from inhibition, causing it to over-inhibit the STN. The STN can no longer excite the GPi, leading to reduced thalamic inhibition and excessive, uncontrolled movements known as [[chorea]].
*   **[[Hemiballismus]]:** A localized lesion (such as a lacunar stroke) specifically destroying the subthalamic nucleus eliminates the excitatory drive to the GPi. This severely drops the inhibitory output to the thalamus, resulting in violent, flinging movements of the contralateral limbs.

#### Mnemonic for the Indirect Pathway
To remember that the Indirect pathway inhibits movement, while the Direct pathway facilitates it:
*   **I**ndirect = **I**nhibits
*   **D**irect = **D**oes movement

To remember the role of Dopamine receptors:
*   **D1** = **D**irect pathway (**1**st place = Excitatory)
*   **D2** = In**D**irect pathway (**2**nd place = Inhibitory)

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
