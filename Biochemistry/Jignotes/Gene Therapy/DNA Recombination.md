---
status: pending
tags: []
subject: Biochemistry
topic: Gene Therapy
up: 781
---
# DNA Recombination

### Overview of DNA Recombination

DNA recombination is the natural or artificially induced exchange of genetic information between two DNA segments. In the context of gene therapy, manipulating recombination pathways allows for the precise insertion, deletion, or correction of specific [[Gene|genes]] within a patient's genome.

#### Types of DNA Recombination
1. **Homologous recombination (General Recombination)**: Occurs between identical or nearly identical DNA sequences (e.g., between paternal and maternal [[chromosomes]]). It involves the reciprocal transfer of genetic information and is crucial for precise gene targeting in therapeutic settings.
2. **Nonhomologous recombination (Illegitimate Recombination)**: Does not require homologous sequences. This includes the random integration of outside genes (e.g., from viral vectors) into mammalian chromosomes, and transposition.
3. **Site-specific recombination**: Recombination is limited to very specific sequences. It is catalyzed by a recombinase enzyme (e.g., Cre recombinase acting on lox P sites).

---

### Mechanisms of Homologous Recombination

There are three major models explaining how homologous recombination occurs, which are heavily utilized when designing gene-editing templates:

1. **Holliday Model**: The simplest mechanism of homologous recombination.
2. **Meselson-Radding Model**: Initiated by a single-strand nick and invasion of a single strand.
3. **Double-Strand Break Model**: Initiated by a double-strand break in one DNA duplex, followed by resection and invasion, creating two Holliday junctions.

#### Steps of the Holliday Model
* **Synapsis**: Two homologous DNA molecules align perfectly.
* **Nicking**: Single-strand breaks are made on both duplexes.
* **Invasion**: Strands partly unwind and invade the opposite DNA duplex.
* **Branch migration**: Simultaneous unwinding and rewinding move the crossover point, creating a region of heteroduplex DNA.
* **Holliday junction**: A four-stranded structural intermediate forms.
* **Resolution**: Endonucleases perform symmetrical cuts, and DNA ligase seals the nicks, completing the exchange.

> **Mnemonic to remember Holliday Model steps:**
> **S**ome **S**cientists **I**nvent **B**rilliant **H**oliday **R**esolutions
> **S**ynapsis → **S**ingle-strand nick → **I**nvasion → **B**ranch migration → **H**olliday junction → **R**esolution

> [!warning] Diagram Alert
> The Holliday model for homologous recombination showing single-strand nicks, crossover, branch migration, and resolution cuts

---

### Recombination in Gene Therapy

Gene therapy aims to introduce functional genetic material to cure a genetic defect. The method of integration into the host's chromosome relies entirely on recombination mechanisms.

#### Random Integration vs. Targeted Integration
* **Random Integration**: When conventional gene delivery vectors (like retroviruses) are introduced into mammalian cells, they generally integrate randomly via nonhomologous end joining (NHEJ). This random integration poses the risk of insertional mutagenesis, which can disrupt normal genes, downregulate [[tumor suppressor genes]], or activate [[oncogenes]], potentially causing [[leukemia]] or other cancers.
* **Targeted Integration (Gene Targeting)**: Modern gene therapy relies on homologous recombination to swap a defective gene with a normal copy at its exact natural locus, avoiding the risks of random insertion.

#### CRISPR-Cas9 and Recombination
The CRISPR-Cas9 system is a revolutionary genome editing tool utilized for advanced gene therapy.
* **Mechanism**: A guide RNA targets the Cas9 endonuclease to a specific genomic sequence where it induces a targeted double-strand break (DSB).
* **Repair via NHEJ**: The cell repairs the break by joining the ends without a template. This is error-prone, creating insertions/deletions (indels) that cause gene knockout (silencing a deleterious gene).
* **Repair via HR**: If a synthetic homologous DNA template containing the corrected gene sequence is provided, the cell uses homologous recombination to repair the break. This results in precise [[gene editing]] (gene knockin or correction).

> [!warning] Diagram Alert
> Mechanism of CRISPR-Cas9 inducing a double-strand break, followed by the diverging repair pathways of Nonhomologous End Joining (NHEJ) and Homologous Recombination (HR)

---

### Recombinant DNA Technology

The creation of recombinant DNA (chimeric DNA) is the fundamental prerequisite for generating the gene transfer vehicles (vectors) used in gene therapy.

#### Steps in Constructing Recombinant Vectors
1. **Cleavage**: Both the therapeutic human DNA and the plasmid/viral vector are cut using the same [[Restriction Endonuclease#Restriction Endonucleases|restriction endonucleases]].
2. **Annealing**: The resulting complementary "sticky ends" or "blunt ends" base pair with each other.
3. **Ligation**: The enzyme DNA ligase creates a permanent phosphodiester bond to seal the nicks, yielding [[chimeric DNA]].
4. **Transfection/Transduction**: The recombinant vector is introduced into the host cells.

---

### Comparison of Key Recombination Pathways in Gene Therapy

| Feature | Homologous Recombination (HR) | Nonhomologous End Joining (NHEJ) |
| :--- | :--- | :--- |
| **Requirement for Template** | Requires identical/homologous DNA template. | Does not require a homologous template. |
| **Fidelity** | Error-free (high fidelity). | Error-prone (insertions/deletions common). |
| **Cell Cycle Phase** | Occurs predominantly in S and G2 phases. | Dominant mechanism in G0 and G1 phases. |
| **Gene Therapy Application**| Precise gene knockin or correction of a mutation. | Targeted gene knockout or gene disruption. |
| **Major Enzymes** | MutS, MutL, RecA (bacteria), Rad51 (eukaryotes). | Ku heterodimer, DNA-PK, DNA Ligase IV. |

---

### Application Strategies in Gene Therapy 

* **Ex Vivo Gene Therapy**: Somatic cells (e.g., hematopoietic stem cells) are isolated from the patient, cultured, and genetically modified utilizing vectors and recombination. The genetically corrected cells are then transplanted back into the patient. This was successfully used for [[severe combined immunodeficiency]] (ADA-SCID).
* **In Vivo Gene Therapy**: Direct delivery of recombinant vectors (e.g., adenoviruses or adeno-associated viruses) directly into the target tissue of the patient's body (e.g., subretinal injection for Leber congenital amaurosis).
* **Targeted Mutagenesis**: Uses homologous recombination in embryonic stem cells to create disease models or test therapies. Includes *Gene Knockout* (replacing endogenous gene with a mutated transgene) and *Gene Knockin* (replacing a mutated endogenous gene with a normal transgene).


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
