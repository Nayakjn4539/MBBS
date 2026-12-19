---
status: pending
tags: []
subject: Microbiology
topic: Microbial Genetics
up: 77
---

# PCR

### Principle of Polymerase Chain Reaction (PCR)
[[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] (PCR) is a revolutionary molecular biology technique used to amplify a single or few copies of a specific DNA segment to generate millions of copies in vitro. Developed by Kary B. Mullis, the principle relies on the ability of a heat-stable [[DNA polymerase]] (most commonly Taq polymerase derived from the thermophilic bacterium *Thermus aquaticus*) to synthesize a complementary DNA strand to the targeted sequence. The reaction is guided by short, target-specific oligonucleotide primers that hybridize to opposite strands of the target DNA.

### Procedure of PCR
The PCR procedure involves three basic stages: extraction, amplification, and detection.

**1. DNA Extraction**
This initial step involves the lysis of the microorganisms in the clinical sample to release the [[nucleic acids]]. This is achieved using methods like boiling, the addition of [[Enzyme|enzymes]] (e.g., lysozyme, proteinase K), or commercial DNA extraction kits.

**2. Amplification**
The extracted [[DNA]] is mixed with Taq polymerase, oligonucleotide primers, and deoxynucleotide triphosphates (dNTPs) inside a specialized machine called a thermocycler. The machine is programmed to perform 30-35 repeated thermal cycles. Each cycle takes a few minutes and consists of three distinct temperature steps:
*   **Denaturation (94Â°C-95Â°C):** The high temperature breaks the hydrogen bonds between the bases, separating the double-stranded DNA into two separate single-stranded DNA templates.
*   **Primer Annealing (50Â°C-60Â°C):** The temperature is lowered to allow the oligonucleotide primers to attach (anneal) to their complementary sequences on the target DNA.
*   **Extension (72Â°C):** The temperature is raised to the optimal working temperature for Taq polymerase, which synthesizes the new DNA strand by adding complementary nucleotides to the 3' ends of the primers.

> *Mnemonic to remember PCR Steps:* **D-A-E** (**D**o **A**mplify **E**verything!)
> **D**enaturation 
> **A**nnealing 
> **E**xtension

**3. Detection**
The amplified products (amplicons) are visualized using gel electrophoresis, where they are separated by size and stained with fluorescent dyes (like ethidium bromide) to confirm the presence of the target DNA.

> [!warning] Diagram Alert
> Flowchart demonstrating the 3 repeated thermal steps of a PCR cycle: Denaturation separating the double helix, Primer Annealing targeting specific sequences, and Extension by Taq polymerase.

### Types of PCR

| Type of PCR | Key Feature | Clinical Application |
| :--- | :--- | :--- |
| **Conventional PCR** | Standard amplification of DNA to produce a visible band on an agarose gel. | Basic detection of bacterial DNA or viral DNA in a sample. |
| **Reverse Transcriptase PCR (RT-PCR)** | Uses [[reverse transcriptase]] to convert RNA into complementary DNA (cDNA) before standard amplification. | Detection of RNA viruses like [[HIV  AIDS\|HIV]], [[Hepatitis C\|Hepatitis C virus]], and [[Influenza virus]]. |
| **Nested PCR** | Uses two sets of primers in two successive rounds of amplification. The second set targets a sequence within the first amplicon. | Increases sensitivity and specificity; used for detection of *[[Mycobacterium tuberculosis]]* (targeting the IS6110 gene). |
| **Multiplex PCR** | Uses multiple pairs of primers in a single reaction tube to simultaneously detect multiple DNA sequences. | Syndromic diagnosis, such as testing a single [[cerebrospinal fluid]] sample for common agents of pyogenic meningitis (*Streptococcus pneumoniae*, *[[Neisseria meningitidis]]*, *[[Haemophilus influenzae]]*). |
| **Real-time PCR (qPCR)** | Combines amplification and simultaneous detection using fluorescent probes. Allows for quantification of the target. | Determining viral load (e.g., in HIV or Hepatitis B virus infection) and monitoring response to [[Influenza#Antiviral Therapy\|antiviral therapy]]. |

### Applications of PCR
*   **Pathogen Detection**: Identifies organisms that are slow-growing (e.g., *Mycobacterium tuberculosis*), fastidious, or non-culturable (e.g., *[[HIV  AIDS|Pneumocystis jirovecii]]*, *Tropheryma whipplei*).
*   **Syndromic Approach**: Useful for quickly diagnosing illnesses with multiple potential etiologies, like meningitis or [[atypical pneumonia]].
*   **Quantification of Pathogen Load**: Essential for staging diseases and monitoring treatment efficacy in retroviral infections.
*   **Epidemiological Typing**: Used in outbreak investigations to determine relatedness of bacterial strains via techniques like PCR-based restriction fragment length polymorphism (RFLP).
*   **Detection of Drug Resistance Genes**: Rapidly identifies resistant strains without waiting for culture results (e.g., detecting the mecA gene for Methicillin-resistant Staphylococcus aureus or the rpoB gene for rifampicin resistance in [[tuberculosis]]).

### Advantages of PCR
*   **High Sensitivity**: Capable of detecting as little as a single copy of microbial DNA in a sample, which is especially useful for paucibacillary conditions like [[Tuberculosis#Extrapulmonary Tuberculosis|extrapulmonary tuberculosis]].
*   **High Specificity**: Primers are designed to exclusively bind to unique genetic sequences of the targeted pathogen.
*   **Rapidity**: Provides results within hours (especially Real-time PCR which takes 30-40 minutes), compared to days or weeks for conventional culture methods.
*   **Viability Independence**: Can detect DNA from organisms that have died during transport or due to prior antibiotic therapy.

### Disadvantages / Limitations of PCR
*   **False-Positive Results**: Extreme sensitivity makes PCR highly prone to producing false positives due to minute environmental contamination or cross-contamination with DNA from other samples.
*   **Inability to Differentiate Viability**: Standard PCR detects DNA regardless of whether the organism is alive or dead. It cannot differentiate between active infection and residual genetic material from a cleared infection.
*   **False-Negative Results**: Certain clinical specimens (like [[blood]], feces, or sputum) contain PCR inhibitors that can block amplification, requiring meticulous purification protocols.
*   **Cost and Complexity**: Requires specialized thermocyclers, costly reagents, and highly skilled personnel to operate and interpret results.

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
