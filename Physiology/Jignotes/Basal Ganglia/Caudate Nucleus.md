---
status: pending
tags: []
subject: Physiology
topic: Basal Ganglia
up: 1266
---

# Caudate Nucleus

#### Anatomical Overview
The caudate nucleus is one of the five major interactive structures of the basal ganglia located deep within the cerebral hemispheres. 
*   **Gross Structure:** It is a large, C-shaped mass of gray matter that closely surrounds the [[thalamus]]. It consists of a prominent head, a body, and a tapering tail.
*   **The Striatum:** Together with the [[putamen]], the caudate nucleus forms the striatum (or neostriatum), which serves as the primary receiving and input zone for the basal ganglia.
*   **Relation to Internal Capsule:** Almost all motor and sensory nerve fibers connecting the cerebral cortex and spinal cord pass through the internal capsule. This V-shaped band of white matter anatomically separates the caudate nucleus from the putamen and the [[globus pallidus]].

> [!warning] Diagram Alert
> anatomical relations of the basal ganglia showing the C-shaped caudate nucleus, putamen, thalamus, and internal capsule

#### Circuitry and Connections: The Caudate Circuit
While the putamen circuit is primarily concerned with executing subconscious learned patterns of movement, the **caudate circuit** plays a massive role in the *cognitive control of motor activity*. The neural pathways of this circuit process sensory input and memory to consciously plan sequential motor patterns.
1.  **Input:** The caudate nucleus receives massive excitatory projections from the association areas of the cerebral cortex, including the [[prefrontal cortex]], premotor cortex, [[supplementary motor area]], and somatosensory cortex.
2.  **Processing within Basal Ganglia:** 
    *   Signals pass from the caudate nucleus into the internal segment of the globus pallidus (GPi).
3.  **Relay to Thalamus:** 
    *   The pathway projects from the GPi to the ventroanterior nuclei of the thalamus and the ventrolateral nuclei of the thalamus.
4.  **Output:** 
    *   From the thalamus, signals are relayed back primarily to the prefrontal cortex, premotor cortex, and supplementary motor area to coordinate the planned action.

#### Cellular Makeup and Neurotransmitters
*   **Medium Spiny Neurons:** Approximately 95% of the neurons in the striatum are medium spiny neurons. These are projection neurons that utilize the inhibitory neurotransmitter [[gamma-aminobutyric acid]] (GABA).
*   **Interneurons:** The remaining 5% are aspiny interneurons. A notable subset of these are large interneurons that secrete [[acetylcholine]].
*   **Nigrostriatal Pathway:** The caudate nucleus receives a vital, dense dopaminergic projection from the substantia nigra pars compacta. [[Dopamine Precursor - Levodopa|Dopamine]] modulates the activity of the striatal neurons, playing a critical role in movement facilitation and reward.

| Cell Type / Pathway | Origin | Primary Neurotransmitter | Action in Basal Ganglia |
| :--- | :--- | :--- | :--- |
| **Medium Spiny Neurons** | Striatum | Gamma-aminobutyric acid | Inhibitory |
| **Aspiny Interneurons** | Striatum | Acetylcholine | Excitatory / Modulatory |
| **Nigrostriatal Pathway** | Substantia nigra pars compacta | Dopamine | Modulatory (Excitatory via D1 receptors, Inhibitory via D2 receptors) |

#### Physiological Functions
*   **Cognitive Control of Motor Activity:** Most motor actions occur as a consequence of thoughts generated in the mind. The caudate nucleus integrates sensory input with stored memory to consciously plan parallel and sequential motor patterns to achieve specific goals.
*   **Planning and Programming of Movement:** It acts as the interface that converts abstract thought or motivation into voluntary motor action.
*   **Cognitive and Behavioral Processes:** Because the caudate nucleus is highly interconnected with the frontal portions of the neocortex, it is essential for performance on complex cognitive tasks.
*   **Speech and Language Integration:** The head of the left caudate nucleus is heavily involved in the proper articulation and processing of speech.

#### Clinical Significance and Pathophysiology

*   **[[Huntington's Disease]]:**
    *   The initial detectable damage in Huntington's disease is the progressive, genetic-linked degeneration of the GABAergic medium spiny neurons in the striatum (specifically the caudate nucleus and putamen).
    *   *Pathophysiology:* Loss of this inhibitory pathway to the external segment of the globus pallidus (GPe) releases baseline inhibition, permitting hyperkinetic features to dominate.
    *   *Clinical Features:* Patients develop [[chorea]] (jerky, flicking, hyperkinetic movements), slurred speech, and a progressive, debilitating [[Vascular Dementia|dementia]].
*   **Language Deficits:** Lesions specifically targeting the head of the left caudate nucleus and its nearby white matter tracks are associated with a dysarthric form of [[aphasia]] that clinically resembles Wernicke aphasia.
*   **Cognitive Deficits:** Damage to the caudate nucleus severely disrupts the ability to perform cognitive tests requiring memory integration, such as *object reversal* and *delayed alternation* tasks.

*Mnemonic to remember the key features of the Caudate Nucleus:*
**C-A-U-D-A-T-E**
**C** - **C**-shaped structure
**A** - **A**cetylcholine interneurons present
**U** - **U**pper motor planning (**Cognitive control of motor activity**)
**D** - **D**opamine input via the nigrostriatal pathway
**A** - **A**phasia (dysarthric type if the left head is lesioned)
**T** - **T**halamus (surrounds it, projects to it via the GPi)
**E** - **E**xecutive functions (object reversal, delayed alternation)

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
