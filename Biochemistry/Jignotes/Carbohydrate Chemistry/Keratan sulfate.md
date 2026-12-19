---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 180
---

# Keratan sulfate

### Overview of Keratan Sulfate

Keratan sulfate (KS) is a highly specialized glycosaminoglycan (GAG) found in the [[Pathogenesis of Atherosclerosis|extracellular matrix]] of various human tissues. It plays a critical structural and functional role in maintaining tissue hydration, resilience, and optical properties. 

### Key Biochemical Features

*   **Unique Composition:** Keratan sulfate is the *only* glycosaminoglycan that does not contain any uronic acid (neither [[glucuronic acid]] nor iduronic acid).
*   **Repeating Disaccharide Unit:** The core polymer consists of alternating units of D-galactose and N-acetylglucosamine linked by beta-glycosidic bonds. 
*   **Sulfation:** The sulfate content is highly variable, with ester sulfate groups typically attached at the C-6 position of either or both the [[galactose]] and N-acetylglucosamine residues.
*   **High Heterogeneity:** It is considered the most heterogeneous of all GAGs. In addition to its primary repeating units, keratan sulfate chains often contain varying amounts of other monosaccharides such as L-fucose, [[mannose]], [[N-acetylneuraminic acid]] (sialic acid), and N-acetylgalactosamine.

> [!warning] Diagram Alert
> Chemical structure of the repeating disaccharide unit of Keratan Sulfate showing alternating N-acetylglucosamine and galactose residues with sulfate groups at the C-6 positions

### Types and Tissue Distribution

Keratan sulfate exists in two primary forms based on tissue distribution and the specific nature of its linkage to the core protein.

| Feature | Keratan Sulfate I (KS I) | Keratan Sulfate II (KS II) |
| :--- | :--- | :--- |
| **Primary Location** | Exclusively isolated from the [[cornea]]. | Primarily found in cartilage, bone, and loose connective tissue. |
| **Protein Linkage** | Linked via an N-glycosidic bond. | Linked via an O-glycosidic bond. |
| **Anchoring Amino Acids**| Attaches to the amide nitrogen of an [[asparagine]] residue via N-acetylglucosamine. | Attaches to the hydroxyl group of [[serine]] or [[threonine]] via N-acetylgalactosamine. |
| **Functional Role** | Embedded between collagen fibrils to maintain strict corneal transparency. | Associates with [[chondroitin sulfate]] in proteoglycan aggregates for cartilage resilience. |

> **Mnemonic to remember KS unique feature:**
> **K**eratan is **K**lear (found in the cornea) and has absolutely **NO "U"** (No **U**ronic acid)! 

### Degradation and Clinical Significance

Like other GAGs, keratan sulfate is subjected to constant turnover and is degraded in [[lysosomes]] by specific acid hydrolases. Genetic defects in these enzymes lead to the accumulation of partially degraded keratan sulfate within the cells, resulting in a specific lysosomal storage disease known as [[Lysosomal storage disorders|mucopolysaccharidosis]].

**Morquio Syndrome (MPS IV):**
*   **Pathology:** A rare autosomal recessive disorder causing the accumulation and urinary excretion of keratan sulfate (and sometimes chondroitin sulfate).
*   **Enzyme Deficiencies:** 
    *   **MPS IV Type A:** Caused by a deficiency in galactosamine 6-sulfatase (also known as galactose-6-sulfatase).
    *   **MPS IV Type B:** Caused by a deficiency in beta-galactosidase.
*   **Clinical Presentation:** Patients typically present with severe skeletal deformities (dysostosis multiplex), corneal clouding, and short stature, but notably possess normal intelligence (unlike many other MPS types).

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
