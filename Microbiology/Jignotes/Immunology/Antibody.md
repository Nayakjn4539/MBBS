---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 340
---


# Structure of Antibody (Immunoglobulin)

An Antibody (or immunoglobulin) is a specialized glycoprotein produced by activated [[B cells]] (plasma cells) in response to an [[antigen]]. It is capable of specifically combining with the antigen that triggered its production.

### General Structure: The "Y" Shape
The fundamental structure of an antibody molecule is a 'Y-shaped' heterodimer. It is composed of four polypeptide chains linked together by non-covalent interactions and covalent disulfide bonds.

> [!warning] Diagram Alert
> Y-shaped structure of an antibody molecule illustrating the two heavy chains, two light chains, disulfide bonds, hinge region, variable regions, and constant regions

#### 1. Polypeptide Chains
*   **Heavy chains (H chains):** 
    *   Two identical longer chains.
    *   Contain roughly 446 to 576 [[amino acids]] each.
    *   Determine the class (isotype) of the immunoglobulin.
*   **Light chains (L chains):** 
    *   Two identical shorter chains.
    *   Contain approximately 214 amino acids each.

**Types of Chains:**
*   **H chain types:** Classified into five structurally and antigenically distinct classes designated by Greek letters: **$\gamma$ (gamma), $\alpha$ (alpha), $\mu$ (mu), $\delta$ (delta), and $\epsilon$ (epsilon)**.
    *   *Mnemonic to remember Immunoglobulin classes:* **GAMED** (Ig**G**, Ig**A**, Ig**M**, Ig**E**, Ig**D**).
*   **L chain types:** Exist in two forms: **Kappa ($\kappa$)** and **Lambda ($\lambda$)**.
    *   An individual antibody molecule contains either two $\kappa$ chains or two $\lambda$ chains, but *never* a mixture of both.
    *   In human sera, the ratio of $\kappa$ to $\lambda$ light chains is generally 2:1 or 3:2.

#### 2. Antibody Domains
Both heavy and light chains are folded into globular regions called **domains**. Each domain contains about 110 amino acid residues and forms a loop secured by an intrachain disulfide bond.

*   **Variable region (V region):** Located at the amino-terminal (NH2) end of the chains.
    *   **$V_L$ domain:** One variable domain on the light chain.
    *   **$V_H$ domain:** One variable domain on the heavy chain.
    *   *Function:* Responsible for forming the specific **antigen binding site**. It contains highly variable sequences called **hypervariable regions** or **idiotypes**.
*   **Constant region (C region):** Located at the carboxy-terminal (COOH) end. 
    *   **$C_L$ domain:** One constant domain on the light chain.
    *   **$C_H$ domains:** Three domains ($C_H1, C_H2, C_H3$) in IgG, IgA, and IgD. Four domains ($C_H1, C_H2, C_H3, C_H4$) in IgM and IgE.
    *   *Function:* Mediates secondary biological functions (effector functions).

#### 3. Hinge Region
*   The area located between the $C_H1$ and $C_H2$ domains of the heavy chains.
*   It is rich in proline and cysteine.
*   Provides flexibility, allowing the two antigen-binding arms to move independently and bind to epitopes situated at varying distances.

---

### Functions of Immunoglobulin Fragments
When an antibody molecule interacts with its target or specific receptors, different regions handle different tasks:

*   **Fab region (Fragment antigen-binding):**
    *   Comprises the entire light chain and the $V_H$ and $C_H1$ domains of the heavy chain.
    *   *Primary Function:* Binds to the specific antigen. A simple monomeric antibody has two Fab regions, giving it a valency of two.
*   **Fc region (Fragment crystallizable):**
    *   Comprises the remaining constant domains of the heavy chains ($C_H2, C_H3$, etc.).
    *   *Primary Function:* Mediates secondary **effector functions** such as:
        *   **Fixation of [[complement system]]:** Activates the classical complement pathway leading to target cell lysis.
        *   **Cell binding:** Attaches to **Fc receptors** on various immune cells (e.g., [[macrophages]], [[Leukocyte Classification#Neutrophils|neutrophils]], [[natural killer cells]], mast cells). This mediates processes like **opsonization**, degranulation, and **antibody-dependent cellular cytotoxicity** (ADCC).
        *   **Placental transfer:** Specific Fc receptors on placental trophoblasts allow transfer of IgG across the placenta.

---

### Enzymatic Digestion of Immunoglobulins
The antibody molecule can be cleaved into distinct functional fragments using specific enzymes or chemical agents, which is highly useful in laboratory diagnostics and research.

| Digestion Method | Site of Cleavage | Resulting Fragments | Functional Characteristics |
| :--- | :--- | :--- | :--- |
| **Papain digestion** | Cleaves *above* the disulfide bridge of the hinge region | **Three fragments:** <br>• Two separate **Fab fragments**<br>• One **Fc fragment** | Fab fragments can bind antigen but cannot precipitate it. Fc fragment retains effector functions. |
| **Pepsin digestion** | Cleaves *below* the disulfide bridge of the hinge region | **One large $F(ab')_2$ fragment**<br>• The Fc portion is degraded into smaller sub-fragments. | The $F(ab')_2$ fragment has two antigen-binding sites and can still precipitate antigens, but lacks Fc effector functions. |
| **Mercaptoethanol** | Reduces specific disulfide bonds (spares peptide bonds) | **Four separate chains:**<br>• Two heavy chains<br>• Two light chains | Completely dissociates the molecule into its basic polypeptide units, destroying functional binding. |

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
