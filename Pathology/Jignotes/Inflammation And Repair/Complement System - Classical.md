---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 58
---

# Complement System - Classical

### Overview of the Complement System

The [[complement system]] consists of a collection of over 20 [[plasma proteins]] and their membrane receptors that function primarily in host defense against microbes and in pathologic [[inflammatory reactions]]. These proteins, synthesized largely in the liver, are numbered C1 through C9 and circulate in inactive forms. The cascade is a critical bridge linking [[innate immunity]] and [[adaptive immunity]]. 

The most critical step in complement activation is the proteolysis of the third and most abundant component, C3. While there are three major pathways of activation (classical, alternative, and lectin), the classical pathway is strictly dependent on antibodies, tying it directly to the adaptive immune response.

### Activation of the Classical Pathway

The classical pathway is initiated by the formation of an antigen-antibody complex. 

1. **Initiation:** The pathway is triggered when the C1 complex binds to the Fc portion of an antibody. This requires specific [[immunoglobulins]], primarily [[IgM]] or [[IgG]], that are already bound to an [[antigen]] (such as a microbial surface).
2. **Formation of C3 Convertase:** The binding of C1 activates its enzymatic activity, leading to the sequential cleavage of downstream proteins. This culminates in the formation of an enzyme known as C3 convertase.
3. **Cleavage of C3:** C3 convertase splits the abundant C3 protein into two functionally distinct fragments:
   *   **C3a:** Released into the surrounding fluid to act as a soluble inflammatory mediator.
   *   **C3b:** Becomes covalently attached to the cell surface or the molecule where complement is being activated.
4. **Formation of C5 Convertase:** The bound C3b joins with the previously generated fragments to form C5 convertase.
5. **Cleavage of C5:** C5 convertase cleaves the C5 protein to release C5a into the microenvironment and leaves C5b attached to the cell surface.
6. **Assembly of MAC:** The attached C5b acts as a docking site for the late complement components (C6, C7, C8, and multiple molecules of C9). Together, these assemble into the membrane attack complex (MAC).

> [!warning] Diagram Alert
> flowchart showing the sequence of the classical complement pathway from antigen-antibody binding to the formation of the membrane attack complex

### Effector Functions in Inflammation and Repair

The cleavage products generated during the classical pathway cascade execute powerful biological functions that drive [[acute inflammation]] and cellular destruction.

| Effector Function | Mediating Complement Proteins | Mechanism of Action |
| :--- | :--- | :--- |
| **Vascular Permeability and Vasodilation** | C3a, C4a, C5a | Act as anaphylatoxins by stimulating the release of [[histamine]] from mast cells and [[basophils]]. |
| **Chemotaxis and Leukocyte Activation** | C5a | Acts as a potent chemoattractant for [[Leukocyte Classification#Neutrophils\|neutrophils]], [[monocytes]], [[Neutrophil Structure and Function\|eosinophils]], and basophils, recruiting them to the site of injury. |
| **Opsonization and [[Phagocytosis]]** | C3b, iC3b | Coats the surface of microbes (acts as an opsonin); recognized by specific receptors on [[macrophages]] and neutrophils, highly augmenting phagocytosis. |
| **Cell Lysis** | C5b-9 | Drills structural pores into the [[cell membrane]] of microbes, disrupting ion balance and causing osmotic lysis. Crucial for defense against encapsulated bacteria like Neisseria. |

### Role in Immunopathology

While normally protective, inappropriate activation of the classical pathway mediates severe tissue damage in several [[autoimmune diseases]].
*   **[[Type II Hypersensitivity]]:** Antibodies bind to fixed intrinsic tissue antigens (e.g., [[Goodpasture syndrome]]), triggering classical complement activation, [[leukocyte recruitment]], and direct tissue destruction.
*   **[[Hypersensitivity|Type III Hypersensitivity]]:** Circulating immune complexes deposit in vascular beds (e.g., [[Systemic lupus erythematosus]], poststreptococcal glomerulonephritis), activating the classical pathway. The generated C5a recruits destructive neutrophils, leading to fibrinoid necrosis and [[vasculitis]].

### High-Yield Memory Aids

**Mnemonic for Complement Functions:**
*   **C3b** = **B**inds **B**acteria (Acts as an opsonin to **b**ring microbes to macrophages).
*   **C5a** = **A**ttracts cells (Potent chemotaxis for neutrophils).
*   **A**naphylatoxins all end in "**a**" = C3**a**, C4**a**, C5**a** (Cause mast cell degranulation).
*   **MAC** (Membrane Attack Complex) = Created by the late components C5b through C9 (Makes A Channel).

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
