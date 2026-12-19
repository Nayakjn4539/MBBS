---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 503
---
# Spermidine

### Overview of Spermidine and Polyamines
Spermidine is an essential biogenic polyamine found in nearly all living mammalian and bacterial cells. It plays a critical role in cellular proliferation and interacts extensively with nucleic acids. 
*   It is structurally and biosynthetically related to other major [[polyamines]] like [[putrescine]] and [[spermine]].
*   It is derived from the carbon skeleton of the amino acids ornithine and [[methionine]].

### Biosynthesis of Spermidine
> [!warning] Diagram Alert
> Flowchart showing the synthesis pathway from Ornithine and Methionine to Putrescine, Spermidine, and Spermine

The synthesis of spermidine involves a highly regulated, multi-step enzymatic pathway:
1.  **Formation of Putrescine:** The amino acid ornithine (an intermediate in the [[Urea Cycle|urea cycle]]) is decarboxylated by the enzyme ornithine decarboxylase (ODC). This reaction requires pyridoxal phosphate (PLP) as a coenzyme and produces putrescine. This is the *rate-limiting step* in polyamine synthesis.
2.  **Activation of Methionine:** [[S-adenosylmethionine]] (SAM) undergoes decarboxylation catalyzed by S-adenosylmethionine decarboxylase (which also requires PLP) to form decarboxylated SAM.
3.  **Synthesis of Spermidine:** The enzyme spermidine synthase acts as a transferase. It takes a propylamine group from decarboxylated SAM and transfers it to putrescine, yielding spermidine.
4.  **Conversion to Spermine:** In a subsequent homologous step, another propylamine group from a second molecule of decarboxylated SAM is transferred to spermidine by spermine synthase to form spermine.

### Key Enzymes and Cofactors in Polyamine Synthesis
| Enzyme | Substrate(s) | Product | Coenzyme/Cofactor |
| :--- | :--- | :--- | :--- |
| **Ornithine decarboxylase** | Ornithine | Putrescine | Pyridoxal phosphate (PLP) |
| **S-adenosylmethionine decarboxylase** | S-adenosylmethionine | Decarboxylated SAM | Pyridoxal phosphate (PLP) |
| **Spermidine synthase** | Putrescine + Decarboxylated SAM | Spermidine | None |
| **Spermine synthase** | Spermidine + Decarboxylated SAM | Spermine | None |

### Biological Functions of Spermidine
*   **Nucleic Acid Interactions:** Due to their polycationic nature at physiological pH, polyamines bind tightly to negatively charged phosphate backbones of DNA and RNA. Spermidine is heavily involved in DNA packaging, structural stabilization, and processing.
*   **Gene Expression:** It regulates fundamental biochemical processes including transcription, translation, and cellular growth.
*   **Cell Proliferation:** Because it is essential for cell division, its synthesis is highly upregulated in rapidly dividing and growing tissues.

### Clinical and Pharmacological Significance
*   **Target for Enzyme Inhibition:** Ornithine decarboxylase is one of the mammalian enzymes with the shortest half-life (about 10 to 30 minutes) and is tightly regulated. It is the specific target of the powerful irreversible suicide inhibitor alpha-difluoromethylornithine (DFMO or eflornithine).
*   **Oncology and Parasitology:** Because polyamines are indispensable for rapid cell division, inhibitors like DFMO have been utilized as potential anti-tumor agents and in the treatment of parasitic diseases such as [[Trypanosomiasis-African Sleeping Sickness|African sleeping sickness]].
*   **Dermatology:** As a topical application, DFMO is utilized as an effective hair growth retardant, specifically indicated to manage facial [[hirsutism]] (unwanted hair growth) in postmenopausal women.

### Mnemonic
To easily remember the sequential synthesis order of polyamines from Ornithine:
**"Ornithine Puts Spermidine in Spermine"**
*   **Ornithine** (Precursor)
*   **Put**rescine (First polyamine)
*   **Spermidine** (Second polyamine)
*   **Spermine** (Final polyamine)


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
