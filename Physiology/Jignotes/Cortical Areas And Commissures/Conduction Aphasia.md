---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1389
---

# Conduction Aphasia

*Note: Specific clinical details outlining the features of conduction aphasia are not found in the given sources, and this information has been supplemented with standard medical knowledge for completeness. I may want to independently verify that outside information. However, the foundational neuroanatomy of the language pathways is directly supported by the sources.*

### Conduction Aphasia

**Definition:**
Conduction aphasia is a specific, rare type of fluent [[aphasia]] characterized primarily by a profound inability to repeat words or phrases, despite having relatively well-preserved spontaneous speech and intact language comprehension. 

**Anatomical Basis and Pathophysiology:**
*   **The Language Centers:** Language function generally resides in the [[categorical hemisphere]] (most commonly the left hemisphere). Understanding of spoken and printed words occurs in the sensory speech center known as Wernicke's area (located in the posterior superior temporal gyrus), while motor speech and word formation are commanded by Broca's area (located in the frontal lobe).
*   **The Connecting Pathway:** Wernicke's area projects critical language information directly to Broca's area via a major white matter tract known as the [[arcuate fasciculus]].
*   **The Lesion:** Conduction aphasia classically occurs due to a localized lesion in the arcuate fasciculus or the adjacent parietal operculum. Because the direct anatomical connection between the comprehension center and the speech production center is severed, the patient cannot effectively relay heard information to the motor cortex for immediate verbal repetition.

> [!warning] Diagram Alert
> Schematic diagram of the left cerebral hemisphere showing Wernickes area, Brocas area, and the interconnecting white matter tract arcuate fasciculus with an X marking a lesion on the tract

**Clinical Features:**
1.  **Impaired Repetition:** The hallmark and defining feature of the condition. Patients severely struggle to repeat words, numbers, or phrases (especially function-heavy phrases like "No ifs, ands, or buts").
2.  **Fluent Speech:** Unlike patients with nonfluent motor aphasias, the patient's spontaneous speech remains largely fluent. 
3.  **Intact Comprehension:** The patient fully understands both spoken and written language because Wernicke's area remains undamaged.
4.  **Frequent Paraphasias:** Patients commonly exhibit phonemic paraphasias (substituting one sound or syllable for another, e.g., saying "papple" instead of "apple").
5.  **Awareness and Frustration:** Because their comprehension is intact, patients are acutely aware of their own speech errors and are often visibly frustrated, making multiple, recurrent attempts to self-correct.

**Comparison of Major Language Disorders:**
*All aphasias represent abnormalities of language functions and are caused by lesions in the categorical hemisphere.*

| Type of Aphasia | Primary Lesion Site | Fluency | Comprehension | Repetition |
| :--- | :--- | :--- | :--- | :--- |
| **Broca's Aphasia** | Broca's area | Impaired (Nonfluent) | Intact | Impaired |
| **Wernicke's Aphasia** | Wernicke's area | Intact (Fluent) | Impaired | Impaired |
| **Conduction Aphasia** | Arcuate fasciculus | Intact | Intact | **Impaired** |
| **Anomic Aphasia** | Angular gyrus | Intact | Intact | Intact |

**Mnemonic:**
*To remember the core features, think of the **ARC**uate fasciculus:*
*   **A** - **A**phasia where comprehension and fluency are preserved.
*   **R** - **R**epetition is remarkably impaired.
*   **C** - **C**onduction pathway is disconnected.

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
