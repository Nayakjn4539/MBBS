---
status: pending
tags: []
subject: Microbiology
topic: Culture And Bacteria
up: 62
---

# Molecular method for identification of Bacteria

### Molecular Identification and Amplification Techniques

Molecular methods, primarily Nucleic acid amplification techniques (NAATs), have revolutionized diagnostic microbiology by providing rapid, highly sensitive, and specific identification of bacteria, bypassing the need for prolonged conventional culture.

#### [[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] (PCR)
[[PCR]] is an in vitro technique used to amplify a single or few copies of a specific segment of [[DNA]] into millions of copies. 

**Steps of PCR:**
1.  **Denaturation (95°C):** Double-stranded DNA is heated to separate it into two single strands.
2.  **Annealing (55°C):** Temperature is lowered to allow specific oligonucleotide primers to bind (anneal) to the target complementary sequences.
3.  **Extension (72°C):** Taq polymerase synthesizes a new DNA strand by adding nucleotides.

*Mnemonic to remember PCR steps:* **D**octors **A**lways **E**xamine 
*   **D**enaturation
*   **A**nnealing
*   **E**xtension

> [!warning] Diagram Alert
> Flowchart demonstrating the 3 thermocycling steps of PCR including temperatures and DNA strand status

**Modifications of PCR:**
*   **Multiplex PCR:** Uses multiple primer sets in a single reaction tube to detect several different organisms simultaneously. *Clinical Application:* Syndromic approach for identifying the etiology of pyogenic meningitis (simultaneously targeting pneumococcus, meningococcus, and *H. influenzae*).
*   **Real-time PCR (qPCR):** Amplifies and simultaneously quantifies the targeted DNA molecule on a real-time basis using fluorescence resonance energy transfer (FRET) probes or TaqMan probes. 
*   **Reverse Transcriptase PCR (RT-PCR):** Used to detect and quantify RNA by first transcribing it into complementary DNA (cDNA).
*   **Automated Real-time PCR:** Systems like[[National Tuberculosis Elimination Program|CBNAAT]]] (Cartridge Based Nucleic Acid Amplification Test) or TruNAT provide rapid detection and are heavily utilized in diagnosing tuberculosis.

#### Other Nucleic Acid Amplification Techniques (NAATs)
Apart from traditional PCR, several other amplification formats are utilized in clinical microbiology:
*   **Ligase chain reaction (LCR)**
*   **Transcription-mediated amplification (TMA)**
*   **Nucleic acid sequence-based amplification (NASBA)**
*   **Strand displacement amplification (SDA)**

---

### Nucleic Acid Hybridization and Probes

This approach detects specific nucleic acid sequences directly in a clinical sample or after amplification without necessarily relying on PCR.

*   **DNA probes:** These are radiolabeled or chromogenically labeled single-stranded DNA sequences designed to hybridize with unique, complementary sequences on the microbial DNA or [[Transcription|ribosomal RNA]]. 
*   **Southern blotting:** Extracted DNA is digested by [[Restriction Endonuclease#Restriction Endonucleases|restriction endonucleases]], separated via gel electrophoresis, denatured into single strands, and transferred to a nitrocellulose membrane. A labeled nucleic acid probe is then used to hybridize and identify specific restriction fragments.

---

### Genotypic Classification and [[Microbial Typing]]

Genotypic methods are highly discriminatory tools utilized by hospital epidemiologists to trace the source of outbreaks, evaluate transmission routes, and determine strain relatedness. 

| Technique | Principle | Clinical & Epidemiological Use |
| :--- | :--- | :--- |
| **Plasmid Profile Analysis** | Extracts and separates plasmids (extrachromosomal DNA) based on size and molecular weight using agarose gel electrophoresis. | Investigating localized hospital outbreaks restricted in time and place. |
| **Pulsed-field gel electrophoresis (PFGE)** | Employs rare-cutting restriction enzymes to cleave the entire bacterial chromosome into large fragments, separated by alternating voltage gradients. | Highly discriminatory; considered a standard for outbreak tracking of large genomes. |
| **Restriction Fragment Length Polymorphism (RFLP)** | Amplifies specific targets (e.g., insertion sequences like *IS6110* in *M. tuberculosis*) followed by restriction enzyme digestion. | Differentiating strains of tuberculosis and standard bacterial subtyping. |
| **Ribotyping** | Southern blot analysis utilizing probes that target the highly conserved ribosomal RNA genes (16S and 23S). | Identifying evolutionary relationships and tracking epidemiological spread. |
| **16S rRNA Sequencing** | Analyzes the nucleotide sequence of the 16S rRNA gene, which is highly conserved among prokaryotes. | Gold standard for classifying unculturable, fastidious, or previously unidentified bacteria. |
| **Multiple-locus VNTR analysis (MLVA)** | Amplifies variable number tandem repeats (satellite DNA) using PCR to assess diversity in repeat unit sizes and copy numbers. | Subtyping highly monomorphic species like *Bacillus anthracis* and *Yersinia pestis*. |

---

### Advanced Molecular Technologies

#### [[Molecular Diagnostics and Cytogenetics of Cancers#DNA Microarrays|DNA Microarrays]]
A microarray consists of thousands of microscopic spots of immobilized DNA oligonucleotides (probes) placed on a solid surface. 
*   Extracted microbial DNA is amplified and fluorescently labeled, then washed over the microarray. 
*   Hybridization to specific probes causes fluorescence, allowing for the simultaneous detection and quantification of numerous specific pathogens.
*   It is uniquely powerful for detecting Single Nucleotide Polymorphisms (SNPs) and measuring changes in gene expression levels.

#### Molecular Antimicrobial Susceptibility Testing (AST)
Molecular methods bypass the time-consuming process of culture-based broth dilution by directly detecting specific antimicrobial resistance genes within hours. 

*   **mecA gene detection:** Uses PCR to rapidly confirm Methicillin-resistant Staphylococcus aureus (MRSA) directly from clinical isolates.
*   **rpoB gene detection:** Identifies mutations conferring Rifampicin resistance in *Mycobacterium tuberculosis*, frequently performed via automated GeneXpert/CBNAAT platforms.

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
