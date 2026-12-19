---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1385
---


# Motor Aphasia (Broca's Aphasia)

**Definition and Synonyms**
Motor aphasia, commonly referred to as Broca's aphasia or nonfluent aphasia, is an abnormality of language function characterized by a severe impairment in the ability to produce spoken or written language. It occurs due to lesions in the specific motor speech areas of the [[categorical hemisphere]] (which is the left hemisphere in most right-handed individuals).

> [!warning] Diagram Alert
> Lateral view of the left cerebral hemisphere highlighting Broca's area in the frontal lobe, its relationship to the primary motor cortex, and the sylvian fissure

### Anatomical Location
The structural defect causing motor aphasia is localized to Broca's area (Brodmann areas 44 and 45). 
*   **Lobe:** Located in the frontal lobe.
*   **Surrounding Landmarks:** It lies immediately anterior to the [[primary motor cortex]] (precentral gyrus) and just above the sylvian fissure (lateral sulcus).

### Pathophysiology and Function
Broca's area serves as the premier motor speech area responsible for word formation and the complex coordination required for articulation. 
*   **Motor Coordination:** It coordinates the sequential muscular movements of the mouth, [[tongue]], [[larynx]], and vocal cords.
*   **Respiratory Integration:** A closely associated cortical area simultaneously activates appropriate respiratory functions to push air through the vocal cords synchronously with oral and lingual movements during speech.
*   **Lesion Consequences:** When Broca's area is damaged, the intricate premotor neuronal activities related to speech are lost. The physical structures for vocalization (muscles and nerves) remain intact, but the brain loses the ability to execute the pre-planned motor sequences required to form understandable words.

### Clinical Features
Patients presenting with motor aphasia exhibit a classic and distinct set of clinical manifestations:
*   **Intact Comprehension:** The patient is fully capable of comprehending spoken and written words because Wernicke's area (the sensory speech area) and the sensory association areas remain unaffected.
*   **Nonfluent Speech:** The patient loses the ability to speak whole words. Speech is halting, heavily labored, and restricted. 
*   **Vocalization without Articulation:** Damage does not prevent the person from vocalizing entirely; instead, it reduces their output to uncoordinated utterances or occasional, simple, isolated words such as "yes" or "no".
*   **Intact Muscular Function:** Because the primary motor cortex and the cranial nerves themselves may not be directly damaged, there is usually no true paralysis of the facial or laryngeal muscles, although accompanying [[hemiplegia]] may occur if the lesion extends posteriorly into the motor cortex.

### Mnemonic
To easily remember the features of **Broca's** aphasia, think of:
**BROCA** = **Bro**ken speech (non-fluent, difficulty speaking). 
*The mouth is broken, but the brain's understanding is intact.*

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
