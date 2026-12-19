---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1382
---

# Anterior Commissure

### Anterior Commissure (Cerebral)
The anterior commissure is a prominent white matter tract (commissural fiber bundle) that connects the two cerebral hemispheres across the midline. While the [[corpus callosum]] is the largest and most well-known commissure, the anterior commissure plays a highly specialized role in interhemispheric communication, particularly for the temporal lobes and the olfactory system.

> [!warning] Diagram Alert
> Sagittal cross-section of the human brain highlighting the anterior commissure, lamina terminalis, optic chiasm, and corpus callosum

#### Anatomy and Location
*   **Position:** Situated in the midsagittal plane, just anterior to the columns of the fornix and the third ventricle.
*   **Relation to Surrounding Structures:** It lies within the lamina terminalis, superior to the [[optic chiasm]] and inferior to the rostrum of the corpus callosum.
*   **Appearance:** On a mid-sagittal MRI or anatomical section, it appears as a distinct, small, round bundle of heavily myelinated nerve fibers.

#### Subdivisions and Connections
The anterior commissure is anatomically and functionally divided into two main components:
1.  **Anterior Limb (Olfactory part):**
    *   Connects the left and right olfactory bulbs, anterior olfactory nuclei, and other structures of the olfactory pathways.
    *   Crucial for the bilateral integration of the sense of smell.
2.  **Posterior Limb (Neocortical/Temporal part):**
    *   The larger of the two limbs in humans.
    *   Connects the anterior regions of the temporal lobes, specifically the middle temporal gyri and inferior temporal gyri.
    *   Interconnects key structures of the [[limbic system]], such as the bilateral amygdalae and the parahippocampal gyri.

#### Functions
*   **Interhemispheric Transfer:** Facilitates the crossover of visual, auditory, and olfactory information between the temporal lobes.
*   **Olfaction:** Coordinates olfactory processing between the two hemispheres, allowing for unified odor perception and localization.
*   **Memory and Emotion:** Because of its robust connections to the amygdalae and the broader limbic system, it plays a supporting role in memory consolidation, emotional processing, and instinctual behaviors.
*   **Compensatory Plasticity:** In individuals with agenesis of the corpus callosum, the anterior commissure often hypertrophies (enlarges) to compensate for the missing interhemispheric connections.

#### Clinical Significance
| Clinical Aspect | Description |
| :--- | :--- |
| **Stereotactic Neurosurgery** | The anterior commissure (AC) and posterior commissure (PC) define the **AC-PC line**, the standard anatomical baseline used for stereotactic targeting in functional neurosurgery (e.g., deep brain stimulation for [[Parkinson's disease]]). |
| **Commissurotomy** | In severe, medically intractable [[epilepsy]], surgery to disconnect the hemispheres (split-brain procedure) primarily targets the corpus callosum. Sometimes, the anterior commissure is also sectioned to completely block the transhemispheric spread of epileptic discharges. |
| **Agenesis of the Corpus Callosum** | Congenital absence of the corpus callosum often leaves the anterior commissure intact, which becomes the primary route for bilateral cortical communication. |

***

### Distinct Entity: Spinal Anterior White Commissure
*Note: Although sharing a similar name, the spinal anterior white commissure is anatomically and functionally entirely distinct from the cerebral anterior commissure.*
*   **Location:** Located in the spinal cord, immediately anterior to the gray commissure and posterior to the anterior median fissure.
*   **Function:** It is a critical crossing point (decussation) for ascending sensory pathways.
*   **Pathway Relevance:** In the [[paleospinothalamic pathway]] (and the [[neospinothalamic pathway]]), second-order neurons carrying pain sensations (from peripheral slow-chronic type C pain fibers and some type A-delta fibers) have their cell bodies in the dorsal horn. Their axons pass through the spinal anterior commissure to the opposite side of the cord before ascending to the brain in the anterolateral pathway.
*   **Clinical Relevance:** A lesion expanding centrally in the spinal cord (e.g., [[syringomyelia]]) characteristically damages these crossing fibers first, leading to a bilateral loss of pain sensation and temperature sensation in a cape-like distribution (known as dissociated sensory loss).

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
