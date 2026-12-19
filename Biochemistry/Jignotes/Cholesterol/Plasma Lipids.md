---
status: pending
tags: []
subject: Biochemistry
topic: Cholesterol
up: 387
---
# Plasma Lipids

### Plasma Lipids Overview

Blood contains various lipid fractions which are collectively termed as plasma lipids. Because lipids are naturally insoluble in water, they must be complexed with amphipathic molecules and proteins to circulate freely within the aqueous environment of the bloodstream.

### Composition of Plasma Lipids

When plasma lipids are extracted and separated, four major lipid classes are identified:

1. **Cholesterol (Free and Esterified)**
   * An amphipathic lipid crucial as a structural component for cell membranes and a precursor for [[steroid hormones]], [[vitamin D]], and [[bile acids]]. 
   * Approximately 70-75% is esterified with long-chain fatty acids (forming cholesteryl esters), while 25-30% exists as free cholesterol.
2. **[[Triacylglycerols]] (TAG) / Neutral Fats**
   * The major storage form of energy in the body and the primary lipid in fat deposits.
3. **[[Phospholipids]] (PL)**
   * Essential structural components of cell membranes and the outer shell of plasma lipoproteins.
4. **[[Free Fatty Acids]] (FFA) / Non-esterified Fatty Acids (NEFA)**
   * Metabolically the most active plasma lipid fraction, despite accounting for less than 5% of the total fatty acids present in plasma.
   * They have a very short half-life in plasma of about 1 to 2 minutes. 
   * During starvation, 40-50% of the body's energy requirement is met by FFA oxidation.
   * Unlike other lipids, FFA travel in the blood loosely bound to [[albumin]] rather than in standard lipoprotein complexes.

### Normal Reference Values ([[Lipid Metabolism And Transport|Lipid Profile]])

Routine clinical assessment of plasma lipids is vital for predicting cardiovascular risk. Fasting serum samples (12-14 hours) are typically used.

| Lipid Fraction | Reference Value (mg/dL) |
| :--- | :--- |
| **Total Plasma Lipids** | 400 - 600 |
| **Total Cholesterol** | 140 - 200 |
| **[[Triglycerides]]** | 50 - 150 |
| **Phospholipids** | 150 - 200 |
| **[[High Density Lipoprotein]] (HDL)** | Male: 30-60 <br> Female: 35-75 |
| **[[Low Density Lipoprotein]] (LDL)** | 80 - 130 |
| **Free Fatty Acids (FFA)** | 10 - 20 |

### Transport Mechanism: [[Lipoproteins]]

To maintain solubility in the blood, hydrophobic lipids (TAG and cholesteryl esters) form a central, nonpolar core. This core is surrounded by an amphipathic shell composed of phospholipids, free cholesterol, and specialized proteins called [[apolipoproteins]].

> [!warning] Diagram Alert
> Cross-sectional structure of a typical lipoprotein particle showing the hydrophobic core (TAG and cholesteryl esters) and amphipathic outer shell (phospholipids, free cholesterol, and apolipoproteins).

#### Major Classes and Functions of Lipoproteins

> **Mnemonic for Lipoprotein Density (Lowest to Highest):**
> **C**hubby **V**ampires **I**n **L**ondon **H**unt 
> * **C**hylomicrons â†’ **V**LDL â†’ **I**DL â†’ **L**DL â†’ **H**DL

1. **[[Chylomicrons]]**
   * **Origin:** Synthesized in the intestinal mucosal cells.
   * **Characteristics:** Maximum diameter, lowest density, least protein content (1-2%), and highest TAG content (98-99%).
   * **Function:** Transport dietary (exogenous) triacylglycerol from the intestine to adipose tissue and muscle.
2. **Very Low Density Lipoproteins (VLDL)**
   * **Origin:** Synthesized in the liver.
   * **Function:** Transport endogenous triacylglycerol from the liver to peripheral tissues.
3. **Intermediate Density Lipoproteins (IDL)**
   * **Origin:** Also known as VLDL remnants. 
   * **Function:** Formed during the transient breakdown of VLDL. They are either taken up by the liver or further converted to LDL in the lipoprotein cascade pathway.
4. **Low Density Lipoproteins (LDL)**
   * **Characteristics:** Known colloquially as "bad cholesterol". Contains the maximum amount of cholesterol.
   * **Function:** Transport cholesterol from the liver to extrahepatic (peripheral) tissues. 
5. **High Density Lipoproteins (HDL)**
   * **Origin:** Synthesized in the liver and intestine.
   * **Characteristics:** Known as "good cholesterol". Has the smallest diameter, highest density, and maximum protein content.
   * **Function:** Mediates [[reverse cholesterol transport]], picking up excess free cholesterol from peripheral tissues and delivering it to the liver for excretion via bile acids.

### Separation of Plasma Lipoproteins

Lipoproteins can be separated in the clinical laboratory using two main principles:

1. **Ultracentrifugation (based on density):**
   * Separates particles based on their hydrated density. HDL settles at the bottom (highest density), while chylomicrons float to the top (lowest density).
2. *[[Biochemistry/Jignotes/Plasma Proteins/Electrophoresis]]] (based on charge and size):**
   * Separates lipoproteins based on their protein content. Higher protein content leads to faster mobility toward the anode (+).
   * *Origin:* Chylomicrons (remain at the point of application).
   * *Beta-band:* LDL (Î²-lipoprotein).
   * *Pre-beta band:* [[Very low density Lipoprotein|VLDL]] (pre-Î²-lipoprotein).
   * *Broad beta band:* IDL.
   * *Alpha-band:* HDL (Î±-lipoprotein, moves fastest toward the anode).

> [!warning] Diagram Alert
> Electrophoretic separation pattern of plasma lipoproteins showing bands from origin (Chylomicrons) to the anode (HDL).

### Clinical Significance of Plasma Lipids

* **[[Atherosclerosis]] & Coronary Artery Disease (CAD):** Elevated levels of total cholesterol and LDL, especially when oxidized, promote the deposition of lipids in the subintimal region of arterial walls. This forms plaques, leading to luminal narrowing and severely increasing the risk of myocardial infarction.
* **[[Hyperlipoproteinemia]] / Dyslipidemias:** Conditions characterized by elevated plasma lipoprotein fractions. Classified by Fredrickson into multiple types:
  * *Type I (Familial Chylomicronemia):* Elevated chylomicrons due to a deficiency in [[lipoprotein lipase]] or Apolipoprotein C-II.
  * *Type IIa (Familial Hypercholesterolemia):* Elevated LDL due to defective LDL receptors, causing severe hypercholesterolemia.
* **Hypolipoproteinemia:** Conditions with reduced lipoproteins, such as [[Abetalipoproteinemia]], which presents as a total absence of Apolipoprotein B resulting in missing chylomicrons, VLDL, and LDL, and presents with fat malabsorption. 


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
