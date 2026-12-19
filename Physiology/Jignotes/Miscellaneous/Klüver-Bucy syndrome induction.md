---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1537
---

# Klüver-Bucy syndrome induction

### Etiology and Pathophysiology
Klüver-Bucy syndrome is a rare behavioral and neurological disorder primarily induced by bilateral temporal lobe lesions or the surgical removal of both temporal lobes (bilateral temporal lobectomy). This extensive damage inherently disrupts critical structures within the temporal lobe and the associated [[limbic system]], which are responsible for processing emotion, memory, and sensory inputs.

### Clinical Features
The clinical presentation of Klüver-Bucy syndrome is highly distinct and is characterized by a specific cluster of behavioral changes resulting from the loss of temporal lobe regulation. The hallmark manifestations include:

*   **Visual agnosia**: Patients experience a complete loss of the ability to recognize or understand the meaning of objects relying solely on visual cues. 
*   **Oral Exploration**: There is a profound and compulsive tendency to examine all objects orally, including those that are completely inappropriate or even dangerous.
*   **Attention to Irrelevant Stimuli**: Patients exhibit hyper-reactivity, demonstrating an uncontrollable urge to attend to and notice irrelevant visual stimuli in their environment.
*   **Hypersexuality**: The syndrome presents with a dramatic, often inappropriate increase in sexual behavior and urges.
*   **Dietary Changes**: Patients undergo severe changes in their dietary habits, which commonly present as overeating or consuming non-food items.
*   **Decreased Emotionality**: There is a striking loss of normal emotional responses (such as fear and anger), leaving the patient with a flat affect and extreme docility.

> [!warning] Diagram Alert
> Anatomical illustration of the brain indicating bilateral temporal lobe lesions and highlighting the specific affected limbic system structures like the amygdala

### Summary of Clinical Manifestations

| Symptom Category | Clinical Presentation |
| :--- | :--- |
| **Sensory / Visual** | Visual agnosia (inability to visually recognize object meaning) |
| **Physical / Behavioral** | Compulsive oral examination of objects; fixation on irrelevant stimuli |
| **Emotional** | Blunted affect, docility, and markedly decreased emotionality |
| **Basic Drives** | Uninhibited hypersexuality; profound dietary changes |

### Mnemonic
To easily recall the classic features of Klüver-Bucy syndrome, remember the acronym **DOVES**:
*   **D**ietary changes
*   **O**ral exploration
*   **V**isual agnosia
*   **E**motionless (decreased emotionality)
*   **S**exuality increased (hypersexuality)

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
