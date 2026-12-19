---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 762
---
# Mutations

### Definition and Basics
A [[Mutations|mutation]] is defined as an abrupt, permanent change in the primary nucleotide sequence of [[DNA]]. It can be a gross structural change involving large areas of a chromosome or a subtle change involving one or a few nucleotides. 
*   **Mutation rate:** Statistically, about one mutation occurs per $10^6$ cell divisions.
*   **Significance:** While many mutations are repaired by [[DNA repair mechanisms]], uncorrected changes can lead to genetic diseases, altered gene expression, or carcinogenesis. However, mutations also play a crucial role in evolution and genetic diversity.

> [!warning] Diagram Alert
> Flowchart showing the causes of mutations leading to DNA damage and the cellular response pathways including repair, apoptosis, or disease progression

### Causes of Mutations (Mutagens)
Mutations can occur spontaneously due to replication errors or be induced by environmental factors known as mutagens.

| Category | Specific Agent | Mechanism of Action / Defect Produced |
| :--- | :--- | :--- |
| **Physical Agents** | Ultraviolet (UV) light | Causes formation of pyrimidine dimers (mostly thymine dimers). |
| | [[Radiation Hazards\|Ionizing radiation]] (X-rays, Gamma rays) | Generates free radicals causing single-strand or double-strand breaks in DNA. |
| **Chemical Agents** | [[Alkylating agents]] | Add alkyl groups to bases, altering base-pairing properties. |
| | Base analogs | Structurally mimic normal bases and get incorporated into DNA, causing mispairing. |
| | Intercalating agents | Insert themselves between DNA base pairs, causing structural distortion and [[Genetic Code#Frameshift Mutations\|frameshift mutations]]. |

> **Mnemonic:** To remember the common stop codons created by [[Termination of Translation#Nonsense Mutations|nonsense mutations]]: 
> **U A**re **A**way (UAA - Ochre)
> **U A**re **G**one (UAG - Amber)
> **U G**o **A**way (UGA - Opal)

### Classification of Mutations

#### 1. Point Mutations (Base Substitution)
This is the most common type of mutation, characterized by the replacement of a single nucleotide by another. 
*   **Transition:** A [[Purine|purine]] base is replaced by another purine (Adenine $\leftrightarrow$ Guanine) OR a [[pyrimidine]] is replaced by another pyrimidine (Cytosine $\leftrightarrow$ Thymine).
*   **Transversion:** A purine is replaced by a pyrimidine, or vice versa (e.g., Adenine $\leftrightarrow$ Thymine).

> **Mnemonic:** 
> **TransiTIon** = **I**den**TI**cal ring structure (Purine to Purine).
> **TransVERSION** = **VERSUS** ring structure (Purine vs. Pyrimidine).

#### 2. Functional Consequences of Point Mutations
Depending on how the base substitution affects the [[genetic code]] and the resulting amino acid sequence, point mutations are sub-classified into:

*   **Silent Mutation:** The mutation changes the codon but it still codes for the same [[amino acid]]. This is due to the **degeneracy** of the genetic code. 
    *   *Example:* CUA mutated to CUC; both code for [[Leucine]]. No phenotypic effect is observed.
*   **Missense Mutation:** The base substitution changes the codon to code for a different amino acid.
    *   *Acceptable Missense Mutation (Conservative):* The substituted amino acid has similar chemical properties to the original, leaving the protein function intact. *Example:* Hb Hikari (Lysine replaced by Asparagine).
    *   *Partially Acceptable Missense Mutation (Non-conservative):* The substitution partially alters the function of the protein. *Example:* [[Sickle cell anemia]] (HbS), where a polar [[Glutamic acid]] is replaced by a non-polar [[Valine]] at the 6th position of the $\beta$-globin chain due to a transversion.
    *   *Unacceptable Missense Mutation:* The substitution completely destroys the function of the protein. *Example:* [[Methemoglobinemia|Methemoglobinemia]] (HbM Boston), where [[Histidine]] is replaced by [[Tyrosine]], making the [[hemoglobin]] non-functional.
*   **Nonsense Mutation:** The base substitution changes a coding codon into a stop codon (UAA, UAG, or UGA). This causes premature termination of [[translation]], resulting in a truncated, non-functional protein.

#### 3. Frameshift Mutations
These occur due to the **insertion** or **deletion** of nucleotides in numbers that are not multiples of three.
*   Because the genetic code is read in non-overlapping triplets, this alters the entire reading frame downstream of the mutation.
*   This invariably results in a garbled amino acid sequence and usually a premature stop codon, leading to a severely defective protein.
*   *Example:* Deletions leading to [[Thalassemia#Alpha-Thalassemia|alpha-thalassemia]] or certain forms of [[cystic fibrosis]].

> [!warning] Diagram Alert
> Illustration showing a normal reading frame alongside an inserted/deleted base demonstrating the shifted downstream sequence

#### 4. Trinucleotide Repeat Expansions (Triplet Repeats)
Certain genes contain tandem repeats of trinucleotides. Due to replication errors (like slipped-strand mispairing), the number of these repeats can massively expand across generations.
*   **[[Huntington's disease]]:** Expansion of **CAG repeats** in the coding region, resulting in a toxic polyglutamine tract in the huntingtin protein.
*   **[[Genetic Disorders|Fragile X syndrome]]:** Expansion of **CGG repeats** in the 5' untranslated region, causing hypermethylation and gene silencing.
*   **[[Myotonic dystrophy]]:** Expansion of **CUG repeats** (in mRNA), leading to defective RNA splicing.

#### 5. Splice-Site Mutations
Mutations occurring at the highly conserved exon-intron junctions (splice donor or acceptor sites).
*   These alter the way [[introns]] are removed from the pre-mRNA, causing aberrant RNA splicing.
*   Resulting mRNA may erroneously retain an intron or skip an [[Exons|exon]].
*   *Example:* A major cause of [[Thalassemia#Beta-Thalassemia|beta-thalassemia]] where mutant transcripts retain parts of introns, halting functional $\beta$-globin synthesis.

### Other Notable Mutation Terms
*   **Null Mutation:** Any mutation that results in the complete absence of a functional gene product.
*   **Constitutive Mutation:** A mutation that transforms an inducible gene into a housekeeping gene (always turned "on").
*   **Suppressor Mutation:** A second mutation that alleviates or reverts the phenotypic effects of an initial mutation. E.g., a mutant tRNA with an altered anticodon that can "read through" a premature stop codon.

### Diagnostic Techniques for Mutation Detection

| Technique | Application / Type of Mutation Detected |
| :--- | :--- |
| **Ames Test** | Uses *Salmonella typhimurium* strains to detect the mutagenicity of various chemicals. |
| **DNA Sequencing** | The **gold standard** for mutation detection. Identifies exact point mutations, small insertions, and deletions. |
| **[[Recombinant DNA technology and polymerase chain reaction\|Polymerase Chain Reaction]] (PCR)** | Amplifies DNA to detect repeat expansions (e.g., trinucleotide repeats), small rearrangements, and prepares DNA for other assays. |
| **Restriction Fragment Length Polymorphism (RFLP)** | Detects point mutations that create or destroy a recognition site for a [[restriction endonuclease]] (e.g., diagnosis of Sickle cell anemia). |
| **Southern Blot** | Detects large deletions, insertions, rearrangements, and large repeat expansions. |
| **Multiplex Ligation-Dependent Probe Amplification (MLPA)** | High-resolution technique specifically used to detect copy number variations (large deletions/duplications) like in [[Duchenne muscular dystrophy]]. |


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
