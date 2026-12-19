---
status: pending
tags: []
subject: Microbiology
topic: Microbial Genetics
up: 68
---

# Methods Of Genetic Transfer in Bacteria

### Horizontal Gene Transfer in Bacteria

Horizontal gene transfer (HGT) is the transmission of [[DNA]] from one bacterial cell to another that is not its direct progeny. This process plays a major role in bacterial evolution, especially in the rapid spread of [[Enterococcal infections#Antimicrobial Resistance|antimicrobial resistance]] and virulence traits. 

Bacteria exchange genetic material through three primary classical mechanisms: **Transformation**, **Transduction**, and **Conjugation**. 

> [!warning] Diagram Alert
> overview flowchart of the three main mechanisms of horizontal gene transfer in bacteria

---

### 1. Transformation
**Transformation** is the direct uptake of free or naked DNA fragments from the surrounding environment and their subsequent integration into the recipient's bacterial chromosome.

*   **Requirements**: The recipient bacterium must be in a state of physiological readiness called **competence**. Bacteria expressing competence factors (e.g., Streptococcus pneumoniae, [[Haemophilus influenzae]]) are capable of binding, transporting, and incorporating the naked DNA.
*   **Mechanism**:
    1. A double-stranded DNA fragment binds to a DNA-binding protein on the surface of a competent bacterial cell.
    2. A nuclease degrades one strand, allowing the single remaining strand to enter the cell.
    3. The internalized single strand integrates into the host chromosome via homologous recombination.
*   **Griffith's Experiment (1928)**: Transformation was first demonstrated using mice and Streptococcus Pneumoniae. 
    *   Injecting mice with *live non-capsulated (rough)* strains: Mice survived.
    *   Injecting mice with *heat-killed capsulated (smooth)* strains: Mice survived.
    *   Injecting a mixture of *live rough* and *heat-killed smooth* strains: Mice died, and *live capsulated* bacteria were recovered, proving that the live rough cells took up the capsular gene from the dead smooth cells.

> [!warning] Diagram Alert
> mechanism of transformation showing uptake of naked dna by a competent bacterial cell

---

### 2. Transduction
**Transduction** is the transfer of bacterial genes from one bacterium to another mediated by a bacteriophage (a virus that infects bacteria). Because the DNA is protected within the phage capsid, this process is not affected by environmental DNase enzymes.

#### Types of Transduction

| Feature | Generalized Transduction | Specialized (Restricted) Transduction |
| :--- | :--- | :--- |
| **Bacteriophage Type** | Virulent phage or Temperate phage | Only Temperate phage |
| **Mechanism** | Occurs via a **packaging error** during viral assembly. | Occurs via **abnormal excision** of the prophage from the host DNA. |
| **Genes Transferred** | *Any* bacterial gene can be transferred. | Only *specific* genes adjacent to the prophage insertion site are transferred. |
| **Outcome** | Random fragment of host DNA replaces viral DNA in the phage head. | The resulting phage contains both viral DNA and a specific piece of bacterial DNA. |

> [!warning] Diagram Alert
> comparison of generalized transduction and specialized transduction mechanisms

#### Lysogenic Conversion
When a temperate phage integrates its DNA into the bacterial chromosome (becoming a prophage), the bacteria may acquire new phenotypic traits coded directly by the phage DNA. This is termed [[Methods Of Genetic Transfer in Bacteria#Lysogenic Conversion|lysogenic conversion]]. Many important bacterial toxins are transmitted this way.

> **Mnemonic for Phage-Coded Toxins: "ABCDE"**
> *   **A** = ShigA-like toxin (produced by Enterohemorrhagic E. coli)
> *   **B** = [[Botulinum toxin]] (types C and D)
> *   **C** = Cholera toxin
> *   **D** = [[Diphtheriae toxin|Diphtheria toxin]]
> *   **E** = Erythrogenic toxin (produced by [[Streptococcus pyogenes]])

---

### 3. Conjugation
**Conjugation** is the transfer of genetic material through direct cell-to-cell contact. It is the most common method for the horizontal spread of antibiotic resistance among bacteria. 

*   **Mechanism**: A donor (male) bacterium produces a sex pilus that attaches to a receptor on a recipient (female) bacterium, forming a conjugation tube or cytoplasmic bridge. DNA is transferred via a rolling-circle mechanism. 
*   **Plasmids**: The transfer is governed by a conjugative plasmid (an extrachromosomal genetic element). The most well-known is the F plasmid (fertility factor).

#### Types of Conjugal Mating

| Mating Type | Donor Cell Status | Transferred Material | Recipient Cell Status Post-Mating |
| :--- | :--- | :--- | :--- |
| **F+ × F-** | Contains free F plasmid | Single strand of the F plasmid | Becomes **F+** (acquires the plasmid) |
| **Hfr × F-** | F plasmid is integrated into the bacterial chromosome | Part of the F plasmid + part of the chromosomal DNA | Remains **F-** (rarely receives the entire F factor) but acquires new chromosomal genes |
| **F' × F-** | Contains an F' plasmid (F factor that imprecisely excised and carries some chromosomal genes) | F' plasmid (F factor + adjacent chromosomal DNA) | Becomes **F'** (merodiploid for the transferred chromosomal genes) |

> [!warning] Diagram Alert
> conjugation tube formation and plasmid transfer between F+ and F- cells

#### Clinical Significance: Resistance (R) Plasmids
R plasmids are conjugative plasmids that carry genes coding for antibiotic resistance (e.g., beta-lactamase production). An R plasmid typically consists of two components:
1.  **Resistance Transfer Factor (RTF)**: Contains genes essential for [[conjugation]] (like sex pilus formation).
2.  **Resistance determinant (r)**: Contains the genes conferring resistance to specific antimicrobial agents.
Through conjugation, R plasmids can rapidly spread multi-drug resistance across different bacterial species.

---

### 4. Transposition (Jumping Genes)
While not a method of cell-to-cell transfer, **transposition** is highly relevant to microbial genetics. Transposons or mobile genetic elements are segments of DNA capable of moving from one location to another (e.g., from bacterial chromosome to plasmid, or vice versa).
*   They act in a "cut-and-paste" or "copy-and-paste" manner using the enzyme transposase.
*   They often carry genes coding for toxins or [[drug resistance]], facilitating their insertion into conjugative plasmids which can then be transferred horizontally to other cells.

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
