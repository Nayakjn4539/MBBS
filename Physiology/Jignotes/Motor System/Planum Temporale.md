---
status: pending
tags: []
subject: Physiology
topic: Motor System
up: 1231
---

# Planum Temporale

### Planum Temporale and the Physiology of Language

*Please note: Detailed anatomical definitions of the planum temporale itself are not extensively covered in the provided sources; this specific anatomical information is supplemented by general medical knowledge that you may want to independently verify. However, its functional context within language, speech, aphasia, and cerebral asymmetry is well-supported by the provided sources.*

#### 1. Anatomical Location & Core Concept
*   The planum temporale is a highly specialized cortical region located on the superior temporal gyrus of the temporal lobe.
*   It forms the anatomical heart of the Wernicke area (the sensory speech area).
*   It serves as a critical processing center for auditory signals and the comprehension of language and speech.

#### 2. Cerebral Asymmetry (Hemispheric Dominance)
*   **Asymmetry:** The planum temporale is one of the most prominent structural examples of cerebral asymmetry in the human brain. It is typically significantly larger in the left hemisphere than in the right.
*   **Dominant (Categorical) Hemisphere:** In most individuals, the enlarged left hemisphere is the dominant hemisphere. The neocortex here is highly specialized for language function, speech, and complex cognitive processes.
*   **Nondominant (Representational) Hemisphere:** The opposite hemisphere (usually the right) specializes in visuospatial relations rather than language processing.

#### 3. Role in the Motor System and Language Circuitry
While primarily a sensory and comprehension area, the planum temporale interacts heavily with the motor system to produce spoken language:
*   **Wernicke area (Comprehension):** Processes auditory and visual inputs to understand spoken and written language.
*   **[[Arcuate Fasciculus]] (Conduction):** The critical neural pathway consisting of white matter tracts that projects from the Wernicke area to the Broca area. 
*   **Broca area (Motor Speech):** Located in the frontal lobe, it receives processed linguistic information from the Wernicke area. It then programs the motor cortex to execute the precise muscle movements required for speech production.

> [!warning] Diagram Alert
> Schematic diagram of the brain showing the Wernicke area, Broca area, and the interconnecting arcuate fasciculus

#### 4. Clinical Relevance: The Aphasias
Abnormalities or lesions in the language areas involving the planum temporale and its associated tracts (within the categorical hemisphere) lead to severe language and speech disorders known as aphasias:

| Type of Aphasia | Location of Lesion | Clinical Characteristics |
| :--- | :--- | :--- |
| **Fluent Aphasia** (Wernicke Aphasia) | Wernicke area (including the Planum Temporale) | Speech is fluent, properly paced, and well-articulated but completely lacks meaning (often called "word salad"). Comprehension of language is severely impaired. |
| **Nonfluent Aphasia** (Broca Aphasia) | Broca area | Comprehension of language remains intact, but speech production is halting, effortful, and physically difficult. |
| **Anomic Aphasia** | Angular gyrus | Difficulty in recalling words or naming specific objects, though speech is otherwise fluent and comprehension is intact. |

#### 5. Helpful Mnemonic
To easily remember the functions and pathologies of the two major language areas:
*   **"Broca's is Broken"** $\rightarrow$ Speech production is "broken" or physically difficult (Nonfluent aphasia).
*   **"Wernicke's is Wordy"** $\rightarrow$ Speech is "wordy" and fluent, but comprehension is lost, making the words meaningless (Fluent aphasia).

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
