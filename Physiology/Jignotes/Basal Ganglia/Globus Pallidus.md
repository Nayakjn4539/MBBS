---
status: pending
tags: []
subject: Physiology
topic: Basal Ganglia
up: 1268
---
# Globus Pallidus

### Functional Anatomy and Subdivisions
The Globus Pallidus (GP) is a major nuclear mass of the Basal Ganglia located deep within the cerebral hemisphere, lateral to the [[Thalamus]] and medial to the [[Putamen]]. 

*   **Lenticular Nucleus:** Together, the Putamen and the Globus Pallidus form a wedge-shaped structure known as the Lenticular Nucleus.
*   **Segments:** The Globus Pallidus is anatomically and functionally divided into two distinct segments:
    1.  Globus Pallidus external segment (GPe)
    2.  Globus Pallidus internal segment (GPi)

> [!warning] Diagram Alert
> Coronal section of the brain highlighting the Basal Ganglia structures, specifically showing the internal and external segments of the Globus Pallidus relative to the Putamen and Thalamus

### Neurochemistry and Cytology
Both the GPe and GPi consist primarily of inhibitory GABAergic neurons. Consequently, the major neurotransmitter secreted by the efferent projections of the Globus Pallidus is [[gamma-aminobutyric acid]] (GABA), which strictly exerts inhibitory effects on downstream target structures.

### Role in Basal Ganglia Motor Circuits
The Globus Pallidus acts as a critical relay and major output center for the Basal Ganglia in the planning and programming of voluntary movements. It regulates motor control by modulating the inhibitory tone sent to the Thalamus. 

#### 1. The Direct Pathway (Facilitates Movement)
*   **Mechanism:** The Striatum (caudate and putamen) receives excitatory input from the Cerebral Cortex and sends inhibitory GABAergic projections directly to the GPi. 
*   **Result:** The GPi normally exerts a chronic, tonic inhibition on the Ventral Anterior nucleus (VA) and Ventral Lateral nucleus (VL) of the Thalamus. When the Striatum inhibits the GPi, this tonic inhibition is temporarily removed (*disinhibition*). The Thalamus is freed to excite the [[Primary Motor Cortex]], thus facilitating desired motor movements.

#### 2. The Indirect Pathway (Suppresses Movement)
*   **Mechanism:** The Striatum sends inhibitory GABAergic projections to the GPe. 
*   **Result:** Normally, the GPe sends inhibitory signals to the [[Subthalamic Nucleus]] (STN). Inhibition of the GPe by the striatum releases the STN from inhibition. The active STN then sends excitatory (glutamatergic neurons) projections to the GPi. 
*   **Final Output:** The heavily excited GPi sends massive inhibitory signals to the Thalamus, effectively decreasing cortical excitation and suppressing unwanted or competing movements.

#### 3. The Putamen Circuit
*   **Function:** Specifically dedicated to the subconscious execution of learned patterns of movement (e.g., cutting paper, throwing a baseball).
*   **Pathway:** Premotor cortex / Somatosensory cortex → Putamen → **Globus Pallidus internal segment** → Ventroanterior relay nuclei and Ventrolateral relay nuclei of the Thalamus → Primary Motor Cortex. This circuit characteristically bypasses the [[Caudate Nucleus]].

> [!warning] Diagram Alert
> Flowchart of the Direct and Indirect Basal Ganglia pathways showing the central role of the GPe and GPi, including neurotransmitters (GABA, Glutamate, Dopamine)

> **Mnemonic for Basal Ganglia Pathways:**
> *   **D**irect pathway = **D**oing movements (Promotes motion by inhibiting GPi).
> *   **I**ndirect pathway = **I**nhibiting movements (Suppresses motion by exciting GPi via the STN).

### Applied Physiology and Pathophysiology

Lesions or neurotransmitter imbalances affecting the Globus Pallidus result in profound movement disorders, classified mainly as hypo- or hyperkinetic diseases.

*   **Parkinson Disease:** 
    *   **Pathology:** Degeneration of the dopaminergic neurons in the Substantia Nigra pars compacta (SNpc) results in a loss of [[Dopamine Precursor - Levodopa|Dopamine]] to the Striatum.
    *   **Effect on GP:** This dopamine depletion causes underactivity of the Direct Pathway and severe overactivity of the Indirect Pathway. The net result is a pathological overactivation of the GPi, which chronically over-inhibits the Thalamus. 
    *   **Clinical Features:** Leads to hypokinesia, bradykinesia, muscle rigidity, and resting tremor. 
    *   *Therapeutic Note:* Modulating GPi activity via surgical lesions (pallidotomy) or Deep Brain Stimulation (DBS) can alleviate Parkinsonian symptoms by lifting the excessive inhibition off the thalamus.
*   **Huntington Disease:**
    *   **Pathology:** The initial, primary defect is the loss of the GABAergic medium spiny neurons in the Striatum that project specifically to the GPe (the indirect pathway).
    *   **Effect on GP:** Loss of this inhibitory pathway leads to an overactive GPe. The GPe excessively inhibits the Subthalamic Nucleus, ultimately resulting in an underactive GPi. 
    *   **Clinical Features:** Because the Thalamus is not receiving adequate inhibition from the GPi, it continuously fires, generating hyperkinetic, jerky, uncoordinated movements known as [[chorea]].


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
