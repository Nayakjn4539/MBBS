---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1057
---

# Huntington's Disease

### Definition and Overview
[[Huntington's Disease|Huntington disease]] (also known as Huntington's chorea) is an inherited, progressive neurodegenerative disorder characterized by a classic clinical triad of movement abnormalities, cognitive decline, and psychiatric disturbances. 

### Genetics and Inheritance
The genetic basis of Huntington disease is characterized by the pathologic amplification of specific DNA sequences.

*   **Mode of Inheritance:** It is an autosomal dominant disorder.
*   **Genetic Mutation:** It is caused by an expansion of trinucleotide repeats specifically consisting of the **CAG** sequence.
*   **Affected Gene:** The mutation involves the HTT gene (which encodes the Huntingtin protein), located on the short arm of chromosome 4 (4p16.3).
*   **[[Single gene disorders#Anticipation|Anticipation]]:** The phenomenon where disease severity increases and age of onset decreases in successive generations. In Huntington disease, further expansion of the CAG repeats preferentially occurs during [[spermatogenesis]].

| Genetic Feature | Normal Population | Huntington Disease |
| :--- | :--- | :--- |
| **Gene Location** | 4p16.3 | 4p16.3 |
| **Repeat Sequence** | CAG | CAG |
| **Number of Repeats** | 6–35 repeats | 39–250 repeats |

### Pathogenesis
The underlying mechanism of cellular injury in Huntington disease is distinct from many other genetic deficiencies:
*   **Gain-of-Function:** The expanded CAG repeat leads to a toxic gain-of-function mutation.
*   **Protein Accumulation:** The mutation produces an abnormal, aggregate-prone Huntingtin protein. Impaired [[autophagy]] leads to the secondary accumulation of these ubiquitinated polypeptides within the affected cells, resulting in severe cellular toxicity.
*   **Neuronal Death:** The toxic accumulation specifically targets and causes the degeneration of GABAergic neurons (inhibitory neurons) within the brain.

### Morphologic Features
The primary anatomical pathology is localized to specific regions of the brain's motor control centers.
*   The hallmark pathological finding is the severe degeneration and atrophy of the [[caudate nucleus]] within the [[basal ganglia]].

> [!warning] Diagram Alert
> coronal section of the brain showing severe atrophy of the caudate nucleus and subsequent compensatory ventricular dilation characteristic of Huntington disease

### Clinical Features
The average age at clinical presentation is typically around **40 years**. The disease progressively worsens and presents with a classic triad:
1.  **[[Chorea]]:** Involuntary, unpredictable, and irregular jerky movements.
2.  **Dementia:** Progressive loss of cognitive function and memory.
3.  **Depression:** Severe mood disturbances and psychiatric symptoms.

### Mnemonic
To easily remember the key features of Huntington disease, remember the sequence **CAG**:
*   **C** – **C**audate nucleus atrophy / **C**horea / **C**hromosome 4
*   **A** – **A**utosomal dominant / **A**nticipation 
*   **G** – **G**ABAergic neuron degeneration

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
