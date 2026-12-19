---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 748
---
# Termination of Translation

**Termination of translation** is the final phase of [[protein biosynthesis]], wherein the completed polypeptide chain is released from the ribosome, and the translation machinery dissociates. 

#### Stop Codons (The Termination Signals)
The process of termination is strictly dictated by specific nucleotide triplets on the mRNA known as nonsense codons, punctuator codons, or terminator codons. Under normal conditions, these codons do not code for any [[amino acid]] and have no corresponding [[tRNA]] with a matching anticodon.

**The three standard stop codons are:**
*   **UAA** (Ochre)
*   **UAG** (Amber)
*   **UGA** (Opal)

**Mnemonic to remember Stop Codons:**
*   **UAA**: **U** **A**re **A**way
*   **UAG**: **U** **A**re **G**one
*   **UGA**: **U** **G**o **A**way

##### Exceptions to the Universal Genetic Code
While terminator codons usually halt translation, special cellular circumstances or specific genomic rules can override this:
| Stop Codon | Typical Function | Exception / Recoding |
| :--- | :--- | :--- |
| **UGA** | Termination | Recoded to code for **[[Selenocysteine]]** (the 21st amino acid) in specific mammalian proteins. <br> Codes for **[[Tryptophan]]** in [[mitochondrial DNA]]. |
| **UAG** | Termination | Recoded to code for **Pyrrolysine** (the 22nd amino acid) in certain organisms. |

#### Mechanism of Termination
The termination phase occurs through a highly coordinated sequence of events at the ribosome:

1.  **Arrival at the Stop Codon:** Successive elongation cycles continue until the ribosome translocates to place a terminator codon (UAA, UAG, or UGA) into the **A site** (Aminoacyl site) of the ribosome.
2.  **Recognition by Release Factors:** Because no normal tRNA recognizes the stop codon, the A site remains free of tRNA. Instead, a specific protein called **Release factor 1** (**RF-1**) recognizes the stop codon and enters the A site. 
3.  **Complex Formation:** RF-1 associates with **Release factor 3** (**RF-3**) and **GTP** to form a termination complex. Eukaryotic organisms utilize homologous factors such as **eRF3**.
4.  **Hydrolysis:** The release factor complex interacts with **peptidyl transferase**, a ribozyme component of the large ribosomal subunit. Together, they catalyze the hydrolysis of the ester bond linking the newly synthesized polypeptide chain to the tRNA residing in the **P site** (Peptidyl site). *Note: The stop codon itself does not possess catalytic hydrolytic activity; it merely acts as a signal*.
5.  **Energy Consumption:** The hydrolytic release of the polypeptide chain is coupled with the hydrolysis of GTP to GDP.
6.  **Dissociation:** The newly synthesized polypeptide chain is freed into the cytoplasm. Subsequently, the ribosome dissociates into its constituent subunits (the 40S and 60S subunits in eukaryotes) and releases the mRNA transcript.

> [!warning] Diagram Alert
> flowchart depicting the sequence of events in translation termination including stop codon recognition in the A site and polypeptide hydrolysis at the P site

#### Clinical and Pharmacological Correlates

##### Nonsense Mutations
A **nonsense mutation** occurs when a point mutation changes a normal amino-acid-coding codon into a premature stop codon (e.g., UAC mutating to UAA). This leads to premature termination of protein synthesis, yielding a truncated and usually nonfunctional [[Protein|protein]]. 

##### Read-Through Mutations
If a normal termination codon undergoes a mutation to become a coding codon (e.g., UAA mutating to CAA), the ribosome continues translating the mRNA beyond the normal stopping point. This results in an abnormally long polypeptide chain. 
*   *Example:* **Hemoglobin Constant Spring** is an abnormal variant of alpha-globin with 172 amino acids (instead of the normal 141) caused by a read-through mutation of the normal stop codon.

##### Nonsense-Mediated Decay (NMD)
To protect the cell from the potentially toxic effects of truncated proteins caused by premature [[Termination of Translation#Nonsense Mutations|nonsense mutations]], a surveillance pathway called **nonsense-mediated decay** exists. If a ribosome halts at a premature termination codon (usually located upstream of the final exon junction), specific nucleases are triggered to degrade the defective mRNA, preventing its continued translation.

##### Pharmacological Inhibition of Translation
**Puromycin** is an antibiotic that structurally mimics an aminoacyl-tRNA. It binds to the A site of the ribosome and acts as an acceptor for the peptidyl transferase reaction. Once the growing polypeptide chain is transferred to puromycin, the resulting peptidyl-puromycin complex rapidly dissociates from the ribosome, causing premature termination of translation.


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
