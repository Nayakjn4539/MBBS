---
status: pending
tags: []
subject: Physiology
topic: Basal Ganglia
up: 1277
---

# Chorea

### Definition of Chorea
Chorea is a hyperkinetic movement disorder characterized by rapid, involuntary, irregular, unpredictable, and "flicking" or "dance-like" movements. These movements typically affect the hands, face, and other parts of the body, continuously flowing from one muscle group to another.

### Pathophysiology & Lesion Site
The manifestation of chorea is deeply rooted in dysfunction within the basal ganglia, a critical subcortical structure responsible for the cognitive control and planning of motor patterns.

*   **Primary Lesion Site:** Multiple small lesions in the [[putamen]] or marked degeneration of the medium spiny neurons in the striatum (which comprises the [[caudate nucleus]] and putamen).
*   **Neurotransmitter Deficit:** A selective loss of the inhibitory GABAergic pathway that normally projects from the striatum to the external globus pallidus (GPe).

### Mechanism of Choreiform Movements 
The abnormal movements result from a disruption in the **indirect pathway** of the basal ganglia. 

1.  **Loss of Inhibition:** Damage to the striatum decreases the release of [[gamma-aminobutyric acid]] (GABA) onto the external globus pallidus (GPe).
2.  **Disinhibition of the GPe:** With less inhibition, the GPe becomes overactive.
3.  **Over-inhibition of the STN:** The overactive GPe sends excessive inhibitory signals to the [[subthalamic nucleus]] (STN).
4.  **Under-stimulation of the GPi:** The suppressed STN fails to send adequate excitatory (glutamatergic) signals to the internal globus pallidus (GPi) and substantia nigra pars reticulata (SNpr).
5.  **Thalamic Disinhibition:** The GPi normally inhibits the [[thalamus]]. Because the GPi is under-stimulated, its inhibitory grip on the thalamus is released. 
6.  **Cortical Over-excitation:** The uninhibited thalamus sends excessive excitatory signals to the motor cortex, producing the hyperkinetic, involuntary "flicking" movements characteristic of chorea.

> [!warning] Diagram Alert
> Flowchart demonstrating the indirect pathway of the basal ganglia, specifically highlighting the loss of striatal GABAergic input to the GPe and the downstream effect resulting in thalamic overactivity

### Major Associated Disorder: Huntington Disease
The classic clinical manifestation of chorea is seen in [[Huntington's Disease|Huntington disease]], a progressive and fatal neurodegenerative disorder. 

| Feature | Description |
| :--- | :--- |
| **Genetic Basis** | Autosomal dominant disorder caused by an abnormal gene located near the end of the short arm of chromosome 4. |
| **Mutation** | Increased number of CAG repeats (42–86 or more copies), which code for the amino acid [[glutamine]]. The severity and age of onset correlate with the number of repeats. |
| **Target Protein** | The mutation codes for an abnormal form of the protein huntingtin, leading to toxic, poorly soluble protein aggregates in cell nuclei. |
| **Initial Damage** | Detectable loss of GABAergic medium spiny neurons in the striatum. |
| **Progression** | Early signs include a jerky trajectory of the hand; progresses to severe hyperkinetic choreiform movements, slurred speech, progressive [[Vascular Dementia\|dementia]], and death (usually 10–15 years after onset). |

### Clinical Features
*   **Flicking Movements:** Rapid, spontaneous, and purposeless movements of distal extremities and facial muscles.
*   **Motor Impersistence:** Inability to maintain a sustained posture or muscle contraction (e.g., "milkmaid's grip" when grasping fingers or "darting tongue").
*   **Gait Abnormalities:** Patients often develop a dancing, unstable, or prancing walk.
*   **Speech and Swallowing:** Involvement of bulbar musculature leads to slurred speech (dysarthria) and difficulty swallowing ([[dysphagia]]).

### Mnemonic for Chorea Characteristics
**C H O R E A**
**C** - **C**audate/putamen lesion
**H** - **H**untington disease is the classic cause
**O** - **O**ut of control (hyperkinetic)
**R** - **R**apid and **R**andom movements
**E** - **E**xtrapyramidal system involvement (basal ganglia)
**A** - **A**utosomal dominant inheritance (in Huntington's)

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
