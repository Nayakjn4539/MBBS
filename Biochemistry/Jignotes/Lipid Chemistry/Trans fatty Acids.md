---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 201
---

# Trans fatty Acids

### Overview and Biochemistry of Trans Fatty Acids
Trans fatty acids (TFAs) are chemically classified as [[unsaturated fatty acids]] that contain one or more carbon-carbon double bonds in the *trans* geometric configuration. In contrast to naturally occurring *cis* isomers, the *trans* configuration gives the hydrocarbon chain of the fatty acid a straighter shape, altering its physical properties and making it behave more like a saturated fatty acid in the human body. 

> [!warning] Diagram Alert
> Chemical structure comparison showing the kinked cis double bond versus the straight trans double bond in a hydrocarbon chain of a fatty acid

### Origins and Dietary Sources
The origin of trans fatty acids can be broadly classified into two categories:

| Source Type | Description & Examples |
| :--- | :--- |
| **Artificial / Industrial** | Formed predominantly during the partial hydrogenation of liquid vegetable oils to produce solid fats, such as margarine and vanaspathy. This process increases the shelf life and flavor stability of oils used in high-temperature cooking, such as deep-frying. They are abundantly found in processed foods, fast foods, deep-fried foods, and bakery products. |
| **Natural** | A small amount of trans fatty acids occurs naturally due to fermentation in the rumen of dairy animals. Consequently, trace amounts are present in dairy products and meat. |

### Pathophysiology and Metabolic Toxicity
Trans fatty acids are considered highly injurious to health and are found to be significantly more atherogenic than [[saturated fatty acids]]. Their detrimental effects are mediated through multiple biochemical and metabolic alterations:

*   **Lipid Profile Derangement:** TFAs adversely alter the composition of blood lipids by raising the levels of [[triacylglycerols]] (TAG) and [[Low-Density Lipoproteins|low-density lipoprotein]] (LDL) or "bad cholesterol," while simultaneously lowering the protective [[High Density Lipoprotein|high-density lipoprotein]] (HDL) or "good cholesterol".
*   **Apolipoprotein Alterations:** They alter the secretion and composition of apo-B100-containing lipoproteins (such as [[Very low density Lipoprotein\|VLDL]] and [[Low Density Lipoprotein|LDL]]). Furthermore, TFAs increase the catabolism of apo-A-I, which is the major protein component of HDL.
*   **Essential Fatty Acid Antagonism:** Because of their structural similarities, TFAs compete with [[essential fatty acids]] for enzyme systems, thereby exacerbating the clinical signs of [[Poly Unsaturated Fatty Acids#Essential Fatty Acid Deficiency|essential fatty acid deficiency]].
*   **Cellular Membrane Dysfunction:** Incorporation of TFAs into [[Cell Membrane|cell membranes]] decreases membrane fluidity, which negatively impacts normal membrane function and cellular receptor activity.
*   **Inflammation and Endothelial Dysfunction:** High intake of TFAs increases the body's systemic inflammation response and leads to early [[Pathogenesis of Atherosclerosis|endothelial dysfunction]].
*   **Coagulation Abnormalities:** TFAs have been shown to increase abnormal blood clotting tendencies.

### Clinical Consequences and Disease Risks
Chronic consumption of trans fatty acids adversely affects multiple risk factors for chronic diseases. Major clinical consequences include:
1.  **Cardiovascular Disease:** The negative lipid profile changes, abnormal clotting, and increased inflammation heavily predispose individuals to [[atherosclerosis]] and coronary artery disease.
2.  **Metabolic Syndrome:** TFA consumption is closely linked to the development of [[Metabolic Syndrome|insulin resistance]], [[diabetes mellitus]], and increased adiposity.

> **Mnemonic:** To remember the adverse effects of Trans fats, use the word **TRANS**:
> **T** - **T**riacylglycerols increase
> **R** - **R**educes HDL-C & increases LDL-C
> **A** - **A**therosclerosis & Apo-A-I catabolism increased
> **N** - **N**egatively affects membrane fluidity & competes with essential fatty acids
> **S** - **S**ystemic inflammation & abnormal blood clotting

### Dietary Guidelines and Regulations
*   Clinical and epidemiological evidence shows that the deleterious effects of trans fatty acids occur even at low intakes, specifically between **2 to 7 g/day** (which is roughly 20 to 60 kcal in a 2,000 kcal diet).
*   For perspective, a single serving of fast-food french fries may contain this entire upper limit of TFAs.
*   Due to the potent atherogenic profile of TFAs, health organizations and regulatory bodies strongly advise reducing intake to less than 2-7 g/day or eliminating them entirely. Additionally, the FDA stipulates that TFA content must be explicitly listed on food labels to guide consumer choices.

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
