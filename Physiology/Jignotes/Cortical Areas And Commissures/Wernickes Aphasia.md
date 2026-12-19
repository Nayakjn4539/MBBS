---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1388
---

# Wernickes Aphasia

### Definition and Synonyms

Wernicke's aphasia, also referred to as [[sensory aphasia]], receptive aphasia, or fluent aphasia, is a severe language disorder characterized by a profound impairment in the comprehension of speech and the production of highly fluent but meaningless language. 

### Anatomical Location and Pathophysiology

The condition most frequently results from damage or lesions to Wernicke's area. 

*   **Location:** Wernicke's area is located at the posterior end of the superior temporal gyrus within the dominant hemisphere (which is the left hemisphere for the vast majority of right-handed individuals). 
*   **Normal Function:** This region acts as the general interpretive center of the brain, essential for the comprehension, recognition, and construction of words and language. It processes visual and auditory information fed from the [[primary visual cortex]] and [[primary auditory cortex]] to convert it into coherent thought.
*   **Effect of Lesions:** When a lesion damages this area, patients can hear spoken words and see printed words perfectly well, but they are completely unable to interpret the underlying thought or meaning that is being expressed.

> [!warning] Diagram Alert
> lateral view of the dominant cerebral hemisphere showing the location of Wernickes area in the posterior superior temporal gyrus and its connection via the arcuate fasciculus to Brocas area in the frontal lobe

### Clinical Features

The hallmark of Wernicke's aphasia is a profound disconnect between the mechanical ability to speak and the cognitive ability to generate or understand meaning. 

*   **Speech Comprehension:** Patients fail to comprehend the meaning of spoken or written words. 
*   **Speech Fluency:** The patient retains the ability to speak. Speech is relatively fluent, maintaining normal rhythm, intonation, and articulation. 
*   **Speech Content:** Because the ability to formulate thoughts into appropriate word sequences is destroyed, the speech output is full of jargon and neologisms (invented or made-up words). This produces a highly characteristic paraphasic speech (using mal-formed words or nonwords) that makes little to no sense to the listener. 
*   **Writing:** The ability to write is usually abnormal and mirrors the deficits seen in their spoken language. 
*   **Global Progression:** If the lesion in Wernicke's area is widespread and extends backward into the angular gyrus, inferiorly into the lower temporal lobe, and superiorly to the sylvian fissure, the patient may suffer from [[global aphasia]], leaving them almost totally demented for language understanding or communication. 

### Differentiating Aphasias

Understanding the distinction between different aphasias is critical for localizing cortical lesions.

| Feature | Wernicke's Aphasia (Sensory) | Broca's Aphasia (Motor) |
| :--- | :--- | :--- |
| **Alternative Names** | Receptive aphasia, fluent aphasia | Expressive aphasia, nonfluent aphasia |
| **Lesion Location** | Posterior superior temporal gyrus | Inferior frontal lobe |
| **Speech Fluency** | Highly fluent but nonsensical | Nonfluent, effortful, scant speech |
| **Speech Comprehension**| Severely impaired | Relatively preserved |
| **Use of Words** | Full of jargon, neologisms, and paraphasia | Uses single words or uncoordinated utterances |

### Mnemonic

To remember the key features of Wernicke's aphasia, remember the **"3 W's"**:
*   **W**ernicke's
*   **W**ord Salad (Speech is very fluent and wordy, but completely mixed up with neologisms)
*   **W**hat? (The patient cannot comprehend what you are saying to them)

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
