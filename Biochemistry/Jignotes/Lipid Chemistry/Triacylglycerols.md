---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 203
---
# Triacylglycerols

### Definition and Structure
Triacylglycerols (often abbreviated as TAGs or triglycerides) are the simplest and most abundant class of lipids in the human body. They are commonly referred to as neutral fats because they are uncharged and completely non-polar.

*   **Chemical Composition:** Formed by the esterification of the trihydric alcohol [[glycerol]] with three [[fatty acids]].
*   **Linkage:** The carboxyl groups of the fatty acids form ester linkages with the hydroxyl groups of glycerol.
*   **Stereospecific Numbering (sn):** The carbon atoms of the glycerol backbone are designated as *sn-1*, *sn-2*, and *sn-3*. Enzymes in the body can specifically distinguish between the 1st and 3rd carbon atoms during lipid metabolism.

> [!warning] Diagram Alert
> chemical structure of a triacylglycerol showing the central glycerol backbone esterified to three different fatty acid chains at the sn-1, sn-2, and sn-3 positions

### Classification of Triacylglycerols
Based on the type of fatty acids attached to the glycerol backbone, they are classified into two main types:

1.  **Simple Triacylglycerols:** All three hydroxyl groups of glycerol are esterified to the *same* type of fatty acid.
    *   *Examples:* Tripalmitin (contains three palmitic acid residues), Triolein (contains three oleic acid residues).
2.  **Mixed Triacylglycerols:** Contain two or three *different* types of fatty acids. 
    *   These are the most common type found in nature and the human body.
    *   Typically, the *sn-1* position is occupied by a saturated fatty acid, the *sn-2* position by an unsaturated fatty acid (often a polyunsaturated fatty acid like linoleic acid), and the *sn-3* position can be either.

### Physical Properties
The physical characteristics of triacylglycerols largely depend on the specific fatty acids they contain:

| Property | Description |
| :--- | :--- |
| **State at Room Temperature** | **Fats:** Solid at room temperature (rich in saturated fatty acids like beef fat). <br>**Oils:** Liquid at room temperature (rich in unsaturated fatty acids which create "kinks" and lower the melting temperature, e.g., olive oil). |
| **Solubility** | Extremely hydrophobic and non-polar. Completely insoluble in water but freely soluble in non-polar organic solvents (e.g., ether, chloroform). |
| **Specific Gravity** | Specific gravity is less than 1.0, which explains why fats and oils float on the surface of water. |
| **Storage Form** | Stored in a nearly anhydrous (water-free) form inside cells, unlike [[glycogen]] which binds significant amounts of water. |

### Chemical Properties and Lipid Characterization
The chemical reactions of triacylglycerols form the basis of both human digestion and laboratory analysis of fats.

*   **Hydrolysis:** Triacylglycerols are sequentially broken down by lipases (such as pancreatic lipase, [[lipoprotein lipase]], or [[hormone-sensitive lipase]]) into diacylglycerol, monoacylglycerol, [[free fatty acids]], and glycerol.
*   **Saponification:** Hydrolysis of a fat by a strong alkali (NaOH or KOH). This yields glycerol and the alkali salts of fatty acids, which are universally known as soaps.
*   **Rancidity:** The appearance of an unpleasant odor and taste in fats/oils upon exposure to air, moisture, or bacteria. It occurs via hydrolytic or oxidative pathways and destroys essential fatty acids. Prevented by antioxidants like [[Vitamin E]].

**Tests for Purity and Characterization of Fats:**
| Chemical Index | Definition | Clinical / Biochemical Significance |
| :--- | :--- | :--- |
| **Saponification Number** | Milligrams of KOH required to saponify 1 gram of fat. | Inversely proportional to the average chain length/molecular weight of the fatty acids present. |
| **Iodine Number** | Grams of iodine taken up by 100 grams of fat. | Directly measures the degree of unsaturation (number of double bonds) in the fat. |

### Biological Functions
To remember the major functions of Triacylglycerols, use the mnemonic **PIES**:
*   **P**rotection: Serve as shock absorbers, providing a cushioning effect around vital internal organs (e.g., kidneys).
*   **I**nsulation: Subcutaneous fat acts as a thermal insulator, preventing heat loss and protecting against external temperature changes.
*   **E**nergy Storage: The primary and most highly concentrated energy reserve in the body (yielding 9 kcal/g). They yield more than twice the energy of carbohydrates or proteins because their carbon atoms are highly reduced. 
*   **S**olvent for Vitamins: Facilitate the intestinal absorption and transport of [[Vitamins (Fat Soluble - A, D, E, K)|fat-soluble vitamins]] (Vitamins A, D, E, and K).

### Digestion, Transport, and Metabolism
Because triacylglycerols are hydrophobic, their processing in the aqueous environment of the human body requires specialized mechanisms.

#### 1. Digestion and Absorption
*   **Emulsification:** In the small intestine, [[bile salts]] act as biological detergents to emulsify dietary fats, increasing their surface area.
*   **Enzymatic Breakdown:** Pancreatic lipase preferentially hydrolyzes the ester bonds at positions 1 and 3, yielding 2-monoacylglycerol and two free fatty acids.
*   **Absorption:** These products form mixed micelles, are absorbed by intestinal enterocytes, and are rapidly re-esterified back into triacylglycerols.

#### 2. Transport in Blood
Due to their insolubility, triacylglycerols must be packaged into [[lipoproteins]] for transport through the aqueous blood plasma:
*   **[[Chylomicrons]]:** Transport *exogenous* (dietary) triacylglycerols from the intestine to peripheral tissues.
*   **[[Very Low-Density Lipoproteins]] ([[Very low density Lipoprotein|VLDL]]):** Transport *endogenous* triacylglycerols synthesized in the liver to peripheral tissues.

#### 3. Storage and Mobilization
*   **Storage:** Safely stored as lipid droplets within the cytoplasm of adipocytes (white adipose tissue).
*   **Mobilization (Lipolysis):** During fasting or stress, the enzyme hormone-sensitive lipase (activated by glucagon/epinephrine, inhibited by insulin) cleaves the stored triacylglycerols to release free fatty acids into the blood (carried by [[albumin]]) to be used for energy by organs such as the heart and skeletal muscle.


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
