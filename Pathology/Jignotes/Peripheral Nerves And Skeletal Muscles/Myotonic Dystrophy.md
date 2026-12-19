---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1011
---

# Myotonic Dystrophy

### Overview and Inheritance

Myotonic dystrophy (also referred to as dystrophia myotonica) is one of the six major forms of [[muscular dystrophy]]. It is an inherited neuromuscular disease characterized by progressive unremitting muscular weakness that typically manifests in childhood or early adulthood. 

*   **Mode of Inheritance:** The disease follows an autosomal dominant inheritance pattern, meaning a single defective copy of the gene is sufficient to cause the disorder. 
*   **Family History:** A positive family history of neuromuscular disease is frequently elicited from patients during clinical evaluation.

### Molecular Genetics and Pathogenesis

The fundamental genetic defect in Myotonic dystrophy is a trinucleotide repeat mutation. 

*   **Affected Gene:** The mutation occurs in the DMPK gene, which encodes the Myotonic dystrophy protein kinase.
*   **Chromosomal Locus:** The gene is located on Chromosome 19q13.3.
*   **Repeat Sequence:** The specific trinucleotide expansion involves a CTG repeat.

**Table: CTG Repeat Lengths in the DMPK Gene**

| Genetic Status | Number of CTG Repeats |
| :--- | :--- |
| **Normal** | 5 – 37 |
| **Premutation** | 34 – 80 |
| **Full Mutation** | > 100 |

*Mnemonic:*
To easily remember the trinucleotide repeat sequence for Myotonic Dystrophy, think: "**C**an't **T**erminate **G**rasp" (which clinically mirrors the prolonged muscle contractions/myotonia seen in these patients) ➔ **CTG repeat**.

#### Genetic Anticipation
A defining genetic characteristic of [[Genetic Disorders#Trinucleotide Repeat Mutations|trinucleotide repeat mutations]] like this one is the phenomenon of genetic anticipation. As the gene is passed down from generation to generation, the number of CTG repeats can exponentially increase (dynamic expansion). This exponential increase in the number of repeats correlates with an increased disease severity and an earlier age of onset in successive generations.

> [!warning] Diagram Alert
> A flowchart demonstrating the expansion of CTG repeats in the DMPK gene across successive generations, illustrating the concept of genetic anticipation alongside the progressive destruction of muscle fibres.

### Morphologic Features

The histopathological hallmarks of Myotonic dystrophy share common features with other forms of muscular dystrophy. Microscopic examination of affected skeletal muscle typically reveals:
*   Muscle fibre necrosis (destruction of individual muscle cells).
*   Concurrent regenerative activity as the tissue attempts to repair the damage.
*   Eventual replacement of the functional muscle parenchyma by interstitial fibrosis and adipose tissue (fatty infiltration) as the disease progresses.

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
