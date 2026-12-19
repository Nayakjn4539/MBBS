---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1062
---

# Kennedy Disease (Spinobulbar Muscular Atrophy)

**Overview and Genetics**
Kennedy disease, formally known as Spinobulbar muscular atrophy, is a genetic neurodegenerative disorder affecting the Central Nervous System and musculoskeletal system. 

*   **Mutated Gene:** Androgen receptor (AR) gene.
*   **Chromosomal Locus:** Xq12.
*   **Mutation Type:** Trinucleotide-repeat mutation.
*   **Specific Sequence:** Amplification of the CAG repeat sequence.
*   **Location of Expansion:** The mutation specifically affects the **coding regions** of the gene.

**Pathogenesis of Trinucleotide-Repeat Mutations**
*   **Nucleotide Composition:** The genetic anomaly belongs to a special category of mutations characterized by the amplification of a three-nucleotide sequence. Almost all sequences affected by these expansions share the nucleotides guanine (G) and cytosine (C).
*   **Dynamic Nature:** A major distinguishing feature of trinucleotide-repeat mutations is that they are *dynamic*. This means that the degree of repeat amplification can increase and become more severe during gametogenesis when passed to the next generation.
*   **Disease Mechanism:** Pathologic amplification of trinucleotide repeats predominantly produces neurodegenerative disorders. Because the CAG repeat expansion affects the coding region of the Androgen receptor, it typically behaves as a gain-of-function mutation, analogous to the mutated Huntingtin protein seen in [[Huntington's Disease|Huntington disease]].

> [!warning] Diagram Alert
> Flowchart demonstrating the dynamic expansion of CAG repeats in the Androgen receptor gene during gametogenesis, leading to toxic gain-of-function in Spinobulbar muscular atrophy

**Diagnostic Repeat Thresholds**
The severity and presence of the disease are directly tied to the number of CAG repeat copies present in the Androgen receptor gene. 

| Clinical State | Number of CAG Repeats |
| :--- | :--- |
| **Normal / Unaffected** | 5 – 34 repeats |
| **Full Mutation / Disease State** | 37 – 70 repeats |

> **Mnemonic:** 
> To easily remember the genetics of Kennedy disease:
> **"Kennedy ARmors his CAGe on route Xq12"**
> *   **AR**mors = **AR** gene (Androgen receptor)
> *   **CAG**e = **CAG** trinucleotide repeat
> *   **Xq12** = Chromosomal locus Xq12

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
