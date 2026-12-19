---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Olfaction
up: 1490
---

# Olfactory Glomerulus

### Overview and Location
The olfactory glomerulus (plural: olfactory glomeruli) is a distinct, spherical synaptic cluster located within the [[olfactory bulb]]. It represents the initial synaptic relay station of the olfactory pathway, where information from the external environment (via the nasal mucosa) is transferred to the [[central nervous system]].

### Cellular Components of the Olfactory Glomerulus
The olfactory bulb contains four major types of neurons that interact within and around the olfactory glomeruli. 

| Cell Type | Function / Classification | Role in the Glomerulus |
| :--- | :--- | :--- |
| **Olfactory sensory neurons** | Primary afferent neurons | Axons from these cells pass through the cribriform plate and terminate in the glomerulus. |
| **Mitral cells** | Second-order projection neurons | Primary dendrites synapse with olfactory axons inside the glomerulus; their axons form the [[olfactory tract]] to the olfactory cortex. |
| **Tufted cells** | Second-order projection neurons | Similar to mitral cells, they receive primary sensory input within the glomerulus and project to higher brain centers. |
| **Periglomerular cells** | Inhibitory interneurons | Mediate lateral inhibition between adjacent glomeruli for contrast enhancement. |
| **Granule cells** | Inhibitory interneurons | Make reciprocal inhibitory synapses with mitral and tufted cells to sharpen the olfactory signal. |

**Mnemonic to remember the cells of the olfactory bulb:**
**M**any **T**iny **P**articles **G**ather!
*   **M**itral cells
*   **T**ufted cells
*   **P**eriglomerular cells
*   **G**ranule cells

### Synaptic Organization & Neurotransmission
Within the olfactory glomerulus, highly organized and specific synaptic connections occur:
1. **Afferent Input:** As the axons of the olfactory sensory neurons reach the olfactory bulb, they branch extensively as they approach a specific olfactory glomerulus to synapse on the primary dendrites of the mitral cells and tufted cells. 
2. **Excitatory Neurotransmission:** The primary sensory axons release glutamate, which acts as the major excitatory neurotransmitter activating the second-order projection neurons (mitral and tufted cells).
3. **Inhibitory Neurotransmission:** The periglomerular cells and granule cells release [[Gamma-Aminobutyric Acid|GABA]], providing critical inhibitory feedback. This synaptic organization underlies stimulus adaptation and contrast enhancement, allowing for the sharpening of specific odor signals (lateral inhibition).

> [!warning] Diagram Alert
> neural circuits of the olfactory bulb showing olfactory receptor cells synapsing in the olfactory glomeruli with mitral tufted and periglomerular cells

### Functional Significance: The Odor Map
The anatomical arrangement of the olfactory glomeruli provides the foundation for odor discrimination and sensory coding:
*   **Receptor Specificity:** The human [[olfactory epithelium]] contains approximately 400 functional olfactory genes. Each individual olfactory sensory neuron expresses only *one* type of odorant receptor.
*   **Convergence:** Each glomerulus acts as a highly specific target. The axons of thousands of olfactory sensory neurons that express the *same exact* odorant receptor converge onto only one or two specific olfactory glomeruli.
*   **Spatial Mapping:** This precise convergence creates a distinct, two-dimensional spatial map within the olfactory bulb. A specific odorant will activate a unique pattern or combination of glomeruli. The central olfactory system decodes this specific pattern of glomerular activation to identify and differentiate over 1 million distinct odors.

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
