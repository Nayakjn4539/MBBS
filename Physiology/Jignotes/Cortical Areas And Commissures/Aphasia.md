---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1383
---

# Aphasia

### Definition and Etiology
Aphasia is defined as an abnormality or loss of language function (both comprehension and expression) due to brain damage, distinct from defects of vision, hearing, or motor paralysis. It is fundamentally an inability to decode language-encoded sensory information into concepts or to encode concepts into language. 
*   **Etiology:** The most common cause is the [[embolism]] or [[thrombosis]] of a cerebral blood vessel (a [[Stroke and Rheumatic Heart Disease|stroke]]).
*   **Location:** Lesions causing aphasia occur in the [[categorical hemisphere]] (which is the left cerebral hemisphere in the vast majority of individuals).

> [!warning] Diagram Alert
> Brain map showing the lateral view of the cerebral cortex, highlighting the locations of Broca's area, Wernicke's area, the Angular gyrus, and the connecting Arcuate fasciculus

### Relevant Cortical Areas of Language
The processing of language and speech involves four main areas in the association cortex surrounding the sylvian fissure (lateral cerebral sulcus):
1.  **Broca's area:** The motor/executive speech area located in the inferior frontal gyrus that coordinates the pattern for vocalization.
2.  **Wernicke's area:** The sensory/receptive speech area at the posterior end of the superior temporal gyrus, essential for the comprehension and recognition of words.
3.  **[[Arcuate fasciculus]]:** A bundle of white matter fibers that projects from Wernicke's area to Broca's area.
4.  **Angular gyrus:** Located behind Wernicke's area, it processes information from written words so they can be converted into auditory forms in Wernicke's area.

### Classification of Aphasias
Aphasias are generally categorized into nonfluent, fluent, and anomic types, depending on the specific location of the neural lesion.

| Type of Aphasia | Location of Lesion | Fluency | Comprehension | Repetition |
| :--- | :--- | :--- | :--- | :--- |
| **Broca's Aphasia** | Broca's area | Poor | Good | Poor |
| **Wernicke's Aphasia** | Wernicke's area | Good (Jargon) | Poor | Poor |
| **[[Conduction Aphasia]]** | Arcuate fasciculus | Good | Good | Poor |
| **Anomic Aphasia** | Angular gyrus | Good | Good | Good |
| **[[Global Aphasia]]** | Both Broca & Wernicke | Poor | Poor | Poor |

#### 1. Broca's Aphasia (Motor or Expressive Aphasia)
*   **Lesion Site:** Broca's area in the frontal lobe.
*   **Characteristics:** A nonfluent aphasia resulting in slow, labored speech. Patients have severe difficulty generating verbal or written words, sometimes being limited to only two or three words to express a full range of meaning. 
*   **Comprehension:** Patients retain normal language comprehension for spoken and written words.
*   *Note:* The patient is typically fully aware of their deficit and often becomes highly frustrated. 

#### 2. Wernicke's Aphasia (Sensory or Receptive Aphasia)
*   **Lesion Site:** Wernicke's area in the temporal lobe.
*   **Characteristics:** A fluent aphasia where the speech rate is normal or excessive. However, the speech is full of jargon and makes no sense.
*   **Comprehension:** The patient fails to comprehend the meaning of spoken or written words.
*   *Note:* Patients are usually unaware of their mistakes and do not realize that their speech is incomprehensible.

#### 3. Conduction Aphasia
*   **Lesion Site:** Arcuate fasciculus (the neural pathway connecting Wernicke's to Broca's areas).
*   **Characteristics:** Patients speak fluently and their comprehension is well preserved.
*   **Key Deficit:** The patient exhibits a striking inability to repeat words or phrases spoken to them, as the auditory concept cannot be transmitted to the motor output center.

#### 4. Anomic Aphasia
*   **Lesion Site:** Angular gyrus.
*   **Characteristics:** The patient has no difficulty with speech fluency or general auditory comprehension. 
*   **Key Deficit:** The hallmark is anomia—a severe difficulty in naming visual objects or finding the right words. They also have trouble understanding written language or pictures because visual information cannot be properly processed and transmitted to Wernicke's area.

#### 5. Global Aphasia
*   **Lesion Site:** Extensive brain damage involving both Broca's area and Wernicke's area (commonly due to a massive middle cerebral artery stroke).
*   **Characteristics:** Both receptive and expressive functions are lost. Speech is scant and nonfluent, and language comprehension is virtually nonexistent. 

### Rare Modality-Specific Aphasias (Agnosias)
*   **Pure Word Deafness (Auditory Verbal Agnosia):** The patient cannot understand spoken language despite having perfectly intact hearing (audiometry is normal). They can still read, write, and speak normally. Usually caused by bilateral lesions in the superior temporal gyrus.
*   **Pure Word Blindness (Visual Verbal Agnosia):** The patient can speak fluently, understand spoken language, and even write spontaneously or to dictation. However, the capacity to read is completely lost—even the inability to read what they have just written themselves. 

> **Mnemonic for distinguishing the two major aphasias:**
> *   **B**roca's Aphasia = **B**roken speech (Motor output is broken, but they understand).
> *   **W**ernicke's Aphasia = **W**ord salad (Speech flows, but meaning and comprehension are **W**recked).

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
