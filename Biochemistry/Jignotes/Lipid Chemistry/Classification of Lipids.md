---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 194
---
# Classification of Lipids

> [!warning] Diagram Alert
> Flowchart illustrating the broad classification of lipids into Simple, Complex, Derived, and Miscellaneous lipids, branching down into their respective subtypes

### Definition of Lipids
[[Lipids]] are a heterogeneous group of organic molecules that are relatively insoluble in water (hydrophobic) but freely soluble in non-polar organic solvents such as ether, chloroform, and benzene. Unlike [[carbohydrates]] and [[Protein|proteins]], lipids are not polymers. 

### Classification of Lipids (Modified Bloor's Classification)
The most widely accepted system classifies lipids based on their chemical composition into four major categories:
1. **Simple Lipids**
2. **Complex (Compound) Lipids**
3. **Derived Lipids**
4. **Miscellaneous Lipids**

> **Mnemonic for Lipid Classification:**
> **S**ome **C**lever **D**octors **M**emorize
> (**S**imple, **C**omplex, **D**erived, **M**iscellaneous)

#### 1. Simple Lipids
These are esters of [[fatty acids]] with various alcohols. Depending on the type of alcohol present, they are sub-classified into:

*   **Neutral Fats or Oils ([[Triacylglycerols]] / [[Triglycerides]]):** These are triesters of fatty acids with the alcohol [[glycerol]]. They are termed "neutral" because they carry no charge. The physical difference between fats and oils depends on their state at room temperature: fats are solid, while oils are liquid.
*   **Waxes:** These are esters of fatty acids (usually long-chain) with higher molecular weight monohydric alcohols, rather than glycerol. 
    *   *True waxes:* Contain aliphatic or alicyclic alcohols, such as cetyl alcohol (e.g., beeswax, spermaceti oil, lanolin).
    *   *Other waxes:* Formed with complex alcohols, such as cholesterol esters or [[vitamin A]] and [[vitamin D]] esters.

#### 2. Complex (Compound) Lipids
These are esters of fatty acids with an alcohol that contain additional (prosthetic) groups, such as phosphate, nitrogenous bases, or carbohydrates.

*   **[[Phospholipids]]:** Contain a phosphoric acid residue in addition to fatty acids and an alcohol, and frequently possess a nitrogenous base.
    *   *[[Glycerophospholipids]] (Phosphoglycerides):* The alcohol present is glycerol. Examples include [[phosphatidylcholine]] (lecithin), [[phosphatidylethanolamine]] (cephalin), [[phosphatidylserine]], [[phosphatidylinositol]], and [[cardiolipin]].
    *   *Sphingophospholipids:* The alcohol is [[sphingosine]] (an unsaturated amino alcohol). The major example is [[sphingomyelin]].
*   **[[Glycolipids]] ([[Glycosphingolipids]]):** These lipids contain a fatty acid, a carbohydrate moiety, and the alcohol sphingosine, but they lack phosphoric acid and glycerol. 
    *   Examples include [[cerebrosides]] (ceramide + monosaccharide) and [[gangliosides]] (ceramide + oligosaccharide + [[N-acetylneuraminic acid]]).
*   **[[Lipoproteins]]:** Macromolecular complexes formed by lipids combined with a prosthetic group protein ([[apolipoproteins]]). Examples include [[Chylomicrons]], [[Very low density Lipoprotein\|VLDL]], [[Low Density Lipoprotein|LDL]], and [[High Density Lipoprotein\|HDL]].
*   **Other Complex Lipids:** Includes [[sulfolipids]] (sulfatides), aminolipids, and lipopolysaccharides.

| Complex Lipid Class | Alcohol Backbone | Additional Groups | Examples |
| :--- | :--- | :--- | :--- |
| **Glycerophospholipids** | Glycerol | Phosphate, Nitrogenous Base | Lecithin, Cephalin, Cardiolipin |
| **Sphingophospholipids** | Sphingosine | Phosphate, Nitrogenous Base | Sphingomyelin |
| **Glycolipids** | Sphingosine | Carbohydrates (No Phosphate) | Cerebrosides, Gangliosides |
| **Lipoproteins** | Various | Proteins (Apolipoproteins) | Chylomicrons, LDL, HDL |

#### 3. Derived Lipids
These are derivatives obtained from the hydrolysis of simple and complex lipids that still possess general lipid characteristics (i.e., water insolubility). 
*   Examples include free fatty acids, glycerol, and higher straight-chain alcohols.
*   Other biologically vital members of this group are steroids (like [[cholesterol]]), lipid-soluble vitamins (vitamin A, vitamin D, [[vitamin E]], [[Vitamin K|vitamin K]]), steroid hormones, and [[ketone bodies]].

#### 4. Miscellaneous Lipids
This category includes a large number of compounds possessing the characteristics of lipids but not neatly fitting into the first three categories.
*   Examples include carotenoids, terpenes, and aliphatic hydrocarbons like squalene (found in mammalian liver and human sebum) and pentacosane (found in beeswax).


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
