---
status: pending
tags: []
subject: Physiology
topic: The Cell And Its Functions
up: 23
---

# Nucleus, nuclear membrane, and nucleolus

### Nucleus

The nucleus is the highly specialized control center of the [[Nucleus, nuclear membrane, and nucleolus|eukaryotic cell]], serving as the primary repository for the cell's genetic material. It directs all cellular activities, including metabolism, growth, and reproduction.

**Key Functions:**
*   **Genetic Storage and Transfer:** Stores and transfers hereditary information from one generation to the next. 
*   **Regulation of Cellular Functions:** Controls cellular metabolic reactions and determines the characteristics of cellular proteins (including structural proteins and intracellular enzymes) through gene expression.
*   **Cell Reproduction:** Coordinates and promotes cell replication through [[mitosis]].

**Structural Organization of Genetic Material:**
*   The interior of the nucleus contains a skeleton of fine filaments attached to the nuclear membrane.
*   The human genome is organized into 46 [[chromosomes]] (22 pairs of autosomes and 1 pair of sex chromosomes) in all somatic cells, whereas gametes contain only 23 chromosomes.
*   The incredibly long DNA strands (approximately 2 meters in length per cell) are highly packaged to fit inside the nucleus. 
*   [[DNA]] wraps around a core of histone proteins to form fundamental repeating structural units called nucleosomes (often described as "beads on a string"). 
*   This entire complex of DNA and [[Protein|proteins]] is known as chromatin. During the interphase period between cell divisions, chromatin appears as a darkly staining, dispersed material. During mitosis, it condenses into highly structured, visible chromosomes.

> [!warning] Diagram Alert
> A schematic of the nucleus showing the nuclear envelope, nuclear pores, nucleoplasm, chromatin network, and the densely stained nucleolus

### Nuclear Membrane (Nuclear Envelope)

The nuclear membrane, or nuclear envelope, forms the physical boundary that separates the nucleoplasm from the [[cytoplasm]]. 

**Structure and Relationships:**
*   It consists of two separate, distinct lipid bilayer membranes (an outer nuclear membrane and an inner nuclear membrane).
*   The outer membrane is physically continuous with the membranes of the [[endoplasmic reticulum]] (ER).
*   The space between the two membrane folds is called the perinuclear cistern, which is continuous with the space inside the endoplasmic reticulum.

**Nuclear Pore Complexes and Transport:**
*   The nuclear envelope is naturally permeable only to small molecules, but it is penetrated by thousands of nuclear pore complexes.
*   Each nuclear pore complex possesses an eightfold symmetry and is composed of approximately 100 different proteins organized to form a transport tunnel.
*   While the outer diameter of a pore is roughly 100 nanometers, the attachment of protein complexes restricts the functional central opening to about 9 nanometers. 
*   Despite this size restriction, the pores are large enough to allow molecules up to an approximate molecular weight of 44,000 to pass through with reasonable ease.
*   **Regulated Transport:** The highly controlled movement of larger substances across the nuclear envelope is mediated by specific transport proteins:
    *   **Importins:** Facilitate the movement of substances into the nucleus.
    *   **Exportins:** Facilitate the movement of substances out of the nucleus (e.g., [[Transcription|messenger RNA]]).

### Nucleolus

The nucleolus is a prominent, densely staining structure found within the nucleus. Unlike most [[Organization of the cell#Intracellular Organelles|intracellular organelles]], the nucleolus does not have a limiting membrane. 

**Characteristics and Functions:**
*   It is essentially an accumulation of large amounts of ribosomal RNA (rRNA) and proteins (specifically those types found in [[ribosomes]]). 
*   **Ribosome Synthesis:** The nucleolus is the primary site for the synthesis and assembly of ribosomes, which are the molecular machines responsible for protein synthesis. 
*   The formation of the nucleolus begins when specific [[Gene|genes]] within the DNA dictate the transcription of ribosomal RNA. This RNA is stored in the nucleolus and then transported to the cytoplasm to assemble mature ribosomes.
*   **Dynamic Size:** A cell may contain one or several nucleoli. They are most prominent and numerous in actively growing cells. The nucleolus enlarges considerably when a cell is actively synthesizing proteins. 

*Mnemonic to remember nuclear components: **N-E-R-D***
*   **N**uclear envelope (protects the nucleus)
*   **E**xportins/Importins (transport through pores)
*   **R**ibosome factory (Nucleolus)
*   **D**NA / Chromatin (genetic blueprint)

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
