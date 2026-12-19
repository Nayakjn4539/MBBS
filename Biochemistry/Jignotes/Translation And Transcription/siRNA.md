---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 753
---

# siRNA

### Small interfering RNA (siRNA)

Small interfering RNA (also known as silencing RNA or siRNA) is a class of short, non-coding, double-stranded RNA molecules typically 21 to 25 nucleotides in length. It plays a fundamental role in the post-transcriptional regulation of gene expression through a highly specific mechanism known as RNA interference (RNAi). 

Unlike [[Micro-RNA|microRNA]] (miRNA), which is primarily derived from endogenous genomic transcripts, siRNA can be generated from endogenous sources or exogenous sources, such as replicating viral RNA genomes or synthetic therapeutic oligonucleotides.

#### Mechanism of Action: RNA Interference (RNAi)
The primary function of siRNA is to mediate the specific degradation of target [[Transcription|messenger RNA]] (mRNA), thereby preventing its translation into protein. This process of gene silencing or gene knockdown occurs through a well-defined sequence of intracellular events.

1. **Processing by Dicer:** Larger double-stranded RNA molecules are recognized in the cytoplasm by an [[DNA repair Mechanisms|endonuclease]] called Dicer. Dicer cleaves the long dsRNA into short, 21-23 nucleotide siRNA duplexes that typically have 2-nucleotide 3' overhangs.
2. **Loading into RISC:** The siRNA duplex interacts with a multi-protein cytoplasmic complex known as the RNA-induced silencing complex (RISC). 
3. **Strand Separation:** An RNA helicase unwinds the siRNA duplex. One strand (the passenger strand) is discarded, while the other strand (the guide strand or antisense strand) remains stably bound within the RISC. The central catalytic component of the RISC loaded with siRNA is the Argonaute protein (specifically Ago-2).
4. **Target Recognition:** The RISC uses the guide siRNA strand to search for complementary sequences on target mRNA transcripts. 
5. **mRNA Cleavage and Degradation:** siRNA typically forms a *perfect* complementary base pairing with its target mRNA sequence. This perfect hybridization triggers the endonuclease "slicer" activity of the Argonaute protein within RISC, which directly cleaves the target mRNA.
6. **Final Clearance:** The cleaved mRNA fragments are then degraded by cellular exonucleases, often within specialized cytoplasmic organelles called P-bodies.

> [!warning] Diagram Alert
> mechanism of rna interference showing exogenous double stranded rna being cleaved by dicer into short sirna duplexes followed by loading of the guide strand into the rna induced silencing complex and subsequent specific cleavage of the target mrna

#### Clinical and Therapeutic Applications
Because siRNA allows for the exquisite targeting and silencing of virtually any specific gene, it holds tremendous potential for therapeutic and diagnostic use:

* **Antiviral Therapy:** Synthetic siRNA has been successfully explored to inhibit viral replication by targeting viral transcripts. Promising targets have included the [[Human Immunodeficiency Virus]] ([[HIV  AIDS\|HIV]]), [[Hepatitis C|Hepatitis C virus]] (HCV), [[Influenza virus]], and the JC virus (which causes [[progressive multifocal leukoencephalopathy]]).
* **Oncology and Cancer Treatment:** siRNA therapies are being developed to "knock down" specific [[oncogenes]] involved in neoplastic transformation or cellular proliferation.
* **Pain Management:** Experimental administration of Dicer-substrate siRNA directed against specific G-protein-coupled receptors (e.g., NTS2 receptor) in the central nervous system has shown promise in reducing intractable chronic pain.
* **Targeted Delivery Chimeras:** Modern pharmacology utilizes aptamer-siRNA chimeras, where an aptamer recognizes a specific cell surface marker (like the gp120 protein on HIV-infected cells) to deliver the therapeutic siRNA directly into the affected cells.
* **Laboratory Research:** siRNA is the standard laboratory tool to perform gene knockdown experiments, allowing researchers to observe the phenotypic effect of silencing a specific gene without permanently modifying the organism's genome.

> **Mnemonic for RNA interference pathway:**
> **D**estroying **R**NA **S**tops **C**ancer!
> **D**icer → **R**ISC → **S**iRNA guiding → **C**leavage of mRNA

#### Comparison: siRNA vs. miRNA
While both are small non-coding RNAs involved in gene silencing, they differ in their origin and the precision of their target binding.

| Feature | Small interfering RNA (siRNA) | MicroRNA (miRNA) |
| :--- | :--- | :--- |
| **Primary Source** | Often exogenous (viruses, synthetic drugs) or large endogenous dsRNA | Endogenous genome (transcribed as `pri-miRNA`) |
| **Processing Enzymes** | Dicer | Drosha (nucleus) then Dicer (cytoplasm) |
| **Complementarity to Target** | Typically **perfect match** | Typically **imperfect match** (seed sequence binding) |
| **Argonaute Protein in RISC** | Ago-2 | Ago 1-4 |
| **Primary Mechanism of Action** | Direct cleavage and degradation of target mRNA | Translational arrest / repression and mRNA destabilization |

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
