---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 763
---

# Mutagenesis

### Mutagenesis and Mutations

Mutagenesis is the process by which the genetic information of an organism is changed, resulting in a [[Mutations\|mutation]]. A mutation is defined as a permanent, abrupt, and spontaneous change in the primary nucleotide sequence of [[DNA|Deoxyribonucleic acid]] (DNA), regardless of its functional consequences. Statistically, one mutation occurs in every $10^6$ cell divisions.

> [!warning] Diagram Alert
> Flowchart classifying the different types of mutations and their downstream effects on protein synthesis

---

### Classification of Mutations

#### 1. Point Mutations (Base Substitutions)
Replacement of a single [[nucleotide]] by another in the DNA sequence. It is the most common type of mutation.
*   **Transition mutation**: A [[Purine|purine]] is replaced by another purine (Adenine $\leftrightarrow$ Guanine), or a [[pyrimidine]] is replaced by another pyrimidine (Cytosine $\leftrightarrow$ Thymine).
*   **Transversion mutation**: A purine is replaced by a pyrimidine, or vice versa.

*Mnemonic:* **Transition** keeps it in the **T**ribe (same base family). **Transversion** creates a **Version** of a different family.

#### 2. Frameshift Mutations
Occurs due to the insertion or deletion of nucleotides that are *not* a multiple of three. 
*   **Insertion mutation**: Addition of one or more bases.
*   **Deletion mutation**: Removal of one or more bases.
*   **Consequence**: The reading frame of the [[Transcription|messenger RNA]] (mRNA) is garbled downstream of the mutant site, leading to a completely altered polypeptide chain and often premature termination. 

#### 3. Trinucleotide Repeat Expansions
An abnormal increase in the number of repeating triplet sequences. 
*   *Example*: **[[Huntington's disease]]** is caused by the expansion of CAG repeats, leading to a toxic polyglutamine tract in the huntingtin protein. 
*   *Example*: **[[Genetic Disorders|Fragile X syndrome]]** involves CGG repeat expansions causing hypermethylation and silencing of the FMR1 gene.

---

### Functional Consequences of Mutations on Proteins

Depending on how a point mutation affects the [[genetic code]], the effects on the resulting [[Protein|protein]] can vary widely.

| Mutation Type | Description | Functional Effect | Clinical Example |
| :--- | :--- | :--- | :--- |
| **Silent mutation** | Changes a codon but still codes for the *same amino acid* due to the degeneracy of the genetic code. | No change in protein function or phenotype. | Normal variant |
| **Missense mutation** | Changes a codon to code for a *different amino acid*. | Can be acceptable, partially acceptable, or unacceptable (see sub-details below). | [[Sickle cell anemia]] |
| **Nonsense mutation** | Changes an amino acid-coding codon into a **stop codon** (UAA, UAG, UGA). | Premature termination of the polypeptide chain, yielding a truncated, non-functional protein. | Some forms of [[Thalassemia#Beta-Thalassemia\|Beta-thalassemia]] |
| **Splice site mutation** | Alters the signals required for proper RNA splicing (e.g., at intron-exon junctions). | Introns may be retained, or exons skipped, causing aberrant protein translation. | Beta-thalassemia |
| **Null mutation** | Any mutation that completely destroys gene function. | Complete lack of functional gene product. | Enzyme deficiency |

#### Degrees of Missense Mutations
1.  **Acceptable Missense**: Replaces an amino acid with one of similar chemical properties (conservative). 
    *   *Example:* **Hb-Hikari** (Lysine replaced by Asparagine at position 61 of the beta-globin chain). Function remains normal.
2.  **Partially Acceptable Missense**: Impairs protein function but does not render it completely useless. 
    *   *Example:* **Sickle cell anemia** (HbS). Glutamic acid (polar) is replaced by Valine (non-polar) at the 6th position of the beta-globin chain. This causes hemoglobin polymerization under hypoxic conditions.
3.  **Unacceptable Missense**: Renders the protein completely non-functional.
    *   *Example:* **[[Methemoglobinemia|Methemoglobinemia]]** (HbM Boston). Proximal Histidine is replaced by Tyrosine, keeping iron in the oxidized ferric ($Fe^{3+}$) state, which cannot bind oxygen.

*Mnemonic for Stop Codons:* 
*   **UAA**: **U** **A**re **A**way
*   **UAG**: **U** **A**re **G**one
*   **UGA**: **U** **G**o **A**way

---

### Causes of Mutagenesis (Mutagens)

Mutagens are chemical, physical, or biological agents that increase the mutation rate above the spontaneous background level.

#### 1. Physical Mutagens
*   **[[Occupational Hazards|Ultraviolet radiation]] (UV light)**: Causes covalent cross-linking of adjacent pyrimidines, creating **pyrimidine dimers** (mostly thymine dimers). If not repaired by [[nucleotide excision repair]], it leads to [[melanoma]] and [[Xeroderma pigmentosum]].
*   **[[Radiation Hazards\|Ionizing radiation]] (X-rays, Gamma rays)**: Generates highly reactive free radicals that cause single and **double-strand breaks** in the DNA backbone.

#### 2. Chemical Mutagens
*   **[[Alkylating agents]]**: Donate alkyl groups to nucleotide bases, altering their base-pairing properties (e.g., Nitrogen mustard).
*   **Base analogs**: Structurally resemble normal bases and get incorporated during [[DNA replication]], causing pairing errors (e.g., 5-Bromouracil, 2-Aminopurine).
*   **Intercalating agents**: Flat, planar molecules that slide between stacked DNA bases, distorting the double helix and causing **[[Genetic Code#Frameshift Mutations|frameshift mutations]]** (e.g., Acridine dyes, Ethidium bromide).

#### 3. Spontaneous DNA Alterations
*   **Deamination**: Spontaneous loss of an amino group. 
    *   *Most common:* Cytosine deaminates to Uracil.
    *   *Also notable:* 5-methylcytosine deaminates to Thymine.
*   **Depurination**: Spontaneous loss of a purine base, creating an abasic site (AP site).

---

### Detection of Mutations

Various laboratory methods are employed in [[molecular diagnostics]] to detect mutagenesis and its results:
1.  **Ames Test**: Uses mutant strains of *Salmonella typhimurium* to test the mutagenicity of chemical compounds (a strong predictor of carcinogenicity).
2.  **DNA Sequencing**: The gold standard for identifying exact nucleotide alterations (e.g., Sanger sequencing, Next-Generation Sequencing).
3.  **[[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] (PCR)**: Amplifies specific DNA regions to identify expansion of triplet repeats or small deletions.
4.  **Restriction Fragment Length Polymorphism (RFLP)**: Used when a point mutation destroys or creates a restriction enzyme cleavage site (e.g., diagnosing sickle cell trait).

> [!warning] Diagram Alert
> Illustration of the Ames test setup comparing a control plate with a plate containing a mutagen, showing bacterial colony growth due to reversion mutations

---

### In Vitro Mutagenesis and Genetic Engineering

In biotechnology, mutagenesis is intentionally induced to study gene function, alter protein properties, or create disease models.

#### Site-Directed Mutagenesis
*   A technique for generating specific, targeted amino acid coding changes in a DNA sequence.
*   *Application:* Recombinant mutant proteins are synthesized to analyze their functional properties in vitro. E.g., altering the COL7A1 gene to study Type VII collagen defects in Dystrophic epidermolysis bullosa.

#### Targeted Mutagenesis in Animal Models
Using homologous recombination in [[Gene Editing|embryonic stem cells]] (ES cells), scientists can genetically modify organisms (like mice) to model human genetic diseases.
*   **Gene Knockout**: The endogenous functional gene is completely deleted or disrupted (null mutation) to study the loss of function.
*   **Gene Knockin**: A mutated or alternative gene is inserted to replace the normal gene.
*   **Gene Knockdown**: Gene expression is significantly reduced using RNA interference (RNAi) like [[siRNA]] or miRNA.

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
