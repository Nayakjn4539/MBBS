---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 738
---

### TRANSCRIPTION

Transcription is the highly regulated biological process by which the genetic information stored in a DNA template is copied into a complementary RNA sequence. It represents the first step in the Central Dogma of Molecular Biology, wherein information flows from [[DNA]] to RNA to [[Protein|protein]].

#### DNA Strands in Transcription
Only one of the two DNA strands is transcribed for any specific gene. 

| Feature | Template Strand | Coding Strand |
| :--- | :--- | :--- |
| **Synonyms** | Non-coding strand, Antisense strand, Minus strand | Nontemplate strand, Sense strand, Plus strand |
| **Directionality** | Read in the 3' to 5' direction | Runs in the 5' to 3' direction |
| **Relationship to mRNA** | Complementary to the newly synthesized mRNA | Identical base sequence to the mRNA, except Thymine is replaced by Uracil |

#### The Transcription Machinery: RNA Polymerases
The enzyme responsible for RNA synthesis is DNA-dependent RNA polymerase.

**1. Prokaryotic RNA Polymerase**
*   Bacteria utilize a single, multi-subunit [[Inhibitors of RNA Synthesis|RNA polymerase]] for all RNA synthesis.
*   It consists of a core enzyme (which includes the catalytic Î² subunit) and a sigma factor (Ïƒ).
*   The sigma factor is specifically required to recognize and bind to the promoter region to initiate transcription.

**2. Eukaryotic RNA Polymerases**
Mammalian cells possess three distinct RNA polymerases, each synthesizing specific types of RNA and displaying varying sensitivities to the mushroom toxin alpha-amanitin.

| Enzyme | Primary Transcripts | Sensitivity to alpha-amanitin |
| :--- | :--- | :--- |
| **RNA Polymerase I** | rRNA (Ribosomal RNA) | Insensitive |
| **[[Inhibitors of RNA Synthesis\|RNA Polymerase II]]** | mRNA, miRNA, snRNA, lncRNA | Highly sensitive (inhibited at low concentrations) |
| **RNA Polymerase III** | [[tRNA]], 5S rRNA | Intermediate sensitivity |

*Mnemonic to remember Eukaryotic RNA Polymerases: **RMT** (1, 2, 3)*
*   *Polymerase I -> **R**RNA*
*   *Polymerase II -> **M**RNA*
*   *Polymerase III -> **T**RNA*

#### Promoter Regions
[[Genetic regulation#Promoters|Promoters]] are specific DNA sequences located upstream of the transcription start site (+1) that dictate where RNA polymerase binds to initiate transcription.

*   **Prokaryotic Promoters:** Include the Pribnow box at the -10 position and a consensus sequence at the -35 position.
*   **Eukaryotic Promoters:** Include the TATA box (or Hogness box) located around -25 to -35 bp, and the CAAT box located at -70 to -80 bp.

#### Stages of Transcription
> [!warning] Diagram Alert
> phases of transcription showing initiation elongation and termination along with the transcription bubble

**1. Initiation**
*   RNA polymerase binds to the promoter region.
*   This unwinds a short segment of the DNA double helix, forming a 20 base pair transcription bubble containing the RNA polymerase, DNA, and nascent RNA.

**2. Elongation**
*   The enzyme moves along the template strand in the 3' to 5' direction.
*   New nucleotides are added according to base-pairing rules (A pairs with U, G pairs with C).
*   The newly synthesized RNA transcript grows strictly in the 5' to 3' direction.

**3. Termination**
*   Transcription stops when the enzyme reaches a termination signal.
*   In prokaryotes, this can be **Rho-dependent** (requiring the Rho factor protein) or **Rho-independent** (forming a hairpin loop).

---

### POST-TRANSCRIPTIONAL PROCESSING
In prokaryotes, mRNA is readily usable and translation begins even while transcription is ongoing. In eukaryotes, the immediate product is a primary transcript called heterogeneous nuclear RNA (hnRNA) or pre-mRNA, which must undergo extensive enzymatic processing in the [[nucleus]] to become mature mRNA.

**1. 5' Capping**
*   A 7-methylguanosine cap is added to the 5' end.
*   Catalyzed by guanylyl transferase forming an unusual 5'-5' triphosphate linkage.
*   **Function:** Stabilizes the mRNA structure, protects against exonucleases, and aids in the initiation of [[translation]].

**2. 3' Polyadenylation (Poly-A Tail)**
*   A chain of 200-300 adenine nucleotides (the poly-A tail) is added to the 3' end after transcription.
*   Catalyzed by the enzyme polyadenylate polymerase.
*   **Function:** Prevents degradation and enhances translation efficiency.

**3. Intron Splicing**
*   The primary transcript contains both [[exons]] (coding regions) and [[introns]] (non-coding intervening sequences).
*   Introns are removed and exons are joined together in a process called splicing.
*   This is mediated by the spliceosome, a complex composed of small nuclear RNA (snRNA) and proteins (together forming snRNPs).

**4. Methylation**
*   Base modifications, such as the methylation of N6 of adenine and the 2'-hydroxyl group of ribose, often occur.

> [!warning] Diagram Alert
> post transcriptional modifications of eukaryotic pre-mRNA converting to mature mRNA

#### Advanced Transcriptional Concepts

**Alternative Splicing**
*   The mechanism of linking exons in different sequences to generate diverse proteins from a single gene.
*   **Clinical/Biomedical Significance:** Allows the human genome (approx. 20,500 genes) to produce over 100,000 distinct proteins. Faulty splicing at exon-intron junctions is the primary pathology in certain forms of [[Thalassemia#Beta-Thalassemia|beta-thalassemia]].

**RNA Editing**
*   An exception to the Central Dogma, where coding information is altered *after* transcription by chemical modification of the bases.
*   **Example:** The [[Apolipoproteins|Apolipoprotein B]] (ApoB) gene. In the liver, it translates into ApoB100. In the intestine, the enzyme cytidine deaminase converts a CAA codon to a UAA (stop codon), producing the truncated ApoB48 protein.

**Antisense Therapy & RNA Interference**
*   Antisense oligonucleotides (complementary to the target mRNA) can bind and trap normal mRNA, effectively blocking [[protein biosynthesis]].
*   miRNA and [[siRNA]] (Small interfering RNA) mediate gene silencing/RNA interference by binding to the 3' untranslated region of target mRNA, causing translational arrest or degradation.

---

### INHIBITORS OF TRANSCRIPTION
Various drugs and toxins exert their effects by specifically inhibiting transcription mechanisms:

| Agent | Mechanism of Action | Clinical Significance |
| :--- | :--- | :--- |
| **[[Actinomycin D]]** | Binds tightly to double-stranded DNA, preventing it from acting as a template | First antibiotic utilized in the treatment of tumors |
| **[[Rifampin]] / [[Rifampicin]]** | Binds to the Î²-subunit of prokaryotic RNA polymerase, blocking initiation | Used effectively to treat [[tuberculosis]] and [[leprosy]] |
| **Alpha-amanitin** | Binds tightly and inhibits eukaryotic RNA polymerase II | Highly toxic poison found in the *Amanita phalloides* mushroom |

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
