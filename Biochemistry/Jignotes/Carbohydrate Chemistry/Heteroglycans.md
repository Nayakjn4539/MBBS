---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 174
---
# Heteroglycans

### Overview of Heteroglycans

Heteroglycans (also known as heteropolysaccharides) are a class of complex carbohydrates composed of two or more different types of monosaccharide units. They are high-molecular-weight polymers that play essential structural and functional roles in biological systems, primarily forming the [[Pathogenesis of Atherosclerosis|extracellular matrix]] and ground substance in animal tissues.

---

### Classification and Key Examples

#### 1. Agar and Agarose
*   **Source:** Extracted from seaweeds.
*   **Agar:** Contains [[galactose]], [[glucose]], and other sugars. It dissolves in boiling water and sets into a gel upon cooling. Because it is not digested by bacteria, it is widely used as a supporting medium to culture bacterial colonies, as well as in immunodiffusion.
*   **Agarose:** A purified component of agar made of galactose and 3,6-anhydrogalactose. It is primarily used as a matrix for gel electrophoresis.

#### 2. Glycosaminoglycans (GAGs) / Mucopolysaccharides
[[Glycosaminoglycans]] are the most biologically significant heteroglycans in humans. They are long, unbranched heteropolysaccharide chains consisting of repeating disaccharide units. 

**General Structure of GAGs:**
1.  **An Amino Sugar:** Either D-glucosamine or D-galactosamine, which are usually acetylated.
2.  **A Uronic Acid:** Usually D-glucuronic acid or its epimer L-iduronic acid. (Exception: [[Keratan sulfate]] lacks a uronic acid and contains galactose instead).

**Key Properties of GAGs:**
*   They carry a high density of negative charges due to the presence of sulfate groups and carboxyl groups.
*   The negative charges repel each other, causing the chains to fan out and attract large amounts of water.
*   This high hydration produces viscous, gel-like solutions that provide cushioning, shock absorption, and a flexible support matrix for the extracellular matrix.

> [!warning] Diagram Alert
> Bottle brush structural model of a proteoglycan monomer showing a central core protein with multiple projecting glycosaminoglycan chains

**Table: Biologically Important Glycosaminoglycans**

| Glycosaminoglycan (GAG) | Repeating Disaccharide Unit | Tissue Distribution | Clinical / Physiological Significance |
| :--- | :--- | :--- | :--- |
| **[[Hyaluronic acid]]** | N-acetyl glucosamine + D-glucuronic acid | Synovial fluid, vitreous humor, cartilage, umbilical cord | Serves as a lubricant and shock absorber. Promotes [[Wound Healing and Tissue repair\|wound healing]] and cell migration. *Note: It is the only GAG that is NOT sulfated and NOT covalently attached to a core protein*. |
| **[[Chondroitin sulfate]]** | N-acetyl galactosamine + D-glucuronic acid | Cartilage, bone, tendons, cornea | Most abundant GAG in the body. Maintains tissue structure and compressibility of cartilage. |
| **[[Heparin]]** | Glucosamine (sulfated) + L-iduronic acid / D-glucuronic acid | Intracellular component of mast cells lining arteries (liver, lungs, skin) | Powerful anticoagulant. Causes release of [[lipoprotein lipase]] from capillary walls into the circulation. |
| **Heparan sulfate** | Glucosamine + D-glucuronic acid | Basement membranes, cell surfaces | Mediates cell-to-cell communication and acts as receptors. Responsible for the charge selectiveness of [[renal anatomy and Physiology#Glomerular Filtration\|glomerular filtration]]. |
| **[[Dermatan sulfate]]** | N-acetyl galactosamine + L-iduronic acid | Skin, blood vessels, heart valves | Maintains tissue shapes. Atherogenic GAG (attracts [[Low-Density Lipoproteins\|low-density lipoprotein]]). |
| **Keratan sulfate** | N-acetyl glucosamine + Galactose | [[Cornea]], cartilage, tendons | Keeps the cornea transparent. *Note: It is the only GAG lacking a uronic acid*. |

> **Mnemonic to remember GAG exceptions:** 
> *   **H**yaluronic acid is **H**alf-naked: No sulfate, no core protein.
> *   **K**eratan sulfate **K**icks the acid: Contains galactose instead of uronic acid.

---

### Proteoglycans vs. Glycoproteins
Heteroglycans are frequently found linked to proteins, forming complex macromolecular structures:
*   **[[Mucopolysaccharides#Proteoglycans|Proteoglycans]]:** Complexes where long, unbranched glycosaminoglycans are covalently attached to a core protein. They resemble a "bottle brush" and consist of up to 95% carbohydrate by weight.
*   **[[Glycoproteins]]:** Proteins to which much shorter, highly branched oligosaccharide chains (glycans) are covalently attached. The carbohydrate content is typically less than 5–10% by weight (though some like mucins have more). Examples include [[immunoglobulins]], cell-surface receptors, and [[blood group antigens]].

---

### Clinical Significance: Mucopolysaccharidoses (MPS)
Genetic defects in the lysosomal hydrolases responsible for the degradation of glycosaminoglycans result in a group of [[lysosomal storage diseases]] known as [[mucopolysaccharidoses]]. 
*   **Pathology:** Undegraded or partially degraded GAGs (like dermatan sulfate and heparan sulfate) accumulate inside lysosomes, causing cellular engorgement and tissue damage.
*   **Clinical Features:** Characterized by coarse facial features (gargoylism), skeletal deformities, corneal clouding, [[Chronic Liver Disease|hepatosplenomegaly]], and often mental retardation.
*   **Examples:** 
    *   **[[Lysosomal storage disorders|Hurler syndrome]] (MPS I H):** Deficiency of alpha-L-iduronidase.
    *   **Hunter syndrome (MPS II):** Deficiency of iduronate sulfatase; notably, it is an X-linked recessive disorder and lacks corneal clouding. 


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
