---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Virology
up: 171
Date: 2026-09-18
Time: 19:12
video link:
---

# Abnormal replication cycles in Bacteria

### Abnormal Replication Cycles of Bacteriophages

In the context of virology, viruses that infect bacteria are known as [[Bacteriophages]] (or phages). While a "normal" or classical replication cycle typically refers to the **lytic cycle** (where the virus immediately replicates and lyses the host cell to release progeny), phages often undergo alternative or "abnormal" replication cycles. These alternative cycles lead to genetic alterations in the host bacterium rather than immediate cell death. 

The major abnormal replication cycles and their consequences include **Lysogeny**, **Transduction** (packaging errors), and **Abortive Infection**.

---

#### 1. The Lysogenic Cycle (Lysogeny)
Lysogeny is an alternative replication cycle utilized by a Temperate phage. Instead of destroying the bacterial host, the viral genome integrates into the host's genetic material, establishing a latent state.

*   **Mechanism of Integration:** Upon entering the bacterial cell, the Phage DNA does not immediately initiate the synthesis of viral proteins. Instead, it covalently inserts itself into the Bacterial chromosome via a viral enzyme called Integrase.
*   **Prophage Formation:** The integrated viral DNA is referred to as a Prophage. 
*   **Replication:** As the host bacterium undergoes normal binary fission, the Prophage is replicated along with the Host genome and passed onto all progeny cells.
*   **Repression:** The lytic genes of the virus are actively turned off by a virus-encoded Repressor protein.
*   **Induction:** If the host cell experiences stress (e.g., UV irradiation, chemical damage, or nutrient depletion), the Repressor protein is cleaved. The Prophage excises itself from the Bacterial chromosome and enters the active lytic cycle, ultimately leading to cell lysis.

> [!warning] Diagram Alert
> Flowchart comparing the Lytic Cycle (phage multiplication and immediate host lysis) alongside the Lysogenic Cycle (phage DNA integration and cellular division with the prophage)

#### 2. Lysogenic Conversion (Phage Conversion)
A critical clinical consequence of the lysogenic cycle is **lysogenic conversion**. When a Prophage integrates into a Bacterium, it may bring along accessory genes that are not required for viral replication but confer a new phenotype to the host. 

Many highly virulent human pathogens are normally harmless but become toxigenic only when infected by specific temperate phages carrying toxin genes.

**Mnemonic for Phage-Mediated Exotoxins:**
**ABCDE**
*   **A** = **A** group *Streptococcus pyogenes* (Erythrogenic toxin)
*   **B** = ***B*** *otulinum toxin* (produced by *Clostridium botulinum*)
*   **C** = ***C*** *holera toxin* (produced by *Vibrio cholerae*)
*   **D** = ***D*** *iphtheria toxin* (produced by *Corynebacterium diphtheriae*)
*   **E** = ***E*** *HEC* (Shiga-like toxin produced by Enterohemorrhagic *Escherichia coli*)

| Bacterial Species | Associated Exotoxin | Clinical Disease |
| :--- | :--- | :--- |
| *Corynebacterium diphtheriae* | [[Diphtheriae toxin\|Diphtheria toxin]] | Diphtheria |
| *Clostridium botulinum* | [[Botulinum toxin]] | Botulism (Flaccid paralysis) |
| *Vibrio cholerae* | Cholera toxin | Cholera (Rice-water diarrhea) |
| *Streptococcus pyogenes* | Erythrogenic toxin | Scarlet fever, Toxic Shock Syndrome |
| *Escherichia coli* (O157:H7) | Verocytotoxin / Shiga-like toxin | Hemorrhagic colitis, HUS |

---

#### 3. Transduction (Replication and Packaging Errors)
Transduction is an abnormal replication event where a Bacteriophage accidentally packages host Bacterial DNA instead of, or in addition to, its own viral genome. When this defective phage infects a new cell, it transfers the bacterial DNA, facilitating horizontal gene transfer.

##### A. Generalized Transduction
*   **Occurs during:** The lytic cycle.
*   **Phage type:** Virulent phage or Temperate phage.
*   **Mechanism:** During viral assembly, the host's Bacterial chromosome is shattered into fragments. A random fragment of the host's [[DNA]] is mistakenly packaged into the Viral capsid instead of the Phage DNA.
*   **Result:** Any random bacterial gene (e.g., an Antibiotic resistance gene) can be transferred to a new recipient bacterium.

##### B. Specialized Transduction
*   **Occurs during:** The lysogenic cycle (specifically during induction/excision).
*   **Phage type:** Temperate phage.
*   **Mechanism:** When the Prophage attempts to excise itself from the Bacterial chromosome to initiate the lytic cycle, an imprecise excision occurs. A specific piece of bacterial DNA immediately flanking the viral integration site is accidentally excised and packaged along with the viral genome.
*   **Result:** Only specific bacterial genes located adjacent to the prophage insertion site are transferred.

> [!warning] Diagram Alert
> Diagram illustrating Generalized Transduction showing random host DNA being packaged into a phage head, next to Specialized Transduction showing a prophage excising imprecisely and taking adjacent bacterial host genes with it.

---

#### 4. Abortive Transduction (Abortive Infection)
Sometimes, the abnormal replication and transfer process results in a dead end.

*   **Mechanism:** A Bacteriophage injects a fragment of donor Bacterial DNA into a recipient cell, but the DNA fragment fails to recombine or integrate into the recipient's Chromosome.
*   **Outcome:** The DNA fragment cannot replicate on its own because it lacks an Origin of replication. It survives temporarily and may express its genes, but as the bacterial cell divides, the non-replicating DNA fragment is passed to only one daughter cell. 
*   Eventually, the genetic trait is diluted out of the bacterial population and lost.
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
