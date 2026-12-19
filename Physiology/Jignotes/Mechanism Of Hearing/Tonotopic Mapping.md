---
status: pending
tags: []
subject: Physiology
topic: Mechanism Of Hearing
up: 1474
---

# Tonotopic Mapping

### Definition and Concept
Tonotopic mapping (or tonotopy) is the highly organized spatial arrangement of where sounds of different frequency are processed within the nervous system. It represents the primary mechanism by which the auditory system discriminates pitch. This spatial organization begins mechanically at the receptor level in the [[cochlea]] and is strictly maintained throughout every relay station of the central auditory pathway up to the [[primary auditory cortex]]. 

Neurons within these structures are orderly arranged according to their "best" or "characteristic" frequencies, creating a precise topographical map of sound frequencies.

### Level 1: Peripheral Tonotopy (The Cochlea)
The foundation of tonotopic mapping is established by the mechanical properties of the basilar membrane inside the cochlea, which acts as the primary pitch discriminator. The membrane changes in width and stiffness along its length from the base (near the oval window) to the apex (near the helicotrema).

> [!warning] Diagram Alert
> Basilar membrane uncoiled showing the spatial distribution of frequencies from the stiff base (high frequency) to the flexible apex (low frequency)

#### Mechanical Properties of the Basilar Membrane
| Characteristic | Base of Cochlea | Apex of Cochlea (Helicotrema) |
| :--- | :--- | :--- |
| **Width** | Narrow | Wide |
| **Stiffness** | High (Stiff/Rigid) | Low (Floppy/Flexible) |
| **Optimal Stimulus** | High-frequency sounds (e.g., 8000–20,000 Hz) | Low-frequency sounds (e.g., 20–200 Hz) |
| **Vibration Pattern** | Wave peaks early and dies out quickly | Wave travels all the way up before peaking |

When a sound wave enters the inner ear, it creates a traveling wave that moves along the basilar membrane. The wave peaks at the specific region of the membrane that resonates with that exact frequency, stimulating the highly localized hair cells (primarily inner hair cells) in that specific location.

### Level 2: Central Auditory Pathways
The specific sensory neurons innervating the activated hair cells project via the cochlear nerve to the brainstem. The spatial mapping of frequencies is preserved at every successive relay nucleus in the brain.

**Tonotopic maps have been mapped and found sequentially in the:**
1.  [[Cochlear nuclei]]
2.  [[Superior olivary complex]]
3.  [[Inferior colliculus]]
4.  Medial geniculate nucleus (of the [[thalamus]])
5.  Primary auditory cortex

*Mnemonic for the Central Auditory Pathway:* 
**C S L I M** (CS LIM)
**C**ochlear nuclei -> **S**uperior olivary complex -> **L**ateral lemniscus -> **I**nferior colliculus -> **M**edial geniculate body -> Auditory Cortex.

### Sensory Encoding and Signal Sharpening
While the basilar membrane at the base of the cochlea can be stimulated broadly by sounds of many frequencies, the corresponding neurons in the primary auditory cortex respond only to a very narrow, specific range of frequencies. 

*   **Lateral Inhibition:** As signals ascend through the central auditory pathway, the frequency response becomes systematically "sharpened". 
*   **Mechanism:** Stimulation of the cochlea at one primary frequency excites its direct pathway but simultaneously sends collateral fibers to exert inhibitory influences on adjacent frequency pathways.
*   **Result:** This suppresses background noise and sharpens the contrast, allowing the primary auditory cortex to achieve highly precise pitch discrimination.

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
