---
status: pending
tags: []
subject: Physiology
topic: Visual Pathway And Cortex
up: 1427
---

# Extrastriate Visual Cortex

The extrastriate visual cortex encompasses the cortical areas adjacent to the [[primary visual cortex]] (Brodmann's area 17) that are responsible for higher-order processing of visual information. These regions are primarily designated as Brodmann's area 18 and Brodmann's area 19 (also known as prestriate visual areas), and they extend into the temporal lobe and parietal lobe to integrate complex visual stimuli. 

> [!warning] Diagram Alert
> Sagittal and lateral views of the brain highlighting the primary visual cortex, extrastriate visual areas (areas 18 and 19), and the dorsal and ventral visual streams

#### Functional Divisions and Pathways
The processing of visual information in the extrastriate visual areas is highly specialized and is divided into distinct functional streams. These streams are influenced by specific types of ganglion cells originating in the [[retina]].

**1. The Ventral Stream (The "What" Pathway)**
*   **Driven by:** P cells (Parvocellular pathway).
*   **Cortical Destination:** Travels toward the inferotemporal cortex. This includes portions of the inferior temporal gyrus, which maps to Brodmann's area 20, Brodmann's area 21, and Brodmann's area 37.
*   **Functions:** Primarily concerned with detailed visual analysis and object recognition.
    *   Form detection
    *   Color vision
    *   Face discrimination
*   **Connections:** Receives input from prestriate visual areas, the pulvinar area of the [[thalamus]], and the parietal lobe. It subsequently projects to regions such as the [[amygdala]], entorhinal cortex, and [[basal ganglia]] to integrate visual data with memory and emotion.

**2. The Dorsal Stream (The "Where" / "How" Pathway)**
*   **Driven by:** M cells (Magnocellular pathway).
*   **Cortical Destination:** Travels toward regions of the middle temporal cortex and the parietal cortex (specifically the posteroinferior parietal cortex).
*   **Functions:** Concerned with spatial awareness, tracking, and the guidance of action.
    *   Motion detection
    *   Control of eye movements

#### Summary Comparison of Extrastriate Pathways

| Feature | Ventral Stream | Dorsal Stream |
| :--- | :--- | :--- |
| **Associated Cell Type** | P cells | M cells |
| **Cortical Destination** | Inferotemporal cortex | Middle temporal cortex and Parietal cortex |
| **Primary Functions** | Form detection, color vision, face discrimination | Motion detection, control of eye movements |
| **Informal Name** | "What" pathway | "Where" / "How" pathway |

*Mnemonic:*
To easily remember the specific cell types and their corresponding extrastriate functions:
*   **P** cells process **P**ortraits (Faces, Forms, and Colors).
*   **M** cells process **M**otion and **M**ovement (Eye tracking).

#### Associated Brain Regions in Visual Processing
Visual stimuli activate a widespread network beyond just the primary and extrastriate cortices. Additional structures activated during complex visual processing include:
*   [[Lateral geniculate body]] (LGB) of the thalamus
*   Superior colliculi and pretectal nucleus
*   [[Suprachiasmatic nucleus]]
*   [[Frontal eye field]] (Brodmann's area 8)
*   Subcortical structures like the [[caudate nucleus]], [[putamen]], amygdala, and claustrum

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
