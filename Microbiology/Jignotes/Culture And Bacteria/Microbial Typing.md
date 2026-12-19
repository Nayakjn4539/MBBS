---
status: pending
tags: []
subject: Microbiology
topic: Culture And Bacteria
up: 67
---

# Microbial Typing

Microbial typing refers to the specific characterization of an organism beyond its species level to identify subspecies or individual strains. 

**Applications of Microbial Typing:**
*   It serves as an essential tool for epidemiologists and hospital microbiologists.
*   **Outbreak Investigation:** Determines the relatedness between different microbial strains of the same species to trace the exact source of a nosocomial infection or a community outbreak (e.g., [[food poisoning]]).

**Characteristics of a Good Typing Method:**
A reliable typing method must demonstrate specific properties:
*   **Typeability:** The capacity of the method to successfully type and generate a defined result for every isolate tested.
*   **Reproducibility:** Yielding consistent results upon repeated testing.
*   **Discriminatory power:** The ability to clearly distinguish between unrelated strains.

> [!warning] Diagram Alert
> Classification flowchart of phenotypic and genotypic microbial typing methods

---

### Classification of Typing Methods

Typing methods are broadly divided into two major categories based on the characteristics they analyze: **Phenotypic Methods** and **Genotypic Methods**.

#### 1. Phenotypic Methods
These methods classify bacteria based on their observable physical or metabolic characteristics.

**Mnemonic to remember Phenotypic Methods:** 
**B**acteria **B**iologically **B**ehave **S**o **A**bnormal **A**t **M**icroscopy
*   **B**acteriophage typing
*   **B**acteriocin typing
*   **B**iotyping
*   **S**erotyping
*   **A**uxotyping
*   **A**ntibiogram typing
*   **M**orphotyping

**Detailed Breakdown of Phenotypic Methods:**

*   **Bacteriophage typing (Phage Typing):** 
    *   Differentiates bacterial strains based on their susceptibility to specific [[bacteriophages]] (viruses that infect bacteria).
    *   *Procedure:* The pattern method is commonly used. The test strain is inoculated as a lawn culture, and drops of different standard phages are applied. The strain is typed based on the specific pattern of lysis zones.
    *   *Examples:* Widely used for typing [[Staphylococcus aureus]] (e.g., epidemic phage type 80/81), Salmonella Typhi, Vibrio species, Brucella species, and [[Corynebacterium diphtheriae]].
*   **Bacteriocin typing:**
    *   Based on the ability of a bacterial strain to produce a specific bacteriocin (a proteinaceous substance that inhibits other closely related bacteria) or its susceptibility to one.
    *   *Examples:* Pyocin typing for [[Pseudomonas aeruginosa]] and Colicin typing for Shigella sonnei.
*   **Antibiogram typing:**
    *   Classifies organisms based on their resistance pattern to different antimicrobial agents.
    *   *Clinical utility:* The easiest, most universally used method. It often provides the first vital clue to a microbiologist regarding an ongoing hospital outbreak.
*   **Serotyping:**
    *   Categorizes organisms based on their distinct antigenic property. It is the most widely used and reliable phenotypic method.
    *   *Examples:* 
        *   **Carbohydrate antigen:** Streptococcus (Lancefield grouping).
        *   **Capsular antigen:** Pneumococcus, Meningococcus, and [[Haemophilus influenzae]].
        *   **Somatic (O) antigen:** [[Escherichia coli]], [[Shigella]], [[Enteric Fever|Salmonella]], and [[Vibrio cholerae]].
*   **Biotyping:**
    *   Differentiates organisms based on their distinct biochemical reactions or sugar fermentation patterns.
    *   *Example:* Biotypes of Corynebacterium diphtheriae (gravis, mitis, and intermedius).
*   **Auxotyping:**
    *   Based on the specific nutritional requirements of the organism.
    *   *Example:* Employed for [[Neisseria gonorrhoeae]].
*   **Morphotyping:**
    *   Based on distinct morphological appearances of the bacterial colonies on culture media. 
    *   *Example:* Used for typing Pseudomonas.

#### 2. Genotypic (Molecular) Methods
These methods analyze the genetic makeup of the organism and offer the highest discriminatory power. They are divided into amplification-based and non-amplification-based techniques.

*   **Plasmid profile analysis:** Determines the number and size of plasmids present in an isolate. Plasmids are extracted and separated via agarose gel electrophoresis.
*   **Restriction Fragment Length Polymorphism (RFLP):** Involves enzymatic digestion of extracted [[nucleic acids]] followed by the detection of specific fragments using nucleic acid probes.
*   **Ribotyping:** A specialized RFLP analysis targeting the ribosomal DNA.
*   **Pulsed-field gel electrophoresis (PFGE):** Employs specialized restriction endonucleases to cut the entire bacterial chromosome into large fragments, producing a highly discriminatory DNA fingerprint. Considered the gold standard for many nosocomial pathogens.
*   **[[Molecular Diagnostics|Polymerase chain reaction]] ([[PCR]]):** Amplifies specific target genes (e.g., `mecA` gene in [[Staphylococcal infections|MRSA]]). Includes variants like **PCR-RFLP**.
*   **Sequence-based typing:** Direct sequencing of specific genomic regions or entire genomes.
*   **[[Molecular Diagnostics and Cytogenetics of Cancers#DNA Microarrays|DNA microarrays]]:** Measures changes in expression levels and detects Single Nucleotide Polymorphisms (SNPs) for advanced genotyping.

---

### Comparison of Commonly Typed Organisms

| Organism | Preferred Typing Methods | Key Antigens / Markers Assessed |
| :--- | :--- | :--- |
| **Staphylococcus aureus** | Bacteriophage typing, Antibiogram typing, PCR-RFLP, PFGE | Susceptibility to specific phages (e.g., Type 80/81) |
| **Pseudomonas aeruginosa** | Bacteriocin typing (Pyocin), Morphotyping, Serotyping | Production of Pyocin R, F, and S |
| **[[Streptococcus pyogenes]]** | Serotyping | Carbohydrate antigen (Lancefield grouping) |
| **Salmonella Typhi** | Bacteriophage typing, Serotyping | O (Somatic), H (Flagellar), and Vi (Capsular) antigens |
| **Shigella sonnei** | Bacteriocin typing | Colicin production |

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
