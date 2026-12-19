---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 313
---

# GN ratio

### GN Ratio (D:N Ratio)

**Definition**
The GN ratio (Glucose:Nitrogen ratio), also known as the DN ratio (Dextrose:Nitrogen ratio), is the ratio of [[glucose]] (dextrose) to urea nitrogen excreted in the urine. It serves as an important biochemical index that reflects the exact extent of conversion of [[Protein|protein]] into glucose via the [[gluconeogenesis]] pathway.

**Key Calculations and Biochemical Basis**
During profound [[starvation]] or unregulated catabolism, the body breaks down muscle proteins into [[amino acids]], releasing the nitrogen as urea and utilizing the carbon skeletons to produce glucose. 
*   **Standard Ratio:** In such physiological states, the standard GN ratio is **3.65**. 
*   **Interpretation:** This means that exactly **1 gram of nitrogen** excreted in the urine corresponds to the formation of **3.65 grams of glucose**.
*   **Protein to Nitrogen Conversion:** Average biological proteins contain approximately 16% nitrogen. Consequently, 1 gram of urinary nitrogen represents the breakdown of roughly 6.25 grams of protein.
*   **Glucogenic Percentage of Protein:** Using this ratio, biochemists have determined that **58% of protein** is glucogenic (capable of being converted into glucose). 
    *   *Calculation:* (3.65 g glucose / 6.25 g protein) Ã— 100 = 58%.

> [!warning] Diagram Alert
> flow chart illustrating the breakdown of muscle protein into urea nitrogen excreted in urine and carbon skeletons entering gluconeogenesis to form glucose, demonstrating the mathematical calculation of the 3.65 to 1 ratio

**Clinical Significance and Variations**
The GN ratio is clinically and experimentally vital to assess the severity of protein catabolism. The ratio is significantly enhanced (increased) in hypercatabolic states where gluconeogenesis is aggressively upregulated. These conditions include:
*   **Insulin deficiency**: Seen in uncontrolled [[diabetes mellitus]] where cells are starved of glucose, triggering massive protein breakdown.
*   **Starvation**: Once hepatic glycogen reserves are totally depleted, the body shifts entirely to degrading muscle protein to feed glucose-dependent tissues.
*   **Pyrexia** (Fever): Increased basal metabolic demands accelerate protein breakdown.
*   *[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]]**: Excess thyroid hormones induce a hypermetabolic, protein-wasting state.
*   **Cancer**: Malignancies often lead to severe cachexia and catabolism.
*   *Experimental Use:* Historically observed in the "phloridzinided" animal model, where the administration of phloridzin blocks renal glucose reabsorption, forcing the animal to synthesize urinary glucose entirely from protein stores.

**Mnemonic for Causes of Enhanced GN Ratio**
To remember the clinical conditions that increase the GN ratio, use the mnemonic **CHIPS**:
*   **C**ancer
*   **H**yperthyroidism
*   **I**nsulin deficiency
*   **P**yrexia
*   **S**tarvation

| Parameter | Value / Percentage |
| :--- | :--- |
| Standard GN (or DN) Ratio | 3.65 : 1 |
| Standard Nitrogen Content of Protein | 16% |
| Grams of Protein equivalent to 1g Nitrogen | 6.25 g |
| Total Percentage of Glucogenic Protein | 58% |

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
