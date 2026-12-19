---
status: pending
tags: []
  [
    MolecularDiagnostics,
    PCR,
    BlottingTechniques,
    MicrobialTyping,
    Genetics,
    PFGE,
  ]
subject: Microbiology
topic: Microbial Genetics
up: 79
---

# Molecular Diagnostic Techniques

### Nucleic Acid Amplification Techniques (NAATs)

**[[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] (PCR)**
PCR is a highly sensitive molecular technology used to amplify a single or few copies of a piece of [[DNA]] to generate millions of copies. It is a cornerstone of modern molecular biology and `microbial genetics`.

- **Principle and Steps:**
  - **Step 1: Denaturation** (94-95Â°C): Heating breaks the hydrogen bonds, separating `double-stranded DNA into `single-stranded DNA.
  - **Step 2: Annealing** (50-65Â°C): Cooling allows specific `oligonucleotide primers to bind to complementary sequences on the target `DNA strand.
  - **Step 3: Extension** (72Â°C): A heat-stable enzyme, `Taq polymerase, synthesizes a new `DNA strand`by adding`deoxynucleotides.

_Mnemonic for PCR Steps:_ **D**octors **A**lways **E**xamine

- **D**enaturation
- **A**nnealing
- **E**xtension

> [!warning] Diagram Alert
> flowchart showing the 3 continuous steps of a polymerase chain reaction cycle with corresponding temperatures

**Variants of PCR:**

- **Nested PCR**: Involves two successive rounds of amplification using two different sets of `primers. The second set targets a sequence within the product of the first round, drastically improving sensitivity and specificity.
- **Multiplex PCR**: Uses multiple primer sets in a single reaction tube. This syndromic approach allows simultaneous detection of multiple `pathogens (e.g., screening [[cerebrospinal fluid]] simultaneously for `Streptococcus pneumoniae, [[Neisseria meningitidis]], and [[Haemophilus influenzae]]).
- **Reverse Transcriptase PCR (RT-PCR)**: Utilizes the enzyme [[reverse transcriptase]] to convert `RNA into `complementary DNA (`cDNA), which is then amplified. It is crucial for detecting `RNA viruses like [[Human Immunodeficiency Virus]] and [[Influenza virus]].
- **Real-time PCR (qPCR)**: Amplifies and simultaneously quantifies the target [[Nucleic Acids|nucleic acid]] in real-time. It uses `fluorescent probes (such as [[TaqMan probes]] or `molecular beacons) and does not require post-amplification gel analysis.

---

### Nucleic Acid Probes and Hybridization

This technique relies on the ability of `single-stranded nucleic acids to bind to their complementary sequences.

- A labeled oligonucleotide probe (tagged with a `radioisotope or `fluorochrome) is introduced to a clinical sample.
- If the target pathogen DNA or `pathogen RNA is present, the probe hybridizes (binds) to it, emitting a detectable signal.
- It is particularly useful for identifying organisms that are slow-growing or impossible to culture.

---

### Blotting Techniques

A blot is a method for transferring nucleic acids or [[Protein|proteins]] from a gel onto a solid carrier medium (like a `nitrocellulose membrane or `nylon membrane), followed by specific detection.

| Blotting Technique              | Target Molecule | Detection Method              | Clinical Application Example                                         |
| :------------------------------ | :-------------- | :---------------------------- | :------------------------------------------------------------------- |
| **Southern Blot**               | `DNA`           | `Radiolabeled DNA probes      | Detecting specific `genetic mutations or `plasmid profiles           |
| **Northern Blot**               | `RNA`           | `Nucleic acid probes`         | Measuring `gene expression / [[Transcription\|messenger RNA]] levels |
| **[[HIV  AIDS\|Western Blot]]** | `Proteins`      | Enzyme-labeled antibodies | Confirmatory testing for [[Lyme disease]] or HIV antibodies      |

_Mnemonic to remember Blot targets:_ **SNoW DRoP**

- **S**outhern = **D**NA
- **N**orthern = **R**NA
- **o** = **o** _(ignore)_
- **W**estern = **P**rotein

---

### Genotypic Microbial Typing Methods

Typing methods are employed to characterize an organism beyond the species level, primarily to determine genetic relatedness during outbreaks and `epidemiological investigations.

**Pulse Field Gel Electrophoresis (PFGE)**

- Considered the gold standard for epidemiological typing of `bacterial pathogens.
- **Procedure**: Bacterial cells are immobilized in `agarose blocks (plug molds) to protect the `chromosomal DNA from mechanical shearing. The cells are lysed, and the `DNA`is digested with[[Restriction Endonuclease#Restriction Endonucleases|restriction endonucleases]].
- Large `DNA fragments are then separated by periodically altering the direction of the electrical field on the gel, creating distinct banding patterns.

**Plasmid Profile Analysis**

- Involves extracting `plasmids (extrachromosomal `genetic elements) from bacterial isolates and separating them on an `agarose gel based on molecular weight.
- Useful in tracking the spread of antibiotic resistance plasmids during `nosocomial outbreaks.

**Ribotyping**

- A specific form of `Restriction Fragment Length Polymorphism (RFLP) analysis.
- Focuses on the `chromosomal DNA` that codes for [[Transcription|ribosomal RNA]] (`rRNA).

---

### Microarrays and Sequencing-based Methods

**[[Molecular Diagnostics and Cytogenetics of Cancers#DNA Microarrays|DNA Microarrays]]**

- Utilize an array of thousands of microscopic spots containing specific `oligonucleotide probes.
- Can simultaneously analyze thousands of `gene products, quickly detecting multiple `antibiotic resistance determinants (e.g., `mecA gene) or [[Bacillus Anthracis#Virulence Factors|virulence factors]] in a single assay.

**DNA Sequencing**

- **Single Nucleotide Polymorphism (SNP) Analysis**: Detects single base-pair variations in the genome to track micro-evolutionary changes in `microbial strains.
- **Multilocus Sequence Typing (MLST)**: Sequences internal fragments of multiple (usually 7) `housekeeping genes to characterize isolates.
- **Whole Genome Sequencing (WGS)**: Provides the complete `nucleotide sequence of a pathogen's genome, offering the highest possible resolution for [[strain identification]] and `phylogenetic analysis.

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
