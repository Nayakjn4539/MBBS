---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 717
---

# Histones

Histones are highly conserved, low-molecular-weight basic proteins found in the nuclei of eukaryotic cells. They play a critical role in the packaging and structural organization of DNA into Chromatin and [[Chromosomes]], and act as major regulators of [[Control of gene expression and biochemical activity|Gene expression]] through epigenetic modifications.

### Core Characteristics of Histones
*   **Amino Acid Composition**: They possess an unusually high concentration of positively charged basic amino acids, primarily **[[Arginine]]** and **[[Lysine]]**. 
*   **Electrostatic Interaction**: The positive charge of these amino acids forms strong ionic bonds with the negatively charged Phosphate backbone of DNA.
*   **Synthesis**: Histone synthesis occurs in the [[Cytoplasm]] during the S-phase of the [[Cell cycle]] and is tightly coupled with [[DNA replication]]. Once synthesized, they migrate to the [[Nucleus]]. When DNA synthesis ceases, histone synthesis also stops.
*   **Isoelectric pH**: They have a highly alkaline isoelectric pH.

### Classification of Histones
There are 5 major classes of histones based on their amino acid composition and structural role:

| Histone Class | Type | Amino Acid Enrichment | Key Structural Role |
| :--- | :--- | :--- | :--- |
| **H1** | Linker Histone | Lysine | Binds to linker DNA; loosely attached; facilitates higher-order chromatin packing. |
| **H2A** | Core Histone | Lysine | Forms dimers with H2B in the nucleosome core. |
| **H2B** | Core Histone | Lysine | Forms dimers with H2A in the nucleosome core. |
| **H3** | Core Histone | Arginine | Forms a tetramer with H4 in the nucleosome core. |
| **H4** | Core Histone | Arginine | Forms a tetramer with H3 in the nucleosome core. |

*Note: The protein part of [[Hemoglobin]], globin, is considered an atypical histone having a predominance of [[Histidine]] and Lysine instead of arginine.*

### Structural Organization: The Nucleosome
The [[Nucleosome]] is the fundamental structural and functional unit of Chromatin. 
*   **Histone Octamer**: Forms the core of the nucleosome. It is composed of two (H2A-H2B) dimers interacting with one (H3-H4)2 tetramer.
*   **DNA Wrapping**: A segment of double-stranded DNA (approx. 146-150 base pairs) wraps around the outside of the histone octamer nearly twice (exactly 1.75 turns).
*   **Linker Region**: Adjacent nucleosomes are separated by a short segment of *linker DNA* (like "beads on a string"). Histone H1 is located in this linker region, sealing the DNA entry/exit points and helping to condense the structure into a 30-nm chromatin fiber (solenoid).

> [!warning] Diagram Alert
> diagram showing dna wrapping around a histone octamer to form a nucleosome and the position of the linker histone h1

### Histone Modifications (The Histone Code)
Histones are subjected to extensive dynamic post-translational modifications (PTMs) that form the basis of **Epigenetics**. These modifications, often collectively called the *Histone Code*, typically occur on the amino-terminal tails of the histones that protrude from the nucleosome core.

#### 1. Histone Acetylation and Deacetylation
This is the most common and best-understood epigenetic modification, occurring on the Lysine residues.
*   **Acetylation**: Catalyzed by **Histone Acetyl Transferase** (HAT). It *neutralizes* the positive charge of the histone tail, decreasing its electrostatic affinity for the negatively charged DNA. This opens up the chromatin structure (**Permissive chromatin** or **Euchromatin**), allowing transcription factors to access the DNA, leading to **gene activation**.
*   **Deacetylation**: Catalyzed by **Histone Deacetylase** (HDAC). It restores the positive charge, tightening the DNA-histone interaction and creating **Repressive chromatin** (**Heterochromatin**), which leads to **gene silencing**.

> **Mnemonic:** 
> **A**cetylation = **A**ctivation (Opens up DNA)
> **D**eacetylation = **D**eactivation (Closes DNA)

#### 2. Other Important Histone Modifications
| Modification Type | Target Residues | Major Functional Effect |
| :--- | :--- | :--- |
| **[[Post Transcriptional Processing\|Methylation]]** | Lysine, Arginine | Generally causes **repression of gene transcription** (though specific site methylation can sometimes activate). |
| **Phosphorylation** | [[Serine]], Threonine | Associated with **condensation of chromosomes** (e.g., H1 phosphorylation during the replication cycle/mitosis). |
| **ADP-ribosylation** | Glutamate, Arginine | Plays an important role in **DNA repair**. |
| **Sumoylation** | Lysine | Addition of small ubiquitin-related modifier (SUMO); generally causes **transcriptional repression** and heterochromatic silencing. |
| **Ubiquitination** | Lysine | Can be associated with either **gene activation** or **repression** depending on the context. |

### Clinical and Pharmacological Significance
*   **Cancer and Epigenetic Therapy**: Aberrations in chromatin remodeling and abnormal patterns of histone modification are hallmarks of various cancers. Because these epigenetic changes are reversible, they are prime targets for pharmacologic intervention.
*   **HDAC Inhibitors**: Drugs like Vorinostat and Valproic acid inhibit Histone Deacetylase, promoting the transcription of tumor suppressor genes that have been improperly silenced in Neoplastic cells.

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
