---
status: pending
tags: []
subject: Microbiology
topic: Microbial Genetics
up: 70
---

# Transduction

### Transduction in Bacterial Genetics

Transduction is a major mechanism of horizontal gene transfer in which a bacteriophage (a virus that infects bacteria) acts as a vector to transfer genetic material from a donor bacterium to a recipient bacterium. 

#### Types of Transduction
There are two primary modes of transduction, determined by the life cycle of the bacteriophage involved:

**1. Generalized Transduction**
*   **Mediator:** Virulent (lytic) [[bacteriophages]].
*   **Mechanism:** During the assembly phase of the viral lytic cycle, the viral packaging machinery accidentally incorporates a fragmented piece of the host bacterial DNA into the phage head instead of the viral genome.
*   **Gene Transfer:** Because the packaging error is completely random, *any* bacterial gene from the donor cell has an equal probability of being transferred to the recipient cell.
*   **Outcome:** When this defective transducing particle infects a new cell, it injects the donor bacterial DNA. This can lead to either stable gene transfer (if the DNA integrates into the recipient's chromosome) or abortive transduction (if the DNA survives but fails to integrate and is eventually lost).

**2. Specialized (Restricted) Transduction**
*   **Mediator:** Temperate bacteriophages undergoing a lysogenic cycle.
*   **Mechanism:** The phage DNA seamlessly integrates into the host bacterial chromosome and exists as a dormant prophage. Upon induction (e.g., by environmental stress), the prophage excises itself to initiate a lytic cycle. Occasionally, an imprecise crossover event occurs during this excision, causing the bacteriophage to accidentally take a specific adjacent segment of the host bacterial DNA while leaving behind a piece of its own viral DNA. 
*   **Gene Transfer:** Only specific bacterial genes—those located immediately adjacent to the prophage integration site—can be transferred (e.g., the *gal* or *bio* genes in *[[Escherichia coli]]*).

> [!warning] Diagram Alert
> Flowchart illustrating the step-by-step mechanism of both generalized and restricted transduction, showing a bacteriophage infecting a bacterial cell, DNA packaging errors versus imprecise prophage excision, and subsequent infection of a new recipient bacterial cell

#### Comparison of Transduction Types

| Feature | Generalized Transduction | Specialized (Restricted) Transduction |
| :--- | :--- | :--- |
| **Phage Life Cycle** | Lytic (virulent) | Lysogenic (temperate) |
| **Error Step** | Defective packaging during viral assembly | Imprecise excision of the prophage |
| **DNA Transferred** | Any random bacterial gene | Only specific, adjacent bacterial genes |
| **Viral DNA Presence**| The transducing particle contains only bacterial DNA | The transducing particle contains both viral and bacterial DNA |

#### Clinical Significance of Transduction

**1. Transfer of Antimicrobial Resistance**
Transduction plays a critical role in the dissemination of [[Enterococcal infections#Antimicrobial Resistance|antimicrobial resistance]] in the clinical setting. It is the most common mode of spreading plasmid-mediated antibiotic resistance among strains of *[[Staphylococcus aureus]]*.

**2. Lysogenic Conversion (Phage-Coded Toxins)**
When a temperate bacteriophage infects a bacterium and incorporates its DNA, the bacterium can acquire new pathogenic traits dictated by the phage genome. This phenomenon is known as [[Methods Of Genetic Transfer in Bacteria#Lysogenic Conversion|lysogenic conversion]] and is primarily responsible for the production of several highly lethal [[bacterial exotoxins]].

> **Mnemonic for Phage-Mediated Toxins:** 
> Remember the first five letters of the alphabet: **ABCDE**
> *   **A** = **A**-like Toxin (Shiga-like toxin of *Escherichia coli* / EHEC and Streptococcus pyrogenic exotoxin A)
> *   **B** = **B**otulinum toxin (Types C and D from *[[Clostridium botulinum]]*)
> *   **C** = **C**holera toxin (from *[[Vibrio cholerae]]*)
> *   **D** = **D**iphtheria toxin (from *[[Corynebacterium diphtheriae]]*)
> *   **E** = **E**rythrogenic toxins (Types A and C from *[[Streptococcus pyogenes]]*, causing [[Streptococcal infections|Scarlet fever]])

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
