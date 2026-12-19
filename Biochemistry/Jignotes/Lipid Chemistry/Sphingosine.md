---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 211
---

# Sphingosine

### Sphingosine: Structure and Chemical Nature

Sphingosine is a complex, 18-carbon unsaturated amino alcohol that serves as the fundamental structural backbone for a major class of membrane lipids known as [[sphingolipids]]. 

*   Unlike glycerophospholipids, sphingolipids do not contain a [[glycerol]] backbone. 
*   Chemically, sphingosine is designated as *trans-1,3-dihydroxy-2-amino-4-octadecene*.
*   Carbons C-1, C-2, and C-3 of the sphingosine molecule are structurally analogous to the three carbons of glycerol in typical glycerophospholipids.

### Biosynthesis of Sphingosine

The synthesis of sphingosine occurs primarily in the [[endoplasmic reticulum]].

**Required Substrates and Cofactors:**
*   **Substrates:** Palmitoyl CoA and the amino acid [[serine]].
*   **Cofactors:** Pyridoxal phosphate (the active form of Vitamin B6), [[Manganese]] (Mn2+), [[NADPH]], and a flavoprotein.

**Steps of Biosynthesis:**
1.  **Condensation:** Serine and palmitoyl CoA undergo a condensation reaction catalyzed by the enzyme serine palmitoyltransferase, a PLP-dependent enzyme. The cleavage of the high-energy thioester bond of palmitoyl CoA and the release of carbon dioxide (CO2) from serine drive this reaction, forming 3-ketodihydrosphingosine (also known as 3-ketosphinganine). 
    *   *Note: Serine provides C-1, C-2, and the amino group of sphingosine, while palmitic acid provides the remaining 16 carbon atoms.*
2.  **Reduction:** 3-ketodihydrosphingosine is reduced by the enzyme *3-ketosphinganine reductase* to produce sphinganine (also called dihydrosphingosine). This step occurs at the expense of NADPH.
3.  **Desaturation (Oxidation):** An oxidative step catalyzed by a flavoprotein-dependent reductase inserts a trans double bond into sphinganine, finalizing the formation of sphingosine.

> [!warning] Diagram Alert
> flowchart showing the biosynthesis of sphingosine from palmitoyl coa and serine

### Formation of Ceramide

Sphingosine itself is rarely found free in large quantities; it is quickly utilized to form [[ceramide]]. 
*   An amide linkage forms when a long-chain fatty acid attaches to the 2-amino group of sphingosine.
*   The resulting compound, ceramide (N-acylsphingosine), provides the hydrophobic core structure for all sphingolipids.
*   Aside from its structural role, ceramide functions as an important second messenger that regulates [[apoptosis]] (programmed cell death), [[cell cycle]], and [[cell differentiation]].

### Derivatives of Sphingosine (Sphingolipids)

When different polar head groups attach to the primary hydroxyl group (C-1) of the ceramide core, various classes of sphingolipids are formed. 

| Sphingolipid Class | Substituent attached to C-1 of Ceramide | Characteristics |
| :--- | :--- | :--- |
| **[[Sphingomyelin]]** | Phosphocholine or phosphoethanolamine | The only significant sphingophospholipid in humans; abundant in the myelin sheath of nerve fibers. |
| **[[Cerebrosides]]** | Single monosaccharide (Glucose or Galactose) | Simplest [[glycosphingolipids]]; neutral charge; found abundantly in neural tissues (e.g., galactocerebroside). |
| **[[Globosides]]** | Oligosaccharide | Neutral glycosphingolipids containing two or more sugar molecules. |
| **[[Gangliosides]]** | Complex oligosaccharide + [[N-acetylneuraminic acid]] | Highly concentrated in the outer surface of cells and ganglion cells; function as specific biological recognition sites. |
| **[[Sulfatides]]** | Sulfated [[galactose]] | Negatively charged glycosphingolipids formed by adding a sulfate ester to galactocerebroside. |

### Degradation of Sphingosine-based Lipids

The breakdown of sphingolipids occurs within the [[lysosomes]] of phagocytic cells (especially in the liver, spleen, and bone marrow) via specific acidic hydrolases.
*   **Sphingomyelinase:** Cleaves sphingomyelin into ceramide and phosphorylcholine.
*   **Ceramidase:** Cleaves the amide linkage in ceramide, releasing the free sphingosine backbone and a free fatty acid. 

**Clinical Correlation: Sphingolipidoses**
Genetic defects in the lysosomal enzymes responsible for degrading sphingosine-based lipids lead to severe lipid storage diseases known as sphingolipidoses.
*   **[[Niemann-Pick disease]]:** Caused by a deficiency of sphingomyelinase, leading to the accumulation of sphingomyelin in the brain, liver, and spleen, manifesting as [[Chronic Liver Disease|hepatosplenomegaly]] and severe neurodegeneration.
*   **Farber disease:** Caused by a deficiency of ceramidase, leading to the massive accumulation of ceramide in tissues, especially the joints, mimicking the presentation of [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]].

### Memory Aid / Mnemonic

To remember the essential precursors needed to synthesize the Sphingosine backbone, think of **SPP**:
*   **S** = **S**erine
*   **P** = **P**almitoyl CoA
*   **P** = **P**LP (Pyridoxal phosphate)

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
