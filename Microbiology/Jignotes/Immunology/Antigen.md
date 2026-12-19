---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 333
---

# Antigen

### Definitions and Key Concepts
An Antigen is defined as any substance that, when introduced into the body, evokes an immune response and specifically reacts with the final products of that response, namely [[Antibody]] or T-cell receptors. 

*   **Immunogenicity:** The ability of a substance to induce an immune response (humoral or cell-mediated). A substance fulfilling this property is technically termed an Immunogen.
*   **Antigenicity (Immunological Reactivity):** The ability of a substance to specifically combine with the final products of an immune response.
*   *Note:* All immunogens are antigens, but not all antigens are immunogens (e.g., Hapten).
*   **Epitope (Antigenic Determinant):** The smallest recognizable, immunologically active part of an Antigen that binds to a specific antibody or T-cell receptor.
*   **Paratope:** The corresponding specific binding site located on the Antibody molecule.

> [!warning] Diagram Alert
> Structure of an antigen demonstrating multiple epitopes binding to specific paratopes on different antibodies

### Classification Based on Immunogenicity
**1. Complete Antigen**
*   Substances that can induce an immune response by themselves and react specifically with the produced antibodies.

**2. Hapten (Incomplete Antigen)**
*   Low molecular weight substances that lack Immunogenicity but retain Antigenicity.
*   They cannot induce an immune response on their own.
*   They become immunogenic only when covalently linked to a larger Carrier protein, forming a Hapten-carrier conjugate.

### Antigen-Host Relationship
Based on the relationship between the antigen and the host, antigens are grouped into the following categories:

*   **Autoantigens (Self-antigens):** Belong to the host itself and are normally non-immunogenic due to [[Immunological tolerance]]. If this tolerance breaks down or self-antigens are biologically altered, they induce an immune response leading to [[Autoimmune diseases]].
*   **Alloantigens (Isoantigens):** Antigens present in some, but not all, individuals of the same species. Examples include [[Blood group antigens]] and the Human Leukocyte Antigen (HLA).
*   **Heterophile Antigens:** Closely related antigens present in the tissues of different, unrelated species. Antibodies produced against one species will cross-react with the other.
    *   *Examples:* Weil-Felix reaction (sharing of antigens between *Proteus* and *Rickettsia*) and the Paul-Bunnell test (sharing between [[Epstein-Barr virus]] and sheep erythrocytes).
*   **Organ-specific Antigens:** Antigens confined to a specific organ. Sometimes, these are shared across species (e.g., brain-specific antigens shared between man and sheep).

### Factors Influencing Immunogenicity
The ability of an antigen to generate a strong immune response depends on several factors:
*Mnemonic to remember:* **F**ast **S**hips **C**an **S**ail **G**reat **D**istances **R**egularly

*   **Foreignness:** The antigen must be recognized as "non-self". 
*   **Size:** Larger molecules (typically >10,000 Daltons) are highly immunogenic, while very small molecules are not.
*   **Chemical Nature:** [[Protein|Proteins]] are the most potent immunogens, followed by large Polysaccharides. [[Lipids]] and [[Nucleic acids]] are generally less immunogenic on their own but become immunogenic when combined with proteins.
*   **Susceptibility to tissue enzymes:** The substance must be degradable by the enzymes of Phagocytic cells into smaller peptide fragments for presentation to the immune system.
*   **Genetic Factors:** Host genetics dictate the immune response. Individuals can be responders, slow responders, or non-responders to specific antigens.
*   **Dose of Antigen:** An antigen is only immunogenic within an optimal dose range. Doses that are too high or too low may fail to elicit a response and instead lead to Immunological tolerance (immunological paralysis).
*   **Route of Administration:** Parenteral administration (injection) is generally more effective at inducing an immune response than oral or nasal routes.

### Superantigens
[[Superantigens]] are unique molecules that bypass typical antigen processing.
*   **Mechanism of Action:** They interact directly with [[Antigen Presenting Cells|Antigen-presenting cells]] (APCs) and [[T-lymphocytes]] in a non-specific manner. They bind directly to the outside of [[Major Histocompatibility Complex]] (MHC) class II molecules on APCs and the V-beta domain of the T-cell receptor.
*   **Effect:** This leads to massive, polyclonal activation of T-cells and a massive release of [[Cytokines]] (cytokine storm), causing severe systemic toxicity.
*   **Examples:** Staphylococcal enterotoxins, Toxic shock syndrome toxin (TSST), and Streptococcal pyrogenic exotoxin.
*   **Associated Diseases:** [[Toxic shock syndrome]], [[Food poisoning]], and Scalded skin syndrome.

> [!warning] Diagram Alert
> Flowchart comparing normal antigen processing and presentation via MHC II vs. direct lateral cross-linking of MHC II and TCR by a Superantigen

### Adjuvants
An Adjuvant is any substance that, when administered alongside an antigen, enhances the immunogenicity of that antigen. 
*   **Mechanism:** They delay the release of the antigen (creating a depot effect), prolong the antigenic stimulus, and stimulate [[Macrophages]].
*   **Examples:** Aluminium hydroxide, aluminum phosphate, and Freund's incomplete adjuvant.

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
