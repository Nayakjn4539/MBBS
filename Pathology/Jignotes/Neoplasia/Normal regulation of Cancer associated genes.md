---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 211
---
# Normal regulation of Cancer associated genes

### Normal Regulation of Cancer-Associated Genes

Normal cell growth, differentiation, and survival are stringently regulated by a delicate balance of stimulatory and inhibitory signals. Genetic alterations (mutations) in these regulatory genes disrupt this balance, leading to the development of neoplasia. 

Four main classes of normal regulatory genes are the principal targets of genetic damage in cancer. 

**Mnemonic to remember the 4 main classes of cancer-associated genes:**
**T-PAD**
*   **T**umor suppressor genes
*   **P**roto-oncogenes
*   **A**poptosis-regulating genes
*   **D**NA repair genes

#### 1. Proto-oncogenes (Growth-Promoting Genes)
Proto-oncogenes are normal cellular genes whose protein products promote cell growth, proliferation, and differentiation. They encode proteins that function at various sequential steps of the cellular signaling cascade:
*   **Growth factors**: Small polypeptides normally synthesized by one cell type to act on a neighboring cell (paracrine action) to stimulate proliferation (e.g., Platelet-derived growth factor, Epidermal growth factor).
*   **Growth factor receptors**: Transmembrane proteins that bind specific extracellular growth factors and transmit mitogenic signals to the cell interior (e.g., EGFR, c-KIT, RET).
*   **Cytoplasmic signal transduction proteins**: These relay signals from activated receptors to the nucleus. The most important example is the **RAS protein** family, which acts as a molecular switch, toggling between an active (GTP-bound) and an inactive (GDP-bound) state. 
*   **Nuclear transcription factors**: Proteins that bind to DNA and regulate the transcription of target genes necessary for cell division. The **MYC gene** is a critical master transcriptional regulator that drives the expression of genes needed for rapid cell growth.
*   **Cell cycle regulatory proteins**: Orchestrate the progression of the cell through the various phases of the [[cell cycle]]. This relies heavily on the coordinated action of **Cyclins** and **Cyclin-dependent kinases (CDKs)**.

> [!warning] Diagram Alert
> Flowchart showing the normal signal transduction pathway starting from growth factor binding to a membrane receptor, passing through cytoplasmic signal transduction proteins like RAS, leading to the activation of nuclear transcription factors and cell cycle progression

#### 2. [[Tumor Suppressor Genes]] (Growth-Inhibiting Genes)
These genes act as the normal "brakes" of the cell, preventing uncontrolled proliferation. They generally behave in a recessive manner, meaning both alleles usually must be inactivated (**[[Tumor Suppressor Genes#Knudson's Two-Hit Hypothesis|Knudson's two-hit hypothesis]]**) for malignant transformation to occur. They are broadly divided into two regulatory networks:
*   **Governors of Proliferation**: Genes that directly control cell cycle progression. The prototype is the **Retinoblastoma gene (RB)**, which regulates the G1/S cell cycle transition. In its active, hypophosphorylated state, the RB protein firmly binds to the **E2F transcription factor**, preventing it from transcribing genes needed for cell replication.
*   **Guardians of the Genome**: Genes that sense genomic damage. The most crucial regulator here is **TP53**, which encodes the **[[p53 protein]]**. When normal cells experience DNA damage or cellular stress, p53 halts the cell cycle to allow time for DNA repair. If the damage is irreparable, p53 induces programmed cell death ([[apoptosis]]).

#### 3. Apoptosis-regulating genes
Normal cell survival depends on a strict balance between life and death signals. Programmed cell death (**apoptosis**) eliminates cells that are damaged, superfluous, or mutated without eliciting an inflammatory reaction.
*   **Anti-apoptotic genes**: Promote cell survival by keeping the mitochondrial membrane intact (e.g., **BCL2 gene**).
*   **Pro-apoptotic genes**: Induce cell death when irreparable damage is sensed by creating pores in the mitochondrial membrane, allowing [[cytochrome c]] to leak out and activate caspases (e.g., **BAX gene**, **BAK gene**).
In neoplastic cells, this balance is often tipped toward survival by upregulating anti-apoptotic proteins or downregulating pro-apoptotic proteins.

#### 4. DNA Repair Genes
These genes do not directly affect cell proliferation or apoptosis but are responsible for recognizing and repairing non-lethal genetic damage occurring during mitosis or due to environmental exposures (like radiation or chemicals).
*   Normally, minor DNA damage is instantly detected and repaired, maintaining the structural integrity of the genome.
*   Loss of function in these regulatory genes leads to a **mutator phenotype** or massive genomic instability, causing the cell to acquire subsequent driver mutations at a highly accelerated rate (e.g., **BRCA1**, **BRCA2**, **Mismatch repair genes**).

### Additional Epigenetic and Cellular Regulatory Mechanisms

*   **Epigenetic modifications**: Normal gene expression is also tightly controlled by reversible epigenetic changes, including **DNA methylation** (which typically silences gene expression) and **[[Noncoding DNA and Histone Organization#Histone Modifications|histone modifications]]**. These mechanisms dictate the exact differentiation state of normal cells. Cancer cells often exploit these normal regulatory tools to silence tumor suppressor genes.
*   **MicroRNAs (miRNAs)**: These are small, non-coding RNA molecules that regulate gene expression post-transcriptionally. They normally function to inhibit the translation or promote the degradation of target messenger RNAs. Alterations in specific miRNAs (termed **oncomiRs**) can disrupt the normal regulation of cell proliferation and survival.
*   **[[Telomerase]] Regulation**: Normal somatic cells undergo progressive shortening of their **[[Telomere|telomeres]]** with each cell division, acting as a natural biological clock. Eventually, telomere shortening leads to cellular senescence (the **Hayflick limit**). Normal somatic cells lack significant **telomerase** activity, while stem cells and cancer cells reactivate this enzyme to achieve limitless replicative potential and immortality.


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
