---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 743
---

# Reverse Transcriptase

Reverse transcriptase is an RNA-dependent DNA polymerase that synthesizes a deoxyribonucleic acid ([[DNA]]) strand using a [[ribonucleic acid]] (RNA) template. The discovery of this enzyme modified the traditional concept of the central dogma of molecular biology, demonstrating that genetic information can flow from RNA back to DNA. 

#### Catalytic Activities
Reverse transcriptase is a versatile enzyme that possesses three distinct catalytic activities occurring at separate active sites on the protein:
1. **RNA-dependent DNA synthesis**: Synthesizes a complementary DNA strand from an RNA template.
2. **RNA degradation**: Possesses RNase H activity, which specifically degrades the RNA strand within an RNA-DNA hybrid intermediate.
3. **DNA-dependent DNA synthesis**: Uses the newly synthesized single-stranded DNA as a template to form a double-stranded DNA molecule (proviral DNA).

*Requirements:* To initiate DNA synthesis, reverse transcriptase requires a primer (often a cellular [[tRNA]] captured during a previous viral infection) and contains zinc (Zn2+) as an essential cofactor.

> [!warning] Diagram Alert
> flowchart showing reverse transcription from single stranded rna to double stranded proviral dna highlighting the three enzymatic steps

#### Role in Viral Pathogenesis
*   **Retroviruses**: These are a subgroup of RNA viruses whose genomes are composed of RNA but replicate through a DNA intermediate. Examples include the [[human immunodeficiency virus]] ([[HIV  AIDS|HIV]]), which causes [[acquired immunodeficiency syndrome]] ([[AIDS]]), and various oncogenic viruses like the Rous sarcoma virus.
*   Once inside the host cell, the viral reverse transcriptase converts the viral RNA genome into proviral DNA. This proviral DNA is then integrated into the host cell's genome, allowing the virus to commandeer the host's cellular machinery for the expression of viral genes.

#### [[Telomerase]]: A Specialized Cellular Enzyme
*   **Telomerase** (or telomere terminal transferase) is a specialized reverse transcriptase responsible for maintaining the length of [[Telomere|telomeres]] at the ends of linear eukaryotic chromosomes.
*   Unlike viral reverse transcriptases, telomerase is a ribonucleoprotein that carries its own intrinsic RNA template. It uses this built-in RNA sequence to synthesize and add tandem repeats of deoxynucleotides (e.g., TTAGGG in humans) to the 3'-end of the chromosome, thereby preventing the loss of genetic material during cellular replication.

#### Clinical Pharmacology and Therapeutics
Because reverse transcriptase is unique to retroviruses and distinct from host cell polymerases, it is a prime target for antiviral chemotherapy.
*   **[[Nucleoside Reverse Transcriptase Inhibitors]] (NRTIs)**: Drugs like [[Zidovudine]] (AZT) and [[Didanosine]] inhibit reverse transcriptase to halt HIV multiplication. 
*   **Mechanism of AZT**: AZT is a synthetic analog of deoxythymidine that contains an azido group at the 3'-position of the sugar. Host cellular kinases phosphorylate AZT to its triphosphate form. The viral reverse transcriptase mistakenly incorporates it into the growing DNA chain. Because AZT lacks a 3'-hydroxyl group, the addition of subsequent nucleotides is blocked, resulting in chain termination.

#### Biotechnological Applications
Reverse transcriptase is a cornerstone enzyme in [[recombinant DNA technology]] and [[molecular diagnostics]].
*   **Synthesis of Complementary DNA (cDNA)**: In vitro, the enzyme is used to synthesize cDNA from isolated cellular [[Transcription|messenger RNA]] (mRNA). An oligo-dT primer is typically hybridized to the 3'-poly-A tail of the mRNA to initiate synthesis. This allows researchers to create cDNA libraries that contain only the continuous coding sequences ([[exons]]) of genes, omitting the non-coding [[introns]].
*   **Reverse-Transcriptase Polymerase Chain Reaction ([[Dengue|RT-PCR]])**: Combines cDNA synthesis with [[PCR]] amplification. It is highly sensitive and used to analyze expressed mRNA sequences, detect gene expression levels, and diagnose RNA viruses (e.g., HIV, [[Hepatitis C]]) from clinical samples.

#### Comparison of Key Polymerases

| Enzyme | Template | Product | Primary Function/Significance |
| :--- | :--- | :--- | :--- |
| **DNA-dependent DNA polymerase** | DNA | DNA | [[DNA replication]] and DNA repair |
| **DNA-dependent RNA polymerase** | DNA | RNA | Transcription (synthesis of mRNA, tRNA, rRNA) |
| **RNA-dependent DNA polymerase** | RNA | DNA | Reverse transcription (retroviral replication, cDNA synthesis) |
| **RNA-dependent RNA polymerase** | RNA | RNA | Replication of certain RNA viruses |

#### Mnemonic for Reverse Transcriptase Activities
To remember the three sequential actions of reverse transcriptase, remember that it is a **RAD** enzyme:
*   **R** - **R**NA-dependent DNA synthesis (makes the first DNA strand)
*   **A** - **A**ssociated RNase H activity (degrades the original RNA template)
*   **D** - **D**NA-dependent DNA synthesis (makes the second DNA strand)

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
