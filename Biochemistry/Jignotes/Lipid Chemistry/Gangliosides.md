---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 223
---

# Gangliosides

Gangliosides are the most complex type of [[glycosphingolipids]] (sugar-containing lipids). They are classified as acidic glycosphingolipids because they carry a net negative charge at physiologic pH, provided by the presence of one or more molecules of [[N-acetylneuraminic acid]] (NANA), commonly known as sialic acid. 

#### Structure and Composition
The basic structural framework of a ganglioside consists of:
*   **[[Ceramide]] backbone:** This is composed of the amino alcohol [[sphingosine]] attached to a long-chain fatty acid (often 18 to 24 carbons long). This hydrophobic portion anchors the molecule into the lipid bilayer.
*   **Oligosaccharide chain:** Multiple sugar residues (like glucose, galactose, and N-acetylgalactosamine) attached directly to the ceramide via an O-glycosidic bond. This forms the hydrophilic head.
*   **Sialic acid (NANA):** At least one molecule of N-acetylneuraminic acid attached to the oligosaccharide chain, which confers the characteristic acidic and negatively charged properties.

> [!warning] Diagram Alert
> structural framework of a ganglioside showing ceramide backbone oligosaccharide chain and n-acetylneuraminic acid

#### Nomenclature
The naming convention for gangliosides uses a specific shorthand notation:
*   **G:** Stands for **G**anglioside.
*   **Subscript Letter (M, D, T, Q):** Indicates the number of sialic acid (NANA) residues attached.
    *   *M (Mono)* = 1 NANA molecule
    *   *D (Di)* = 2 NANA molecules
    *   *T (Tri)* = 3 NANA molecules
    *   *Q (Quatro)* = 4 NANA molecules
*   **Subscript Number (1, 2, 3):** Designates the specific carbohydrate sequence attached to the ceramide base (determined by its chromatographic migration pattern).
    *   *Examples:* 
        *   **GM3 ganglioside:** The simplest ganglioside found in tissues (Ceramide + Glucose + Galactose + NANA).
        *   **GM1 ganglioside:** A more complex derivative of GM3.
        *   **GM2 ganglioside:** Accumulates in specific neurodegenerative disorders.

#### Distribution and Location
*   Predominantly found in the [[central nervous system]] (CNS), with the highest concentrations in the gray matter of the brain (particularly in ganglion cells, neuronal bodies, and dendrites).
*   Localized exclusively in the **outer leaflet** of the [[plasma membrane]], where the carbohydrate and sialic acid groups protrude into the extracellular environment.
*   Also present in smaller amounts in the [[spleen]] and [[ABO Blood Group System|erythrocyte membrane]].

#### Biological Functions
*   **Membrane Receptors:** Because of their surface exposure, gangliosides act as specific binding sites for circulating Functional Organization Of The Human Body And Control Of Internal Environment and bacterial toxins. 
    *   *Crucial Note:* GM1 ganglioside acts as the specific intestinal receptor for cholera toxin (secreted by *Vibrio cholerae*), which subsequently activates adenylate cyclase.
    *   Also serve as receptors for tetanus toxin and certain viruses.
*   **Cellular Recognition and Adhesion:** Facilitate cell-cell interactions, contact inhibition, and recognition during embryonic development and tissue growth.
*   **Nerve Conduction:** Essential for normal nerve impulse transmission and the formation of the myelin sheath.
*   **Antigenic Determinants:** Function as source antigens on the cell surface (e.g., embryonic antigens and tumor antigens).

#### Synthesis and Degradation
*   **Synthesis:** Occurs primarily in the [[Golgi apparatus]]. It involves the sequential, stepwise addition of sugar monomers to the ceramide base, catalyzed by specific glycosyltransferases. The sugar donors are UDP-sugars (like UDP-glucose and UDP-galactose), while the donor for NANA is CMP-NANA.
*   **Degradation:** Takes place inside [[lysosomes]] via specific acid hydrolases. The sugars are removed sequentially in a "last on, first off" manner. A deficiency in any of these lysosomal enzymes leads to a group of [[lysosomal storage diseases]] called sphingolipidoses.

#### Clinical Correlates: Sphingolipidoses (Gangliosidoses)
Inherited defects (mostly autosomal recessive) in the lysosomal enzymes responsible for ganglioside degradation result in severe lipid storage diseases, characterized primarily by progressive neurologic deterioration.

| Disease | Enzyme Deficiency | Accumulated Lipid | Key Clinical Features |
| :--- | :--- | :--- | :--- |
| **[[Tay-Sachs disease]]** | Hexosaminidase A | GM2 ganglioside | Rapid progressive neurodegeneration, blindness, severe [[Somatotropes\|intellectual disability]], **cherry-red spot on macula**, hyperacusis (startle response). *No hepatosplenomegaly.* |
| **Sandhoff disease** | Hexosaminidase A and B | GM2 ganglioside and [[Globosides]] | Same features as Tay-Sachs, but with more rapid progression and generalized visceral involvement. |
| **GM1 gangliosidosis** | Beta-galactosidase | GM1 ganglioside | Neurodegeneration, **hepatosplenomegaly**, cherry-red macula (in infantile form), skeletal deformities, coarse facial features. |

*Mnemonic:*
*   To remember the enzyme for Tay-Sachs: **"TAY-saX lacks heXosaminidase A."**
*   To remember the cholera receptor: **"GM1 is Number 1 for Cholera."**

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
