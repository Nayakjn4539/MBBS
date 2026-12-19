---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 500
---

# Antigen

### **Definition and Core Concept**

An **Antigen** is any foreign substance or molecule that is recognized by the immune system, specifically by binding to specific receptors on **[[B Lymphocytes]]** or **[[T Lymphocytes]]**, thereby eliciting an immune response. 

### **Determinants of Antigenicity**
For a substance to be highly antigenic (capable of inducing a strong immune response), it must possess certain stereochemical characteristics:

*   **High Molecular Weight:** The substance usually must have a high molecular weight, typically **8000 Daltons or more**.
*   **Chemical Nature:** **[[Protein|Proteins]]** and **Large Polysaccharides** are almost always highly antigenic due to their complex, three-dimensional structures.
*   **Epitopes (Antigenic Determinants):** The process of antigenicity depends on regularly recurring molecular groups on the surface of the large antigen molecule. These specific, restricted regions are called epitopes, and they represent the exact binding sites recognized by the **[[Antibodies]]** or the **T-cell receptors**.

### **Antigen Recognition by Lymphocytes**
The immune system uses two entirely different mechanisms to recognize antigens based on the type of lymphocyte involved:

| Lymphocyte Type | Mechanism of Antigen Recognition |
| :--- | :--- |
| **B Lymphocytes** | Can bind *directly* to the intact, unprocessed antigen via their surface receptors. No intermediary cell is required for initial recognition. |
| **T Lymphocytes** | Cannot recognize intact, free antigens. The antigen must first be ingested, processed, and presented as a **Peptide Fragment** bound to an **MHC Molecule** on the surface of an **[[Antigen Presenting Cells\|Antigen-Presenting Cell]]** (APC). |

### **Antigen Processing and Presentation**
To activate **[[Cellular Immunity]]**, an antigen must be properly processed and presented to immunocompetent T cells. This is handled primarily by professional **[[Antigen Presenting Cells|Antigen-Presenting Cells]]** (such as **[[Macrophages]]** and **[[Dendritic Cells]]**).

> [!warning] Diagram Alert
> Flowchart detailing the steps of antigen phagocytosis, partial digestion into peptide fragments inside a vesicle, fusion with MHC-II molecules, and incorporation of the complex into the cell membrane of an Antigen-Presenting Cell

**Steps of Antigen Presentation:**
1.  **Phagocytosis:** The APC engulfs the foreign antigen.
2.  **Partial Digestion:** The antigen is broken down into specific **Peptide Fragments** inside an intracellular vesicle.
3.  **Synthesis and Fusion:** The APC synthesizes **MHC II molecules** in the endoplasmic reticulum. The vesicle containing these molecules fuses with the vesicle containing the digested antigen fragments.
4.  **Binding:** The peptide fragments attach to the newly synthesized MHC II molecules.
5.  **Exocytosis:** The fused vesicle undergoes exocytosis, which incorporates the **MHC-Antigen Complex** directly into the cell membrane of the APC.
6.  **Presentation:** The APC circulates or migrates to lymphatic tissue, where the MHC-Antigen complex transiently joins a complementary **T-cell receptor**, forming an **Immunologic Synapse** that activates the T cell.

### **Role of Major Histocompatibility Complex (MHC) in Antigen Presentation**
The **[[Major Histocompatibility Complex]]** antigens are cell-surface proteins essential for the presentation of peptide fragments to T cells. They dictate which type of T cell responds to the antigen.

| Feature | **MHC I Antigen** | **MHC II Antigen** |
| :--- | :--- | :--- |
| **Cellular Distribution** | Present on the cell membranes of *all nucleated body cells* (except **Red Blood Cells**). | Present exclusively on **Antigen-Presenting Cells**, **Thymus Cells**, and activated T cells. |
| **Peptide Size Bound** | Picks up smaller **Peptide Fragments** (8-10 amino acids). | Picks up larger **Peptide Fragments** (13-17 amino acids). |
| **Target Lymphocyte** | Presents antigens to **Cytotoxic T cells** (CD8+). | Presents antigens to **[[Helper T cells]]** (CD4+). |

*Mnemonic for MHC-T Cell Matching:* 
**The Rule of 8**
*   **MHC I** Ã— **CD8** = 8
*   **MHC II** Ã— **CD4** = 8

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
