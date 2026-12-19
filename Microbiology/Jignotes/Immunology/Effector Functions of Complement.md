---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 364
---

# Effector Functions of Complement

The [[complement system]] exerts its physiological effects via various complement by-products and the membrane attack complex (MAC) generated during its activation. These downstream effects are collectively referred to as the effector functions of complement, which profoundly augment the innate and acquired immune response.

> [!warning] Diagram Alert
> Flowchart summarizing the 5 major effector functions of complement: Target Cell Lysis, Opsonization, Inflammation, Clearance of Immune Complexes, and Viral Neutralization

#### 1. Target Cell Lysis (Cytolysis and Bacteriolysis)
*   This function is mediated by the **membrane attack complex (MAC)**, which is formed by the assembly of terminal complement factors **C5b**, **C6**, **C7**, **C8**, and **C9** (forming the **C5b-9** complex).
*   The MAC inserts into the target cell membrane, creating trans-membrane pores or channels (approximately 100 Angstroms in diameter).
*   The formation of these pores disrupts the osmotic integrity of the cell membrane, allowing the free passage of ions and water into the cell. This ultimately leads to cell swelling, lysis, and cell death.
*   **Target cells:** Bacteria (especially gram-negative bacteria like *Neisseria*), enveloped viruses, damaged host cells, and tumor cells.

#### 2. Opsonization (Enhanced Phagocytosis)
*   Specific complement fragments, most notably **C3b** (and to a lesser extent C4b), act as potent **opsonins**.
*   These fragments securely coat the surface of microbes.
*   Phagocytic cells, such as **[[macrophages]]** and **[[Leukocyte Classification#Neutrophils|neutrophils]]**, possess specific surface receptors—such as **complement receptor 1 (CR1)**—that recognize and bind to the C3b coated on the microbial surface.
*   This receptor-ligand interaction significantly enhances the engulfment and intracellular destruction of the pathogen via **[[Phagocytosis|phagocytosis]]**.

#### 3. Inflammatory Response (Anaphylatoxins and Chemotaxis)
*   **Anaphylatoxins:** The smaller cleavage by-products **C3a**, **C4a**, and **C5a** function as potent **anaphylatoxins**.
    *   They bind to surface receptors on **mast cells** and **[[basophils]]**, inducing rapid degranulation.
    *   Degranulation releases **[[histamine]]** and other inflammatory mediators, leading to smooth muscle contraction, vasoconstriction, and increased vascular permeability.
*   **Chemotaxis:** **C5a** (and to some extent C3a) acts as a strong chemoattractant.
    *   It establishes a chemical gradient that directs the migration of inflammatory cells, predominantly **neutrophils** and **macrophages**, to the site of infection or immune complex deposition.
*   *Note:* The unbound **C567** complex also has chemotactic and leukocyte-activating properties. Furthermore, a **C2** cleavage fragment possesses kinin-like activity that increases vascular permeability.

#### 4. Clearance of Immune Complexes
*   The complement system plays a vital role in the safe removal of circulating **antigen-antibody complexes** (immune complexes), preventing their deposition in host tissues which could otherwise lead to tissue damage via Type III hypersensitivity reactions.
*   Soluble immune complexes in the circulation are coated with **C3b**.
*   These C3b-coated complexes bind directly to **complement receptor 1 (CR1)** present on the surface of circulating erythrocytes (**[[Red Cells|RBCs]]**).
*   The RBCs transport the bound immune complexes to the liver and spleen.
*   In these reticuloendothelial organs, local phagocytes cleanly strip off and phagocytose the immune complexes, leaving the RBCs intact to return safely to systemic circulation.

#### 5. Viral Neutralization
*   Complement components play a crucial role in the neutralization of viruses.
*   This occurs through multiple mechanisms, including facilitating phagocytosis via opsonization, promoting the direct lysis of enveloped viruses by the MAC, or physically blocking viral attachment and entry into host cells.

---

### Summary of Complement Components and their Roles

| Complement Component | Primary Effector Function | Mechanism / Target |
| :--- | :--- | :--- |
| **C5b-9** (MAC) | Cell Lysis | Forms transmembrane pores leading to osmotic lysis of target cells. |
| **C3b**, **C4b** | Opsonization & Immune Clearance | Binds to CR1 on phagocytes to trigger engulfment, and on RBCs for clearance. |
| **C3a**, **C4a**, **C5a** | Inflammatory Response | Acts as anaphylatoxins triggering mast cell degranulation and histamine release. |
| **C5a**, **C567** | Chemotaxis | Chemically attracts neutrophils and macrophages to sites of infection. |

---

**Mnemonic to Remember Effector Functions of Complement:**
Think of a fierce Sea **C-L-I-O-N** defending the body!
*   **C** - **C**learance of immune complexes
*   **L** - **L**ysis of target cells
*   **I** - **I**nflammation (anaphylatoxins & chemotaxis)
*   **O** - **O**psonization
*   **N** - **N**eutralization of viruses

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
