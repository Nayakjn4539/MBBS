---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1386
---

# Sensory Aphasia

### Definition and Synonyms
Sensory aphasia, commonly known as Wernicke's aphasia, receptive aphasia, or fluent aphasia, is a distinct language disorder characterized by a severe deficit in language comprehension. In this condition, the patient has no visual or auditory impairment, but completely loses the ability to decode or interpret language-encoded sensory information into meaningful concepts. 

### Anatomical Localization
*   **Site of Lesion:** The defect lies in Wernicke's area.
*   **Location:** The posterior end of the superior temporal gyrus of the dominant hemisphere (which is the left hemisphere in almost all right-handed individuals and most left-handed individuals).
*   **Cortical Representation:** It primarily corresponds to a portion of the parietal-temporal-occipital association cortex (often anatomically mapped near Brodmann area 22).

> [!warning] Diagram Alert
> Lateral view of the dominant cerebral hemisphere showing Wernicke's area in the superior temporal gyrus, Broca's area in the frontal lobe, and the connecting arcuate fasciculus

### Clinical Features
Patients presenting with sensory aphasia exhibit a classic set of symptoms:
1.  **Impaired Comprehension:** Complete or partial inability to understand spoken or written words.
2.  **Fluent, Meaningless Speech:** The physical motor control of the larynx, lips, and tongue is intact. The patient speaks fluently with normal articulation and intonation, but the words are entirely jumbled and lack coherent meaning, a symptom often referred to as jargon aphasia or forming a word salad.
3.  **Lack of Insight (Anosognosia):** Patients are typically unaware of their profound communication deficit and may become frustrated when others do not understand their fluent but nonsensical speech.
4.  **Intact Sensation:** Patients can hear sounds and see written text perfectly well (no deafness or blindness), but the brain cannot translate these sensory inputs into understood language.

### Pathophysiology
The normal physiology of speech and language relies on the sequential transfer of information. 
*   **Normal Pathway:** Visual information (reading) or auditory information (hearing) is transmitted to Wernicke's area for perception and comprehension. After a thought is formulated, Wernicke's area projects signals via the [[arcuate fasciculus]] to Broca's area (the motor speech area) in the frontal lobe, which then coordinates the motor execution of speech.
*   **Mechanism of Deficit:** When a lesion destroys Wernicke's area, the patient fails to formulate the thoughts to be communicated. Even if the lesion is slightly less severe, the patient may still be able to formulate thoughts but is unable to assemble the appropriate sequences of words to express those thoughts, leading to fluent but jumbled output.

### Comparison: Sensory vs. Motor Aphasia
To properly distinguish between the two primary types of [[aphasia]] evaluated in a clinical setting:

| Feature | Sensory Aphasia (Wernicke's aphasia) | [[Motor Aphasia]] (Broca's aphasia) |
| :--- | :--- | :--- |
| **Alternative Name** | Receptive aphasia / Fluent aphasia | Expressive aphasia / Nonfluent aphasia |
| **Site of Lesion** | Posterior superior temporal gyrus | Inferior frontal gyrus |
| **Speech Production** | Fluent, effortless, but meaningless | Scant, slow, difficult, but meaningful |
| **Comprehension** | Severely impaired | Mostly intact |
| **Patient Awareness** | Usually unaware of deficit | Acutely aware and easily frustrated |

### Associated Language Disorders (Variants)
*   **[[Conduction Aphasia]]:** Caused by a lesion in the arcuate fasciculus, the white matter tract connecting Wernicke's area and Broca's area. Comprehension remains intact, but the patient cannot repeat spoken words.
*   **Anomic Aphasia:** Caused by a lesion in the angular gyrus (located just behind Wernicke's area). Patients have severe difficulty understanding written language or pictures (visual information cannot be mapped to auditory forms in Wernicke's area) but spoken language comprehension remains relatively intact.
*   **[[Global Aphasia]]:** A massive lesion involving both the receptive (Wernicke's area) and expressive (Broca's area) functional centers, resulting in speech that is both scant (nonfluent) and lacking in comprehension.

> **Mnemonic for Aphasias:**
> *   **W**ernicke’s = **W**ord salad (fluent but makes no sense) + **W**hat? (cannot comprehend).
> *   **B**roca’s = **B**roken speech (nonfluent, hard to produce words).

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
