---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 365
---

# Complement Receptors

Complement receptors are specialized cell-surface proteins expressed on various host cells that interact with the active fragments of complement proteins generated during the complement cascade. They play a pivotal role in bridging the [[innate immunity]] and [[acquired immunity]] by mediating cellular responses such as [[Phagocytosis|phagocytosis]], clearance of immune complexes, and cell activation.

> [!warning] Diagram Alert
> Flowchart showing the binding of specific complement split products (C3b, C3d, C5a) to their respective complement receptors on different host cells (RBCs, B cells, macrophages)

### Classification and Properties of Complement Receptors

The human immune system utilizes several distinct complement receptors distributed across different cell lineages. Their specific ligands, cellular distribution, and primary immunological functions are detailed below:

| Receptor Name | Alternative Designation | Complement Ligands | Cellular Distribution | Primary Functions |
| :--- | :--- | :--- | :--- | :--- |
| **CR1** | CD35 | C3b, C4b | [[Red Cells\|Red blood cells]] (RBCs), phagocytes, and all blood cells | Regulates the complement pathway by inhibiting C3 convertase; facilitates the removal of immune complexes. |
| **CR2** | CD21 | C3d, C3dg | [[B cells]], [[T cells]], Follicular dendritic cells | Forms a critical part of the B cell co-receptor complex; involved in generating humoral immune responses. |
| **CR3** & **CR4** | - | iC3b | Phagocytes | Promotes opsonization and enhances phagocytosis of complement-coated microbes. |
| **CR3a**, **CR4a**, **CR5a** | - | C3a, C4a, C5a | Mast cells, [[Basophils]] | Bind anaphylatoxins to trigger degranulation and the release of inflammatory mediators like [[histamine]]. |

### Major Effector Functions

**1. Clearance of Immune Complexes**
Soluble immune complexes (Ag-Ab complexes) generated in the circulation are marked by the complement system. These complexes become coated with C3b. The CR1 receptors present on the surface of Red blood cells bind to these C3b-coated complexes. The RBCs act as transport vehicles, carrying the immune complexes through the bloodstream to the liver and [[spleen]]. Here, local [[macrophages]] strip and phagocytose the complexes while leaving the RBC intact.

**2. Complement-Mediated Opsonization**
Pathogens coated with complement fragments (like C3b and its inactive form iC3b) are strongly recognized by CR1, CR3, and CR4 receptors distributed on phagocytes (such as [[Leukocyte Classification#Neutrophils|neutrophils]] and macrophages). This receptor-ligand interaction greatly enhances the engulfment and intracellular destruction of the microbe.

**3. Induction of Inflammatory Responses**
The complement by-products C3a, C4a, and C5a are potent anaphylatoxins. They bind directly to their respective receptors (**CR3a**, **CR4a**, **CR5a**) located on mast cells and basophils. This binding stimulates receptor-mediated cellular degranulation, releasing histamine and other mediators that increase vascular permeability and induce vasoconstriction, driving an acute [[Termination of Acute Inflammatory Response|inflammatory response]].

**4. Enhancement of Humoral Immunity**
CR2 is highly expressed on [[B lymphocytes]] and follicular dendritic cells. By binding to the C3d fragment of complement that is attached to a target [[antigen]], CR2 functions as a vital B cell co-receptor, lowering the threshold required for B cell activation and significantly amplifying the humoral immune response.

### Clinical Pearl: Microbial Evasion and Exploitation

**Viral Exploitation of CR2 (CD21):**
Certain pathogens have evolved to exploit complement receptors to gain entry into host cells. The classic example is the **[[Epstein-Barr virus]] (EBV)**. EBV specifically targets and infects B lymphocytes and pharyngeal epithelial cells by attaching directly to the **CR2** (**CD21**) receptor on the host cell membrane. 

*Mnemonic for EBV & CR2:*
> **"At 21, you go to the B-club to catch EBV"**
> *Translation:* **CD21** (which is **CR2**) is found on **B-cells** and serves as the receptor for **E**pstein-**B**arr **V**irus.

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
