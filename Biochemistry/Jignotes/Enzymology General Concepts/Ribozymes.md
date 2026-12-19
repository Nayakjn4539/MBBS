---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology General Concepts
up: 104
---

# Ribozymes

Ribozymes are specialized RNA molecules that possess catalytic (enzymatic) activity, serving as a major exception to the classical biochemical rule that all [[Enzyme|enzymes]] are [[Protein|proteins]]. 

First discovered by Thomas Cech and his colleagues, these RNA molecules adopt complex three-dimensional structures that allow them to bind substrates and catalyze specific biochemical reactions.

### Key Functions and Characteristics
*   **Target Substrates:** Ribozymes primarily act on other [[nucleic acids]], heavily regulating the cleavage (cutting) and ligation of nascent mRNA and [[tRNA]].
*   **Role in Protein Synthesis:** They are the core catalysts behind the formation of peptide bonds during [[protein biosynthesis]].
*   **Enzymatic Properties:** Like protein enzymes, ribozymes possess an active site, lower the activation energy of a reaction, and emerge unchanged after the reaction is complete.

> [!warning] Diagram Alert
> Illustration showing the secondary 3D folding structure of a ribozyme (such as a hammerhead ribozyme or RNase P), demonstrating how it binds to its target RNA substrate and catalyzes a cleavage reaction

### Important Examples of Ribozymes
| Ribozyme | Catalytic Action / Function | Associated Biological Process |
| :--- | :--- | :--- |
| **Peptidyl transferase** (e.g., 28S rRNA) | Catalyzes peptide bond synthesis between [[amino acids]] | [[Translation]] at the ribosome |
| **snRNA** (Small nuclear RNA) | Catalyzes the splicing of [[exons]] and removal of [[introns]] | Post-transcriptional modification of mRNA within the spliceosome |
| **Ribonuclease P** (RNase P) | Cleaves precursor RNA sequences | Processing and modification of tRNA |
| **[[Introns#Self-Splicing Introns\|Self-splicing introns]]** (Group I & II) | Catalyze their own excision from the primary transcript | RNA splicing and post-transcriptional modifications |
| **RNase H** | Cleaves the RNA strand in DNA-RNA hybrids | DNA replication and repair |

### Easy Memory Aid
To easily remember the major types and functions of ribozymes for exams, think of the mnemonic **RAPS**:
*   **R** - **Ribonuclease P** (and **RNase H**)
*   **A** - **Amino acid** linker (**Peptidyl transferase**)
*   **P** - **Processing** elements (**Self-splicing introns**)
*   **S** - **Spliceosome** components (**snRNA**)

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
