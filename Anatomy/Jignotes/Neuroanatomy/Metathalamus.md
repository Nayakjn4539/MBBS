---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 989
---
# Metathalamus

The metathalamus is a distinct subdivision of the dorsal part of the [[diencephalon]]. It is functionally and structurally associated with the thalamus and serves as a critical relay station for the special somatic sensory pathways of vision and hearing. 

Geographically, the metathalamus is located on each side of the midbrain, situated just below the expanded posterior end of the thalamus, known as the pulvinar. It is composed of two paired oval elevations: the **[[medial geniculate body]]** and the **[[lateral geniculate body]]**.

> [!warning] Diagram Alert
> anatomical location of the medial and lateral geniculate bodies on the posterior aspect of the brainstem and thalamus

#### Medial Geniculate Body (MGB)
The medial geniculate body is an oval elevation located just below the pulvinar of the thalamus and lateral to the superior colliculus. It acts as the final subcortical relay station in the auditory pathway.

*   **Afferent Connections (Input):** 
    *   Receives auditory information via the lateral lemniscus and from both inferior colliculi.
    *   While it receives auditory input from both ears, the signals are predominantly from the contralateral (opposite) ear.
    *   It also receives fibers from the ascending reticular pathway and plays a role in the perception of painful and nociceptive stimuli.
*   **Efferent Connections (Output):** 
    *   The efferent fibers form the auditory radiation.
    *   These fibers project to the primary auditory cortex located in the superior temporal gyrus (Brodmann areas 41 and 42).
*   **Connecting Structure:** The MGB is connected to the inferior colliculus of the midbrain by a band of white matter known as the inferior brachium.

#### Lateral Geniculate Body (LGB)
The lateral geniculate body forms a small elevation on the inferior aspect of the lateral portion of the pulvinar. It is the terminal relay station for the visual pathway before information reaches the cerebral cortex.

*   **Structure:** 
    *   Histologically, the LGB is a highly organized, six-layered structure.
    *   **Layers 1, 4, and 6:** Receive crossed (contralateral) optic fibers.
    *   **Layers 2, 3, and 5:** Receive uncrossed (ipsilateral) optic fibers.
*   **Afferent Connections (Input):**
    *   Receives input predominantly from the lateral root of the optic tract.
    *   It carries visual information representing the opposite field of vision.
*   **Efferent Connections (Output):**
    *   Efferent fibers form the **optic radiation**.
    *   These fibers travel through the retrolentiform part of the internal capsule to terminate in the primary visual cortex of the occipital lobe (Brodmann area 17).
*   **Connecting Structure:** The LGB is connected to the superior colliculus of the midbrain via the superior brachium.

#### Summary of the Metathalamus 

| Component | Main Afferents | Main Efferents | Function |
| :--- | :--- | :--- | :--- |
| **Medial Geniculate Body** | Inferior colliculus, lateral lemniscus | Auditory radiation to the superior temporal gyrus | Relay station for hearing (predominantly from the opposite ear) |
| **Lateral Geniculate Body** | Optic tract | Optic radiation to the visual cortex of the occipital lobe | Relay station for visual information from the opposite field of vision |

#### Mnemonic for the Geniculate Bodies
To easily remember which geniculate body is responsible for which special sense, use the following:
*   **M**edial is for **M**usic (Auditory/Hearing)
*   **L**ateral is for **L**ight (Visual/Sight)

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
