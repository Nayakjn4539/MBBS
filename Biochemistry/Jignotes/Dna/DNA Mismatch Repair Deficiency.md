---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 733
---

# DNA Mismatch Repair Deficiency

### Overview of DNA Mismatch Repair (MMR)
DNA Mismatch Repair (MMR) is a highly conserved cellular pathway responsible for correcting replication errors, such as mispaired bases (e.g., a C incorrectly paired with an A instead of a T) and short insertion/deletion loops that escape the initial proofreading by [[DNA polymerase]]. Maintaining the fidelity of the genomic DNA through MMR is critical for cellular survival and preventing the propagation of oncogenic mutations.

> [!warning] Diagram Alert
> Flowchart illustrating the steps of mismatch repair showing recognition of the mismatch, strand discrimination, excision by exonuclease, resynthesis by DNA polymerase, and sealing by DNA ligase

### Molecular Mechanism of DNA Mismatch Repair

#### 1. Prokaryotic Mismatch Repair (e.g., *E. coli*)
In prokaryotes, the mechanism heavily relies on DNA methylation to distinguish the original template strand from the newly synthesized strand.
*   **Strand Discrimination:** The parental DNA template is naturally methylated at the adenine residue of GATC sequences by Dam methylase. Immediately following [[DNA replication]], the newly synthesized strand remains temporarily unmethylated, creating a hemimethylated state.
*   **Recognition:** Specific scanning proteins, notably MutS and MutL, bind to the mismatched base pair and form a complex.
*   **Incision:** The MutH endonuclease binds to a nearby hemimethylated GATC site and creates a nick exclusively on the unmethylated (newly synthesized) strand.
*   **Excision:** An exonuclease (e.g., Exonuclease I or Exonuclease VII) digests the nicked strand, removing the segment containing the mismatch.
*   **Resynthesis and Ligation:** The resulting gap is filled with the correct complementary bases by DNA polymerase III and sealed by DNA ligase.

#### 2. Eukaryotic Mismatch Repair (Humans)
The human MMR system is functionally homologous to the prokaryotic system but is more complex and does not rely on methylation for strand discrimination.
*   **Homologous Proteins:** Humans utilize MutS homologs (MSH proteins) and MutL homologs (MLH and PMS proteins). 
    *   *MutS alpha* (a heterodimer of MSH2 and MSH6) recognizes base-base mismatches and short insertions/deletions.
    *   *MutL alpha* (a heterodimer of MLH1 and PMS2) is the primary complex required for the incision step.
*   **Strand Discrimination:** While human DNA is methylated at cytosine residues in CG sequences, MMR strand discrimination likely relies on transient single-strand breaks from unligated Okazaki fragments or interactions with PCNA (Proliferating Cell Nuclear Antigen).
*   **Resynthesis:** The large gap excised is resynthesized by DNA polymerase delta or DNA polymerase epsilon, requiring PCNA as a sliding clamp, and finally sealed by DNA ligase.

| Feature | Prokaryotes (*E. coli*) | Eukaryotes (Humans) |
| :--- | :--- | :--- |
| **Strand Discrimination** | Hemimethylation by Dam methylase | Nicks from Okazaki fragments, PCNA interaction |
| **Recognition Proteins** | MutS, MutL | MSH2, MSH6 (MutS homologs) |
| **Endonuclease** | MutH | MLH1, PMS2 (MutL homologs) |
| **Polymerase** | DNA polymerase III | DNA polymerase delta, DNA polymerase epsilon |

### Clinical Consequence: DNA Mismatch Repair Deficiency

Defective MMR pathways result in the rapid accumulation of mutations throughout the genome, presenting clinically as severe cancer susceptibility syndromes.

#### Hereditary Nonpolyposis Colorectal Cancer (HNPCC) / [[Lynch Syndrome|Lynch Syndrome]]
*   **Genetics:** Hereditary Nonpolyposis Colorectal Cancer (HNPCC), clinically known as Lynch syndrome, is an autosomal dominant disorder.
*   **Pathogenesis:** It is most commonly caused by germline mutations in the mismatch repair genes MLH1 and MSH2. Defective genes associated with MMR in this syndrome have been mapped to Chromosome 2.
*   **Clinical Presentation:** Patients have a markedly increased risk of developing colon cancer at an early age, as well as cancers of the endometrium, ovary, stomach, and other organs. 
*   **Molecular Hallmark:** A hallmark of Lynch syndrome is microsatellite instability (MSI), which refers to the expansion or contraction of short tandem repeats (microsatellites) due to the uncorrected slippage of DNA polymerase during replication.

> **Mnemonic to remember Mismatch Repair proteins and Lynch Syndrome:**
> **M**utant **S**trands **H**ave **M**ajor **L**oopholes **H**ere!
> *Stands for:* **MSH** and **MLH** (the key human genes mutated in HNPCC).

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
