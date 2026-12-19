---
status: pending
tags: []
subject: Physiology
topic: Cerebellum
up: 1290
---

# Fastigial Nucleus

The fastigial nucleus is the most medially located of the four [[deep cerebellar nuclei]] within the white matter of the cerebellum. It serves as a major relay and integration center for motor control, specifically regulating posture, equilibrium, and gross movements of the axial musculature.

#### Anatomical Location and Organization
*   **Position:** Situated immediately adjacent to the midline in the roof of the fourth ventricle, making it the most medial of the deep cerebellar nuclei.
*   **Phylogenetic Association:** It is functionally and phylogenetically associated with the [[vestibulocerebellum]] (comprising the flocculonodular lobe) and the medial portion of the [[spinocerebellum]] (the vermis). 

**Mnemonic for Deep Cerebellar Nuclei (Lateral to Medial):**
*   **D**on't **E**at **G**reasy **F**ood
    *   **D**entate
    *   **E**mboliform
    *   **G**lobose
    *   **F**astigial (Most medial)

#### Afferent Connections (Inputs)
The fastigial nucleus receives both inhibitory and excitatory inputs that modulate its baseline firing rate:
1.  **Inhibitory Inputs:** Arise from the Purkinje cells located in the cerebellar cortex of the vermis and the flocculonodular lobe. These use [[gamma-aminobutyric acid]] (GABA) as their neurotransmitter.
2.  **Excitatory Inputs:** Arise from collateral branches of incoming [[mossy fibers]] and [[climbing fibers]] before these fibers ascend to the cerebellar cortex. 

#### Efferent Connections (Outputs)
Despite receiving inhibitory input from Purkinje cells, the overall output from the fastigial nucleus to the brainstem is strictly excitatory. The efferent fibers exit the cerebellum primarily via the inferior cerebellar peduncle.
*   **Vestibular Nuclei:** A significant number of fibers project to the vestibular nuclei (forming the fastigioreticular tract) to regulate equilibrium and balance.
*   **Reticular Formation:** Fibers project to the medullary reticular formation and pontine reticular formation, influencing the reticulospinal tracts.
*   **Spinal Cord:** A minor, direct cerebellospinal pathway arises principally from the fastigial nucleus to directly influence spinal motor neurons.
*   **Uncinate Fasciculus (Hook Bundle):** A specialized bundle of crossed fibers from the fastigial nucleus that loops over the superior cerebellar peduncle before exiting via the inferior cerebellar peduncle. Uncrossed fibers are also present.

> [!warning] Diagram Alert
> flowchart showing the afferent and efferent connections of the fastigial nucleus

#### Functional Role in Motor Control
| Function | Mechanism / Pathway |
| :--- | :--- |
| **Posture and Equilibrium** | Integrates sensory information from the [[vestibular apparatus]] and projects to the vestibular nuclei to modulate the vestibulospinal tract, adjusting tone in antigravity muscles. |
| **Control of Axial Muscles** | Regulates the muscles of the trunk, neck, shoulders, and hips by processing signals from the vermis and projecting to medial descending systems. |
| **Eye Movements** | Coordination of gaze and stabilization of eye movements via connections linking the flocculonodular lobe to the vestibular nuclei. |

#### Clinical Significance
Lesions affecting the medial cerebellum or isolated damage to the fastigial nucleus disrupt the coordination of the axial musculature and vestibular pathways.
*   **Truncal Ataxia:** An inability to maintain a stable, upright posture, often resulting in a wide-based, staggering, or "drunken" gait.
*   **[[Nystagmus]]:** Involuntary, rhythmic oscillatory movements of the eyes due to loss of regulation over the vestibulo-ocular reflex.
*   **Hypotonia:** Decreased [[muscle tone]] may occasionally be observed due to the loss of excitatory drive from the fastigial nucleus to the descending motor pathways.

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
