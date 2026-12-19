---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 336
---

### Factors Influencing Immunogenicity

Immunogenicity is the ability of an [[Antigen]] to induce a specific Immune response in the body. Several variables determine the potency of a molecule as an Immunogen. These can be broadly classified into Antigen-related, Host-related, and Administration-related factors.

#### Antigen-Related Factors
1. **Foreignness to the host:** This is a key factor determining Immunogenicity. The immune system normally exhibits [[Immunological tolerance]] to self-antigens, meaning an antigen must be recognized as non-self to elicit a response. Higher phylogenetic distance between the Antigen and the host results in greater Immunogenicity. 
2. **Size of the antigen:** The larger the size of the molecule, the more potent it is as an Immunogen. Molecules with a molecular weight greater than 10,000 Daltons (e.g., [[Hemoglobin]]) induce a strong Immune response. Substances with a molecular weight between 5,000 and 10,000 Daltons (e.g., [[Insulin]]) are generally poor immunogens.
3. **Chemical nature of the antigen:** [[Protein|Proteins]] are the most effective and strongest immunogens, followed by Polysaccharides. [[Lipids]] and [[Nucleic acids]] lack strong immunogenicity on their own, but they can induce a response when combined with Proteins.
4. **Structural complexity:** Simple homopolymers made up of a single amino acid usually lack Immunogenicity, while heteropolymers made of two or more different amino acids are highly immunogenic. The presence of Aromatic amino acids (such as [[Tyrosine]]) significantly increases Immunogenicity. Complex proteins with four levels of structural organization are strongly immunogenic. Conversely, Gelatin is a non-antigenic protein due to its low tyrosine content.
5. **Susceptibility to tissue enzymes:** To elicit an immune response, an antigen must be metabolizable and susceptible to degradation by the tissue enzymes of Phagocytic cells. This enzymatic breakdown is essential to expose hidden Antigenic determinants and present them to the immune system.

#### Host-Related Factors
1. **Genetic makeup of the host:** The host's genetics play a crucial role in mounting an Immune response. Based on their response to the same antigen, individuals can be classified as responders, slow responders, or non-responders.
2. **Nutritional status:** [[Integrated Child Development Services|Malnutrition]] suppresses both humoral and cellular immunity, thereby impairing the overall Immune response.
3. **Age and Hormone status:** The degree of immunity can be influenced by age, as certain infections are more common at specific life stages, and by hormonal conditions like [[Diabetes mellitus]] or the use of Corticosteroids.

#### Administration-Related Factors
1. **Optimal dose of antigen:** An antigen is immunologically active only within an optimal dose range. A dose that is too small fails to elicit an Immune response, whereas an excessively large dose leads to the development of Immunological tolerance (a phenomenon designated by Felton as immunological paralysis).
2. **Route of administration:** The chosen route influences the type and strength of the [[Antibody]] produced.
   *   **Parenteral route:** Generally induces a stronger Immune response. Intramuscular injection into the Deltoid muscle is more immunogenic than the Gluteal muscle due to a higher concentration of [[Antigen Presenting Cells|Antigen-presenting cells]] in the deltoid region.
   *   **Oral route:** Preferentially induces the synthesis of Secretory IgA antibodies.
   *   **Inhalation:** Exposure to antigens via the respiratory tract (e.g., pollen) predominantly induces the synthesis of [[IgE]] antibodies.
3. **Use of Adjuvants:** An Adjuvant is a substance that enhances the Immunogenicity of an antigen when administered together. They work by delaying the release of the antigen, activating [[Macrophages]], increasing the expression of [[Major Histocompatibility Complex]] molecules, or inducing Granuloma formation. Examples include [[Aluminium hydroxide]] and Freund's complete adjuvant.
4. **Prior administration of antibody:** If specific antibodies against a particular antigen are administered prior to antigen exposure, the primary Immune response gets suppressed.
5. **Multiple antigens:** When administered simultaneously, different antigens may enhance each other's response (e.g., the pertussis component in the [[DPT vaccine]] acts as an adjuvant) or diminish the response due to antigenic competition.

> [!warning] Diagram Alert
> Bell-shaped curve showing the relationship between the dose of an antigen and the resulting immune response, highlighting immunological tolerance (paralysis) at extremely high doses

### Summary Table: Key Features that Make a Strong Immunogen

| Feature | Strong Immunogen | Poor Immunogen |
| :--- | :--- | :--- |
| **Foreignness** | High phylogenetic distance | Self-antigens |
| **Size** | Large (> 10,000 Daltons) | Small (< 10,000 Daltons) |
| **Chemical Nature** | Proteins | Lipids, Nucleic acids |
| **Structural Complexity** | Complex heteropolymers with aromatic amino acids | Simple homopolymers |
| **Degradability** | Susceptible to tissue enzymes | Resistant to degradation |

### Mnemonic to Remember the Factors
**FACTORS**
*   **F**oreignness
*   **A**djuvants
*   **C**hemical Nature / Complexity
*   **T**issue enzyme susceptibility
*   **O**ptimal Dose
*   **R**oute of administration
*   **S**ize of the antigen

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
