---
status: pending
tags: []
subject: Biochemistry
topic: Gene Therapy
up: 782
---

# Chimeric DNA

### Definition and Concept

Chimeric DNA, also known as recombinant DNA or hybrid DNA, is an engineered molecule formed by the combination of two or more DNA fragments derived from different biological sources or species (e.g., human and bacterial DNA). 

The term is derived from the "Chimera" of Greek mythology, a creature composed of parts from different animals (head of a lion, body of a goat, and tail of a serpent). In modern [[Recombinant DNA technology and polymerase chain reaction|molecular biology]] and gene therapy, creating chimeric DNA is the core principle of [[recombinant DNA technology]] (often referred to as genetic engineering).

### Core Components of Chimeric DNA

The formation of a chimeric DNA molecule requires two primary components:

**Passenger DNA + Vector DNA = Chimeric DNA**

1. **Passenger DNA (Foreign DNA / Target DNA):** The specific [[Gene|gene]] or DNA fragment of interest that is isolated to be cloned or expressed (e.g., the human insulin gene or the adenosine deaminase gene).
2. **Vector DNA (Carrier):** The [[DNA Replication|DNA molecule]] used to carry the passenger DNA into a host cell where it can be replicated or expressed.

### Common Vectors Used in Recombinant Technology

| Vector Type | Description | Maximum DNA Insert Size |
| :--- | :--- | :--- |
| **Bacterial Plasmids** | Small, circular, double-stranded extrachromosomal DNA molecules found in bacteria. Natural function is to confer antibiotic resistance. | 0.01 - 10 kbp |
| **[[Bacteriophages]]** | Viral DNA capable of infecting and replicating inside bacterial cells (e.g., Lambda phage). | 10 - 20 kbp |
| **Cosmids** | Plasmids containing DNA sequences from the lambda phage (cos sites) to allow packaging into viral particles in vitro. | 35 - 50 kbp |
| **Bacterial Artificial Chromosomes (BAC)** | Synthetically produced vectors based on the F-plasmid of *[[Escherichia coli]]*. | 50 - 250 kbp |
| **Yeast Artificial Chromosomes (YAC)** | Artificial chromosomes containing yeast centromeres and [[Telomere\|telomeres]]; capable of carrying very large segments. | 500 - 3000 kbp |

### Steps in the Construction of Chimeric DNA

The creation of chimeric DNA for gene therapy or cloning involves a highly specific sequence of enzymatic reactions:

1. **Fragmentation (Cleavage):** Both the passenger DNA and the vector DNA are treated with the exact same [[restriction endonuclease]] (molecular scissors). 
   * These enzymes recognize specific palindromic sequences and cut the DNA to produce complementary sticky ends (cohesive ends) or blunt ends.
   * Because the same enzyme is used, the ends of the human DNA and the bacterial vector will be perfectly complementary.
2. **Annealing:** The cut vector DNA and the foreign DNA fragments are incubated together. Their complementary sticky ends undergo base pairing.
3. **Ligation:** The enzyme DNA ligase (molecular glue) is added to seal the nicks in the sugar-phosphate backbone by forming covalent phosphodiester bonds. This yields the final intact chimeric DNA molecule.
4. **Transformation / Transfection:** The recombinant vector is introduced into an appropriate host cell (like a bacterium or a mammalian cell) where it can be amplified or expressed.

> [!warning] Diagram Alert
> construction of chimeric dna showing restriction enzyme digestion and ligation of foreign dna with plasmid vector

**Mnemonic to remember the steps of creating Chimeric DNA:**
**C-R-I-C**
*   **C**ut (with [[Restriction Endonuclease#Restriction Endonucleases|Restriction Endonucleases]])
*   **R**ecombine / Ligate (with DNA Ligase)
*   **I**ntroduce (Transformation into host cell)
*   **C**lone (Amplify the recombinant DNA)

### Applications of Chimeric DNA in Gene Therapy and Medicine

The generation of chimeric DNA is the foundation for numerous clinical and therapeutic breakthroughs:

*   **Gene Therapy:** Chimeric DNA is inserted into viral or non-viral vectors to replace missing or defective genes in patients.
    *   *Example:* Treatment of [[Severe Combined Immunodeficiency]] (SCID) by inserting a functional adenosine deaminase gene into a retroviral vector and transfecting the patient's [[lymphocytes]] or hematopoietic stem cells.
*   **Production of Therapeutic Proteins:** Introducing chimeric plasmids into bacterial or mammalian cells turns them into biological factories to mass-produce critical human proteins.
    *   **Recombinant human insulin** (for [[diabetes mellitus]])
    *   **Tissue plasminogen activator** (for [[Myocardial Infarction)\|myocardial infarction]] and [[Focal Cerebral Ischemia|ischemic stroke]])
    *   **Human growth hormone** (for [[pituitary dwarfism]])
    *   **[[Erythropoietin]]** (for severe anemia in [[chronic kidney disease]])
*   **Recombinant Vaccines:** Engineering plasmids to include the sequence of an antigenic protein from a pathogen. 
    *   *Example:* The [[Hepatitis B vaccine]] is produced by cloning the viral surface antigen gene into a yeast expression vector.
*   **Transgenic Animals:** Introducing chimeric DNA into fertilized ova to create animal models of human diseases (e.g., oncomouse for cancer research, or knockout mice) or to act as bioreactors producing pharmaceutical proteins in their milk.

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
