---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 504
---
# Spermine

### Spermine and Polyamine Biosynthesis

Spermine is a ubiquitous, biologically active polyamine found in mammalian and bacterial cells. Along with [[spermidine]] and [[putrescine]], it plays a critical role in cellular proliferation, cell growth, and DNA packaging. It is synthesized from the amino acids ornithine (a precursor of [[arginine]]) and [[methionine]] (in the form of [[S-adenosylmethionine]]).

#### Key Precursors for Spermine Synthesis
*   **Ornithine**: Undergoes decarboxylation to form the polyamine backbone.
*   **S-adenosylmethionine (SAM)**: Serves as the donor of the propylamine group required for the sequential formation of spermidine and spermine.

> [!warning] Diagram Alert
> Flowchart illustrating the biosynthetic pathway of polyamines starting from Ornithine and S-adenosylmethionine, sequentially forming Putrescine, Spermidine, and Spermine

---

### Biosynthetic Pathway of Spermine

The formation of spermine occurs in a stepwise, enzyme-catalyzed pathway in the cytosol:

1.  **Formation of Putrescine (Rate-Limiting Step):**
    *   Ornithine undergoes alpha-decarboxylation to form the diamine putrescine.
    *   **Enzyme:** Ornithine decarboxylase (ODC).
    *   **Coenzyme:** Pyridoxal phosphate (PLP).
2.  **Preparation of the Propylamine Donor:**
    *   S-adenosylmethionine (SAM) is decarboxylated to form **decarboxylated SAM** (which acts as a propylamine group donor).
    *   **Enzyme:** SAM decarboxylase (also a PLP-requiring enzyme).
3.  **Synthesis of Spermidine:**
    *   A propylamine group from decarboxylated SAM is transferred to putrescine to form the triamine spermidine.
    *   **Enzyme:** Spermidine synthase (Propylaminotransferase I). 
    *   *Note:* MTA (Methylthioadenosine) is released as a byproduct.
4.  **Synthesis of Spermine:**
    *   A second propylamine group from another molecule of decarboxylated SAM is transferred to spermidine to form the tetraamine spermine.
    *   **Enzyme:** Spermine synthase (Propylaminotransferase II).
    *   *Note:* Another molecule of MTA is released.

#### Summary of Enzymes and Coenzymes in Polyamine Synthesis

| Substrate | Enzyme | Coenzyme / Donor | Product |
| :--- | :--- | :--- | :--- |
| Ornithine | **Ornithine decarboxylase** (Rate-limiting) | Pyridoxal phosphate | Putrescine + CO2 |
| S-adenosylmethionine | **SAM decarboxylase** | Pyridoxal phosphate | Decarboxylated SAM + CO2 |
| Putrescine | **Spermidine synthase** | Decarboxylated SAM | Spermidine + Methylthioadenosine |
| Spermidine | **Spermine synthase** | Decarboxylated SAM | **Spermine** + Methylthioadenosine |

---

### Biological Functions of Polyamines (Spermine & Spermidine)

*   **DNA packaging and Stabilization:** Because polyamines are highly cationic (positively charged) at physiological pH, they interact strongly with the polyanionic (negatively charged) phosphate backbone of [[DNA]] and RNA, stabilizing their structures.
*   **Gene Expression and Protein Synthesis:** Required for normal cell growth, cell division, and the synthesis of nucleic acids and proteins.
*   **Ion Channel Regulation:** Polyamines modulate the activity of certain ion channels (e.g., NMDA receptors, inward-rectifier potassium channels).

---

### Clinical and Pharmacological Correlates

*   **Target for Anti-Tumor Therapy:** Because cancer cells and rapidly dividing cells have a high demand for polyamines to sustain proliferation, the polyamine synthesis pathway is a prime pharmacological target.
*   **Eflornithine (DFMO / Alpha-difluoromethylornithine):**
    *   **Mechanism:** It is a powerful, irreversible suicide inhibitor of **ornithine decarboxylase**.
    *   **Clinical Use 1:** Used systemically as an antiprotozoal drug (e.g., in the treatment of African sleeping sickness caused by *Trypanosoma brucei*).
    *   **Clinical Use 2:** Used topically as a hair growth retardant, particularly effective in postmenopausal women with facial hirsutism, because hair follicles require active polyamine synthesis for rapid cell division. 

> **Mnemonic for Polyamine Synthesis Sequence:**
> **O**nly **P**owerful **S**tudents **S**ucceed!
> *   **O**rnithine
> *   **P**utrescine
> *   **S**permidine
> *   **S**permine


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
