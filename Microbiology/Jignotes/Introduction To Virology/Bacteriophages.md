---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Virology
up: 175
---
# Bacteriophages

**Definition:**
Bacteriophages (often simply called phages) are viruses that specifically infect and replicate within bacteria. 

#### Structure and Morphology
A bacteriophage exhibits a complex structural symmetry, often resembling a tadpole or sperm shape. It typically consists of a piece of [[Nucleic Acids|nucleic acid]] encapsulated in a protective protein coat or capsid.
* **Head**: Displays Icosahedral symmetry and consists of a protein Capsid that encloses the Viral genome. The genome can be either [[DNA]] or RNA, and it can be single-stranded or double-stranded.
* **Tail**: Exhibits Helical symmetry and is composed of a hollow core surrounded by a contractile sheath.
* **Base Plate**: Located at the distal end of the tail, containing Tail pins and Tail fibers which are crucial for attachment to specific receptors on the Bacterial cell wall.

*Note: Unlike viruses that infect vertebrate cells, bacteriophages cannot penetrate the rigid bacterial cell wall. Thus, only the nucleic acid is injected into the host cell, while the empty protein coat remains attached to the exterior.*

> [!warning] Diagram Alert
> schematic structure of a bacteriophage showing icosahedral head, helical tail, contractile sheath, base plate, tail fibers, and injection of nucleic acid into a bacterial cell

---

#### Life Cycle and Replication
The replicative cycle depends on whether the phage is virulent or temperate.

**1. Lytic Cycle (Virulent Phages)**
Infection by a virulent phage inevitably leads to the rapid production of new phage particles, resulting in the death and lysis of the host bacterial cell.
* **Adsorption/Attachment**: The phage uses its Tail fibers to attach to specific receptors on the bacterial surface.
* **Penetration**: The phage injects its Nucleic acid payload directly into the Bacterial cytoplasm, leaving the protein coat outside.
* **Biosynthesis**: The injected viral genome hijacks the host's biosynthetic machinery. The host DNA is degraded, and rapid synthesis of new Phage DNA and viral proteins begins.
* **Maturation/Assembly**: Newly synthesized nucleic acids and structural coat proteins self-assemble into mature virions/phage particles.
* **Release**: The host Bacterial cell is lysed by a phage-specific enzyme (Lysozyme), releasing hundreds of new Phage particles into the environment.

**2. Lysogenic Cycle (Temperate Phages)**
A temperate phage can choose between a lytic cycle and establishing a stable, dormant, non-lethal relationship with the host cell.
* **Integration**: The injected Phage DNA does not replicate autonomously; instead, it integrates into the Bacterial chromosome.
* **Prophage State**: The integrated viral genome is now called a Prophage. Expression of phage genes is repressed by a regulatory protein.
* **Replication**: The Prophage replicates synchronously and passively along with the host Bacterial chromosome during normal [[Cell life cycle|cell division]], passing to daughter cells indefinitely.
* **Induction**: Under certain conditions, the Prophage can be induced to excise itself from the bacterial chromosome and enter the Lytic cycle.

> [!warning] Diagram Alert
> flowchart comparing the steps of the lytic cycle and the lysogenic cycle of a bacteriophage

---

#### Medical and Genetic Significance

**1. Lysogenic Conversion (Phage Conversion)**
* The presence of a prophage can alter the phenotype of the host bacterium. 
* This process can convert a non-pathogenic strain into a human pathogen by providing genes that code for specific bacterial toxins / [[Mechanisms of Bacterial Injury#Exotoxins|Exotoxins]].
* **Classic Example**: All toxigenic strains of *[[Corynebacterium diphtheriae]]* produce diphtheria exotoxin only when lysogenized with a specific beta-phage. Elimination of this phage abolishes its toxigenicity.

> **Mnemonic for Phage-Mediated Toxins: ABCDE**
> * **A**: Group **A** *[[Streptococcus pyogenes]]* (Erythrogenic toxins A & C)
> * **B**: **B**otulinum toxin (types C & D from *[[Clostridium botulinum]]*)
> * **C**: **C**holera toxin / Choleragen (*[[Vibrio cholerae]]*)
> * **D**: **D**iphtheria toxin (*Corynebacterium diphtheriae* infected with Beta-phage)
> * **E**: **E**HEC (Shiga-like toxin / A-toxin in Enterohemorrhagic *[[Escherichia coli]]*)

**2. Transduction**
* A major mechanism of horizontal gene transfer where a bacteriophage acts as a vector to transfer genetic material from a donor bacterium to a recipient.
* It can occur as generalized or specialized [[Transduction]].
* This is highly significant for the spread of antibiotic resistance genes and [[Bacillus Anthracis#Virulence Factors|virulence factors]] among bacterial populations.

**3. Bacteriophage Typing**
* Because bacteriophages have a very specific host range, strains of a bacterial species can be sub-classified based on their susceptibility to a defined set of phages.
* **Application**: A crucial Epidemiology tool to trace the source of outbreaks. Common bacteria typed this way include *[[Staphylococcus aureus]]*, *Salmonella Typhi*, *Vibrio cholerae*, *Brucella species*, and *Corynebacterium diphtheriae*.

---

#### Laboratory Assays
* **Plaque Assay**: Used to quantify the number of infectious phage particles in a sample. 
* **Mechanism**: When a single immobilized phage is placed on a confluent bacterial lawn (grown on an agar surface), it undergoes cycles of infection and lysis on neighboring cells. This leaves a visible, clear "hole" or plaque in the otherwise opaque bacterial growth.

> [!warning] Diagram Alert
> petri dish showing a confluent bacterial lawn with multiple clear zones representing bacteriophage plaques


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
