---
status: pending
tags: []
subject: Physiology
topic: Cell Function
up: 34
---

### Control of Gene Expression and Biochemical Activity

#### Overview of Gene Expression
[[Control of gene expression and biochemical activity|Gene expression]] refers to the entire process starting from the [[transcription]] of the [[genetic code]] in the nucleus to the [[translation]] of the RNA code and the subsequent formation of proteins in the cell cytoplasm. The human body contains approximately 20,000 to 25,000 different genes, but through alternative processing, cells can produce over 100,000 different proteins. 

Regulation of gene expression provides organisms with the ability to adapt to environmental changes and allows for cellular differentiation; for example, it ensures that a cardiac myocyte and a renal tubular cell perform their specialized functions despite possessing the exact same [[DNA]].

#### Mechanisms of Genetic Regulation
Cellular regulation occurs at multiple levels along the pathway of protein synthesis.

##### 1. Transcriptional Control
The most fundamental level of regulation determines whether a gene is transcribed into RNA.
*   **The Promoter Region:** Transcription is strictly controlled by regulatory elements located in the promoter of a gene.
*   **Basal Promoter:** In eukaryotes, this region includes a highly conserved sequence of bases (TATAAA) known as the TATA box. It serves as the binding site for the TATA-binding protein and the transcription factor IID complex. 
*   **Transcription Initiation:** Transcription factor IIB and the enzyme RNA polymerase 2 must bind to the basal promoter before transcription of DNA into messenger RNA (mRNA) can begin.
*   **Upstream Promoters & Regulatory Elements:** Located further upstream from the transcription start site, these regions contain binding sites for positive or negative [[Cellular Activation#Transcription Factors|transcription factors]] that can upregulate or repress transcription. Other regulatory elements include enhancers and silencers that fine-tune expression levels.

> [!warning] Diagram Alert
> Flowchart showing the components of a eukaryotic gene including the TATA box, proximal promoter elements, enhancers, insulators, and the binding of RNA polymerase 2

##### 2. Post-Transcriptional Control & RNA Processing
Once DNA is transcribed into pre-mRNA, the transcript must be modified before it can be translated.
*   **Capping and Tailing:** The RNA transcript receives a 7-methylguanosine triphosphate cap at the 5â€² end and a poly(A) tail at the 3â€² end to maintain the stability of the mRNA.
*   **Splicing:** Non-coding segments called [[introns]] are excised, and the coding segments called [[exons]] are spliced together to form the mature mRNA.
*   **MicroRNA (miRNA) Regulation:** Small RNA molecules negatively regulate gene expression at the post-transcriptional level. 
    *   Primary miRNA (pri-miRNA) is processed in the nucleus into pre-miRNA and transported to the cytoplasm.
    *   The enzyme dicer further processes it to assemble the RNA-induced silencing complex (RISC).
    *   The RISC-miRNA complex binds to complementary regions of the mRNA, directly repressing translation or promoting mRNA degradation.

##### 3. Translational Control
The mature mRNA interacts with [[ribosomes]] and transfer RNA ([[tRNA]]) in the cytoplasm to form a polypeptide chain. Specific codons on the mRNA match with the anti-codons on the tRNA to ensure the correct sequence of [[amino acids]]. 

#### Control of Intracellular Function by Enzyme Regulation
While genetic regulation controls the *amount* of proteins (enzymes) synthesized, cells also require immediate, minute-to-minute control over their biochemical activities.
*   **Direct Enzyme Regulation:** Cell activities are heavily modulated by intracellular inhibitors or activators that act directly on specific intracellular enzymes.
*   **Metabolic Control:** These highly responsive biochemical control systems are especially important for regulating the intracellular concentrations of amino acids, amino acid derivatives, and intermediate substrates/products of [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|carbohydrate metabolism]], [[Metabolic Profile of Adipose Tissue#Lipid Metabolism|lipid metabolism]], and [[Metabolic Changes During Lactation#Protein Metabolism|protein metabolism]].

---

#### High-Yield Comparison of Cellular Control Mechanisms

| Feature | Genetic Regulation | Biochemical (Enzyme) Regulation |
| :--- | :--- | :--- |
| **Primary Target** | DNA transcription, mRNA processing, and translation | Pre-existing intracellular enzymes |
| **Speed of Action** | Slow (hours to days to synthesize new proteins) | Extremely rapid (seconds to minutes) |
| **Mechanism** | Transcription factors, promoter binding, RISC-miRNA complex | Allosteric activation, intracellular inhibitors, phosphorylation |
| **Purpose** | Cell differentiation, long-term adaptation, growth | Immediate homeostatic maintenance, metabolic pathway shifts |

---

**Mnemonic for the flow of Genetic Regulation:**
**T**om **P**refers **T**o **E**at!
*   **T**ranscription (DNA to pre-mRNA via RNA polymerase 2)
*   **P**rocessing (Capping, tailing, and splicing of introns)
*   **T**ranslation (mRNA to protein at the ribosomes)
*   **E**nzyme Regulation (Direct activation/inhibition of the final protein)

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
