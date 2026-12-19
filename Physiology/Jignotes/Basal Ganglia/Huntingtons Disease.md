---
status: pending
tags: []
subject: Physiology
topic: Basal Ganglia
up: 1276
---

# Huntingtons Disease

### Huntington Disease: Overview
*   Huntington disease is a progressive, fatal, autosomal dominant disorder affecting the [[Examination of the Newborn#Nervous System|nervous system]].
*   It classically presents with hyperkinetic motor abnormalities, cognitive decline, and psychiatric symptoms.
*   The worldwide prevalence is approximately 5 out of 100,000 individuals.

### Genetic Basis
*   **Inheritance:** Inherited as an autosomal dominant disorder.
*   **Genetic Mutation:** The abnormal gene responsible for the disease is located near the end of the short arm of chromosome 4.
*   **Mutation Type:** It is characterized by a trinucleotide repeat expansion involving cytosine-adenine-guanine (CAG) repeats.
*   **Protein Product:** Each CAG triplet codes for the amino acid [[glutamine]], resulting in a mutated huntingtin protein containing multiple extra glutamine residues.
*   **Anticipation:** The severity and age of onset correlate with the number of repeats: the greater the number of CAG repeats, the earlier the age of onset and the more rapid the progression of the disease.

| Parameter | Normal Individuals | Huntington Disease Patients |
| :--- | :--- | :--- |
| **CAG repeats** | 11 to 34 copies | 42 to 86 or more copies |
| **Huntingtin Protein** | Normal function in axonal trafficking, gene transcription regulation, and cell survival | Forms poorly soluble, toxic protein aggregates in cell nuclei |

### Neuropathology in the Basal Ganglia
> [!warning] Diagram Alert
> flowchart showing the loss of GABAergic input from the striatum to the external globus pallidus and the resulting disinhibition in the indirect motor pathway
*   The initial and most prominent detectable damage in Huntington disease is the degeneration of medium spiny neurons within the striatum.
*   These neurons are part of an inhibitory GABAergic pathway that normally projects to the external globus pallidus (GPe).
*   The loss of this GABAergic pathway releases the normal inhibition on the GPe, which ultimately leads to an overactive motor output causing the hyperkinetic features of the disease.
*   As the disease progresses, there is also a loss of acetylcholine-secreting neurons, particularly in the thinking areas of the cerebral cortex, which is believed to be the primary cause of the associated [[Vascular Dementia|dementia]].
*   The toxic effect is driven by the poorly soluble protein aggregates of mutated huntingtin, which cause neuronal cell death.

### Clinical Features
The onset of symptoms typically occurs between the ages of 30 and 50. The disease progresses relentlessly, usually leading to death within 10 to 15 years after symptom onset.

**Motor Symptoms (Hyperkinetic)**
*   An early sign is a jerky, uncoordinated trajectory of the hand when reaching to touch an object, especially near the end of the reach.
*   As the disease progresses, severe choreiform movements (rapid, involuntary, dancing-like movements) appear and gradually increase until they completely incapacitate the patient.
*   Speech becomes slurred and eventually incomprehensible.

**Cognitive and Psychiatric Symptoms**
*   Patients develop progressive dementia due to widespread neuronal loss, particularly of cortical acetylcholine-secreting neurons.

### Memory Aid / Mnemonic
To remember the key facts about Huntington's genetics and symptoms, use the mnemonic **"Hunting for a CAGed animal with 4 legs at age 40"**:
*   **Hunting** = Huntington disease
*   **CAG**ed = CAG repeats (codes for Glutamine)
*   **4** legs = Chromosome 4
*   Age **40** = Average age of onset is roughly 40 (usually presents between the ages of 30 and 50).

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
