---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 43
---

# Chemokines

### Chemokines in Inflammation

Chemokines are a family of small (8–10 kD) [[Protein|proteins]] that function primarily as highly specific chemoattractants for various types of [[Functions of Blood\|leukocytes]] during the process of [[inflammation]] and [[tissue repair]].

#### Structural Classification
They are classified into four major groups based on the structural arrangement of the conserved cysteine residues within the mature protein.

**1. a-chemokines (or C-X-C chemokines)**
*   **Structure:** One amino acid residue separates the first two conserved cysteine residues.
*   **Key Example:** Interleukin-8 (IL-8).
*   **Sources:** Secreted by activated [[macrophages]], [[Mechanisms maintining Fluidity of Blood|endothelial cells]], and other tissue cells.
*   **Primary Target:** Strongly chemotactic for [[Leukocyte Classification#Neutrophils|neutrophils]].

**2. b-chemokines (or C-C chemokines)**
*   **Structure:** The first two conserved cysteine residues are located adjacent to each other.
*   **Key Examples:** Macrophage chemoattractant protein-1 (MCP-1), Eotaxin, Macrophage inflammatory protein-1a (MIP-1a), and RANTES (Regulated on Activation, Normal T cell Expressed and Secreted).
*   **Primary Target:** Chemotactic for [[monocytes]], [[Neutrophil Structure and Function|eosinophils]], [[basophils]], and [[lymphocytes]]. *(Note: They generally do not attract neutrophils).*

**3. g-chemokines (or C chemokines)**
*   **Structure:** Lack the first and third (they have only two of the standard four) conserved cysteine residues.
*   **Key Example:** Lymphotactin.
*   **Primary Target:** Specific chemoattractant for lymphocytes.

**4. CX3C chemokines (or Delta chemokines)**
*   **Structure:** Contain three amino acid residues between the first two cysteine residues.
*   **Key Example:** Fractalkine.
*   **Primary Target:** Chemotactic for monocytes and [[T Cells|T-cells]].

> [!warning] Diagram Alert
> flowchart showing the four structural classifications of chemokines based on the arrangement of their N-terminal cysteine residues

#### Summary of Chemokine Classes and Their Targets

| Chemokine Class | Alternate Name | Key Examples | Primary Target Leukocytes |
| :--- | :--- | :--- | :--- |
| **C-X-C** | a-chemokines | IL-8 | Neutrophils |
| **C-C** | b-chemokines | MCP-1, Eotaxin, MIP-1a, RANTES | Monocytes, eosinophils, basophils, lymphocytes |
| **C** | g-chemokines | Lymphotactin | Lymphocytes |
| **CX3C** | Delta chemokines | Fractalkine | Monocytes, T-cells |

> **Mnemonic for Chemokine Targets!**
> *   **CXC** targets **C**rucial e**X**terminator **C**ells (**Neutrophils** via IL-8).
> *   **CC** targets a **C**ool **C**ellular mix (**Monocytes** via MCP-1, **Eosinophils** via Eotaxin, and Macrophages via MIP-1a).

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
