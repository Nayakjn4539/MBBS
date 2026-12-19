---
status: pending
tags: []
subject: Physiology
topic: Mechanism Of Hearing
up: 1473
---

# Primary Auditory Cortex

The primary auditory cortex is the highest-level processing center for auditory information in the mammalian brain, responsible for the conscious perception and interpretation of sound.

#### Anatomical Location and Structure
*   **Brodmann's Area:** It mainly corresponds to Brodmann's area 41 (and partly area 42).
*   **Anatomical Position:** It is located in the Sylvian fissure (lateral cerebral sulcus), specifically residing on the superior temporal gyrus of the temporal lobe.
*   **Afferent Input:** It receives its primary ascending sensory input from the [[medial geniculate body]] of the [[thalamus]]. 

> [!warning] Diagram Alert
> diagram showing the lateral view of the cerebral hemisphere highlighting the superior temporal gyrus and the primary auditory cortex within the sylvian fissure

#### Topographical and Columnar Organization
Similar to the visual and somatosensory cortices, the primary auditory cortex is highly organized to process specific sensory properties efficiently.

*   **Tonotopic Map:** The auditory map of the [[cochlea]] has a precise point-for-point representation in the auditory cortex.
    *   **High-frequency sounds (High tones):** Represented **posteromedially**.
    *   **Low-frequency sounds (Low tones):** Represented **anterolaterally**.
*   **Isofrequency Columns:** Neurons in the auditory cortex are organized into vertical columns extending down through the cortical layers. All neurons within a single perpendicular column respond optimally to the exact same sound frequency.

| Tone Frequency | Cortical Representation Site |
| :--- | :--- |
| **High tones** | Posteromedial region |
| **Low tones** | Anterolateral region |

*Mnemonic to remember tonotopic mapping:* 
**H**igh **P**rofile, **L**ow **A**ttention 
(**H**igh tones = **P**osteromedial; **L**ow tones = **A**nterolateral)

#### Physiological Mechanisms of Sound Processing
*   **Frequency Sharpening via Lateral Inhibition:** The frequency range to which an individual neuron in the primary auditory cortex responds is significantly narrower than that of the neurons in the [[cochlear nuclei]] or brainstem relay nuclei. This highly specific frequency discrimination is achieved through lateral inhibition. Stimulation of a specific frequency pathway inhibits adjacent pathways, thereby "sharpening" the signal and allowing for precise pitch discrimination.
*   **Sound Localization:** The auditory cortex integrates comparative signals (differences in sound intensity and arrival time) received from both ears. This bilateral processing is strictly required for the accurate spatial localization of a sound source. 

#### Applied Physiology and Clinical Correlates
Lesions in the central auditory pathways present differently depending on whether the damage is unilateral, bilateral, or involves association areas.

*   **Unilateral Lesion:** Destruction of the primary auditory cortex on one side **does not cause deafness** in either ear. This is due to the extensive crossover of the auditory neural pathways in the brainstem (e.g., at the trapezoid body and commissure of the inferior colliculi), meaning both cortices receive signals from both ears. However, a unilateral lesion will significantly impair the patient's ability to localize the source of a sound.
*   **Bilateral Lesion:** Complete destruction of both primary auditory cortices results in a profound reduction in hearing sensitivity and conscious sound perception (cortical deafness).
*   **Lesions of the Auditory Association Cortex:** Damage to surrounding secondary areas, such as Wernicke's area (in the posterior portion of the superior temporal gyrus), does not reduce hearing acuity or tone differentiation. However, it results in [[sensory aphasia]] (or Wernicke's aphasia), where the patient can hear spoken words perfectly well but is entirely unable to interpret their meaning.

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
