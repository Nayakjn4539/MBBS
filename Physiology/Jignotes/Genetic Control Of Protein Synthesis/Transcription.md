---
status: pending
tags: []
subject: Physiology
topic: Genetic Control Of Protein Synthesis
up: 30
---

# Transcription

### Transcription: Transfer of DNA Code to RNA

Transcription is the fundamental process by which the genetic information stored in the [[DNA]] is transferred to RNA. Because DNA is strictly localized within the cell nucleus, and protein synthesis occurs in the [[cytoplasm]], an intermediary molecule is required to carry the genetic code. This intermediary is [[Transcription|messenger RNA]] (mRNA). 

> [!warning] Diagram Alert
> Process of transcription showing the unwinding of the DNA double helix, the binding of RNA polymerase, and the synthesis of the single-stranded RNA molecule

#### Structural Organization of the Gene Unit
Before transcription begins, it is important to understand the functional organization of a gene unit. Each gene is organized into distinct components:

*   **Regulatory DNA Sequences**: Ensure the gene is transcribed at the correct time and in the proper cell type.
    *   **Promoter**: A recognition site for [[Inhibitors of RNA Synthesis|RNA polymerase]] located near the transcription start site. It classically contains a Thymine-Adenine-Thymine-Adenine sequence known as the **TATA box**.
    *   **Operator**: Separates the promoter from the coding regions. It must be free of attached molecules for transcription to proceed. 
    *   **Repressor Region**: Located ahead of the promoter (5' region); codes for a repressor protein that can attach to the operator to prevent RNA polymerase from moving forward.
*   **Coding Sequences**:
    *   **[[Exons]]**: The active DNA coding sequences that are eventually translated into a specific polypeptide.
    *   **[[Introns]]**: Intervening non-coding DNA sequences that are transcribed but later removed.

#### Steps of Transcription
The process of transcription occurs under the influence of the enzyme **RNA polymerase** and involves several sequential steps:

1.  **Unwinding**: The two strands of the DNA double helix separate from each other over the specific area bearing the gene (cistron) to be copied.
2.  **Enzyme Binding**: RNA polymerase binds to the basal promoter region (specifically the TATA box) to initiate the process. 
3.  **Template Reading**: The unwound DNA strand whose bases are copied is called the **template strand**. 
4.  **Complementary Base Pairing**: RNA polymerase moves along the DNA strand, assembling a single strand of RNA by pulling complementary ribonucleotides from the nucleoplasm. 

| DNA Base in Template | Complementary RNA Base Added |
| :--- | :--- |
| Guanine (G) | Cytosine (C) |
| Cytosine (C) | Guanine (G) |
| Adenine (A) | Uracil (U) |
| Thymine (T) | Adenine (A) |

> **Mnemonic for DNA to RNA Base Pairing:**
> *â€œ**G**ood **C**ats, **A**lways **U**nderstand, **T**he **A**ssignmentâ€*
> **G** âž” **C**, **A** âž” **U**, **T** âž” **A**

#### Post-Transcriptional Modifications (RNA Processing)
The initial molecule transcribed is called the **pre-mRNA** (or primary RNA transcript). It contains both introns and exons and must undergo extensive maturation before it can be used for protein synthesis. This processing occurs entirely within the [[nucleus]]:

1.  **Capping**: A 7-methylguanosine triphosphate cap is added to the 5' end of the transcript. This cap is necessary for the proper binding of the mRNA to the ribosome during translation.
2.  **Tailing**: A poly(A) tail consisting of about 100 adenine bases is added to the untranslated 3' end. This structure helps maintain the stability of the mRNA molecule.
3.  **Splicing**: Complex units called spliceosomes (made of small RNAs and proteins) cut out the non-coding introns. The remaining coding exons are then spliced (joined) together. 

*Clinical Note on Splicing:* Because of differential/alternative splicing, the cell can eliminate different combinations of introns and exons, allowing more than one unique mRNAâ€”and therefore multiple different proteinsâ€”to be formed from a single [[Gene|gene]].

#### Final Outcome
Once the post-transcriptional modifications are complete, the fully processed, mature **messenger RNA** detaches from the DNA template and diffuses out of the nucleus through nuclear pores into the cytoplasm. There, it will attach to a ribosome to dictate the precise sequence of [[amino acids]] during the process of [[translation]].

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
