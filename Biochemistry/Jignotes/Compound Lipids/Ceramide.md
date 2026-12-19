---
status: pending
tags: []
subject: Biochemistry
topic: Compound Lipids
up: 466
---

# Ceramide

**Ceramide** is a vital lipid molecule belonging to the class of [[sphingolipids]]. It acts as the structural core and fundamental building block for all complex sphingolipids and [[glycosphingolipids]] in the human body. 

#### Structure and Chemical Composition
*   **Backbone:** Formed by [[sphingosine]], an 18-carbon unsaturated amino alcohol.
*   **Fatty Acid Attachment:** A long-chain fatty acid is attached to the 2-amino group of sphingosine via an **amide linkage**.
*   Unlike [[glycerophospholipids]], it does *not* contain [[glycerol]].

> [!warning] Diagram Alert
> chemical structure showing the sphingosine backbone connected to a long chain fatty acid via an amide bond

#### Biosynthesis of Ceramide
Synthesis primarily occurs in the [[endoplasmic reticulum]] (ER). 
1.  **Condensation:** Palmitoyl CoA and [[serine]] condense to form **3-ketosphinganine**.
2.  **Reduction:** 3-ketosphinganine is reduced to **sphinganine** (also known as dihydrosphingosine).
3.  **Acylation:** A long-chain fatty acyl CoA (often behenic acid) is added to form **dihydroceramide**.
4.  **Desaturation:** A double bond is introduced at C4 and C5 to finally produce **ceramide**.

#### Biological Functions and Significance
While ceramide is not a major structural component of most cell membranes itself, it plays several highly specialized roles:
*   **Structural Precursor:** It is the universal intermediate in both the synthesis and catabolism of [[sphingomyelin]] and all glycosphingolipids.
*   **Cellular Signaling:** Acts as an intracellular **second messenger** (signaling molecule). It regulates critical cellular processes including:
    *   **Programmed cell death** ([[apoptosis]])
    *   [[Cell cycle]] regulation
    *   [[Cell differentiation]]
*   **Skin Barrier Function:** Ceramides containing 30-carbon ultra-long-chain fatty acids are a major component of the [[epidermis]]. They are essential for maintaining the water-permeability barrier of the skin. *Decreased ceramide levels are linked to various dermatological diseases.*

#### Derivatives of Ceramide
Ceramide reacts with different molecules in the [[Golgi apparatus]] to form complex compound lipids. 

| Parent Molecule | Added Group | Resulting Sphingolipid | Major Location |
| :--- | :--- | :--- | :--- |
| **Ceramide** | [[Phosphatidylcholine]] | **Sphingomyelin** | Myelin sheath, outer leaflet of [[plasma membrane]] |
| **Ceramide** | Single Monosaccharide (Glucose or Galactose) | **Cerebroside** | Nervous tissue (Galactocerebroside) & Extraneural tissue (Glucocerebroside) |
| **Ceramide** | Oligosaccharide | **Globoside** | Erythrocyte membrane |
| **Ceramide** | Oligosaccharide + [[N-acetylneuraminic acid]] (NANA/Sialic acid) | **Ganglioside** | Ganglion cells of the [[central nervous system]] |

#### Degradation of Sphingolipids to Ceramide
Sphingolipids are continuously degraded by specific acid hydrolases within the [[lysosomes]] of [[macrophages]] and histiocytes.
1.  **Sphingomyelin** is degraded by the enzyme **sphingomyelinase** to yield ceramide and phosphorylcholine.
2.  **Ceramide** is then cleaved by the lysosomal enzyme **ceramidase**, which breaks the amide linkage to release sphingosine and a free fatty acid.

> [!warning] Diagram Alert
> flowchart showing degradation of sphingomyelin into ceramide and subsequently into sphingosine and fatty acid by lysosomal enzymes

#### Clinical Correlation: Farber Disease (Farber's Lipogranulomatosis)
Defects in the degradation of ceramide lead to a rare, fatal lysosomal storage disorder called **Farber disease**.
*   **Inheritance:** [[Autosomal recessive]].
*   **Enzyme Defect:** Deficiency of the lysosomal enzyme **acid ceramidase**.
*   **Accumulated Lipid:** Ceramide builds up in various tissues, especially in the joints and macrophages.
*   **Clinical Features:**
    *   Painful, progressive joint deformities and swelling (often mimicking [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]).
    *   Subcutaneous nodules containing lipid-laden cells.
    *   Hoarse cry (due to vocal cord nodules).
    *   Tissue granulomas.
    *   Cherry-red macula (seen in some cases).
    *   Severe mental and motor deterioration, generally fatal in early childhood.

> **Mnemonic for Farber Disease:**
> **"F**arber's **C**eramides **C**ause **H**oarse **C**ries & **P**ainful **J**oints"
> *   **F**arber Disease
> *   **C**eramidase deficiency / **C**eramide accumulation
> *   **H**oarse **C**ry
> *   **P**ainful **J**oints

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
