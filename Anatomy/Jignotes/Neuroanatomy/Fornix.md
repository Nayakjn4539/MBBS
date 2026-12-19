---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1012
---
# Fornix

### Gross Anatomy and Parts of the Fornix
The fornix is a prominent C-shaped bundle of nerve fibers in the brain that acts as the major efferent (output) tract of the [[hippocampus]]. It is an integral component of the [[limbic system]] and the [[Papez circuit]], connecting various subcortical structures. 

The fornix is divided into several distinct anatomical parts from posterior to anterior:
1. **Fimbria**: The fibers originate from the hippocampus and initially form a band of white matter known as the fimbria.
2. **Crus (Crura)**: As the fimbria leaves the posterior end of the hippocampus, it arches upwards and forwards to become continuous with the crus of the fornix. 
3. **Commissure of the Fornix (Hippocampal Commissure)**: As the two crura converge beneath the splenium of the corpus callosum, they are interconnected by transverse fibers called the commissure of the fornix. This structure connects the crura and the hippocampal formations of the two cerebral hemispheres.
4. **Body of the Fornix**: The two crura unite in the midline to form the body of the fornix, which travels forward beneath the septum pellucidum and corpus callosum.
5. **Anterior Columns**: Above the interventricular foramen, the body separates into two anterior columns. These columns arch downwards and backwards to terminate primarily in the mammillary body of the diencephalon.

> [!warning] Diagram Alert
> sagittal section of the brain showing the C-shaped course of the fornix from the hippocampus to the mammillary body

### Connections and Pathway
The fornix acts as a vital bridge in the cerebral white matter, predominantly carrying projection fibers.
*   **Primary Origin**: Hippocampal formation.
*   **Primary Terminations**: The anterior columns terminate mostly in the mammillary bodies of the hypothalamus.
*   **Other Projections**: A smaller number of fornical fibers project to the anterior thalamic nuclei, ventral striatum, and medial septum. 
*   **Afferent Fibers**: While mainly efferent, some fibers within the fornix are exclusively afferent to the hippocampus (e.g., fibers from the supramammillary and raphe nuclei, and the locus coeruleus).

### Topographical Relations
The fornix shares important anatomical relationships with several structures located in the center of the brain:
*   **Superiorly**: The body of the fornix is attached to the septum pellucidum and lies inferior to the corpus callosum.
*   **Inferiorly**: It sits above the thalamus and the roof of the third ventricle. It can be physically separated from the underlying choroid plexus.
*   **Anteriorly**: The anterior columns lie immediately anterior to the interventricular foramen (Foramen of Monro), forming its anterior boundary.

### Summary of Fornix Segments

| Part of Fornix | Anatomical Location & Features |
| :--- | :--- |
| **Fimbria** | Flat band of white matter attached to the medial border of the hippocampus. |
| **Crus** | Arching upward continuation of the fimbria under the splenium of the corpus callosum. |
| **Commissure** | Transverse fibers connecting the left and right crura; integrates bilateral hippocampal function. |
| **Body** | Fused central portion lying beneath the septum pellucidum and above the thalamus. |
| **Anterior Column** | Descending fibers that terminate largely in the mammillary bodies. |

### Applied Anatomy and Clinical Significance
*   **Memory and Emotions**: Because it is a principal tract of the Papez circuit, bilateral lesions or damage to the fornix can result in severe memory deficits, particularly the inability to form new recent memories (anterograde amnesia).
*   **Surgical Risk**: As a midline white matter tract, the fornix is highly susceptible to involvement by tumors that favor the third ventricle region. Surgical approaches to third ventricular tumors must carefully navigate around the fornix to prevent profound memory impairment.

***

**Mnemonic to remember the main Fornix pathway:**
**F**ornix **H**elps **T**ransmit **M**emories
*   **F**ornix connects
*   **H**ippocampus 
*   **T**o
*   **M**ammillary bodies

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
