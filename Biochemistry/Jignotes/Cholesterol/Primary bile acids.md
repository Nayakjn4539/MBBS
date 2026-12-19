---
status: pending
tags: []
subject: Biochemistry
topic: Cholesterol
up: 389
---

### Primary Bile Acids

Primary bile acids are synthesized directly from cholesterol exclusively in the liver. They are amphipathic molecules containing 24 carbon atoms, possessing both polar (hydrophilic) and non-polar (hydrophobic) surfaces, making them highly effective biological detergents. The two main primary bile acids in humans are **[[cholic acid]]** (the most abundant) and **[[chenodeoxycholic acid]]**. 

#### Biosynthesis of Primary Bile Acids
The synthesis of primary bile acids occurs in the [[endoplasmic reticulum]] and [[cytosol]] of hepatocytes.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise enzymatic conversion of cholesterol to cholic acid and chenodeoxycholic acid in the liver

*   **Rate-Limiting Step:** The initial and rate-limiting reaction is the hydroxylation of cholesterol at the C-7 position to form **7-alpha-hydroxycholesterol**.
*   **Enzyme:** Catalyzed by **7-alpha-hydroxylase** (also known as CYP7A1), which is a microsomal [[cytochrome P450]] monooxygenase.
*   **Coenzymes/Cofactors Required:** 
    *   Molecular Oxygen ($O_2$)
    *   [[NADPH]]
    *   [[Vitamin C]] (Ascorbic acid)
*   **Further Modifications:** 
    *   The sterol ring is further hydroxylated (at positions 3, 7, and 12 for cholic acid, and positions 3 and 7 for chenodeoxycholic acid).
    *   The double bond at C-5 is reduced.
    *   A 3-carbon unit (as [[propionyl-CoA]]) is cleaved from the side chain, yielding a 24-carbon carboxylic acid.

#### Conjugation into Bile Salts
Before leaving the liver, primary bile acids are conjugated with an amino acid in the [[peroxisomes]] to increase their solubility and amphipathic nature. 

*   **Substrates:** Conjugated with either **[[glycine]]** or **taurine** (a derivative of [[cysteine]]) via an amide bond.
*   **Ratio:** In humans, the normal ratio of glycine to taurine conjugates is **3:1**.
*   **Products:** 
    *   *From Cholic acid:* Glycocholic acid and taurocholic acid.
    *   *From Chenodeoxycholic acid:* Glycochenodeoxycholic acid and taurochenodeoxycholic acid.
*   **Significance:** Conjugation lowers the $pK_a$ of the bile acids. At the alkaline pH of [[bile]] (pH 7.6 to 8.4), these conjugated acids are fully ionized (deprotonated) to form sodium or potassium salts, referred to as **conjugated bile salts**. These ionized salts are significantly more effective detergents than their unconjugated, protonated counterparts.

#### Functions of Bile Acids and Bile Salts
*Mnemonic for Bile Salt Functions:* **E-M-I-T**
*   **E**mulsification: Lower surface tension to break large lipid droplets into smaller ones, increasing surface area for pancreatic lipase.
*   **M**icelles: Form mixed micelles with free fatty acids, monoacylglycerols, and cholesterol to facilitate their absorption by the intestinal mucosa.
*   **I**ntestinal Motility: Stimulate normal gut peristalsis.
*   **T**ransport & Excretion: Provide the only major excretory route for cholesterol (either as free cholesterol solubilized in bile or as bile acids themselves) and aid in the absorption of fat-soluble vitamins (A, D, E, K). 

#### Regulation of Biosynthesis
The synthesis of primary bile acids is strictly regulated to maintain a constant bile acid pool.
*   **Feedback Inhibition:** The end products, [[bile acids]], inhibit the rate-limiting enzyme, 7-alpha-hydroxylase.
*   **Nuclear Receptor Control:** Bile acids (especially chenodeoxycholic acid) bind to and activate the **farnesoid X receptor (FXR)**, a nuclear receptor. Activated FXR suppresses the transcription of the *CYP7A1* gene, decreasing new bile acid synthesis.
*   **Substrate Stimulation:** Dietary cholesterol upregulates the expression of 7-alpha-hydroxylase, increasing bile acid production to eliminate excess cholesterol.

#### Enterohepatic Circulation and Secondary Bile Acids
Once secreted into the [[Parts of GI System|duodenum]], bile salts assist in lipid digestion and are heavily recycled.

| Parameter | Primary Bile Acids | Secondary Bile Acids |
| :--- | :--- | :--- |
| **Site of Formation** | Liver | Intestine |
| **Origin** | Synthesized directly from cholesterol | Produced from primary bile acids by intestinal bacteria |
| **Reactions Involved** | Hydroxylation, side-chain cleavage, conjugation | Deconjugation and 7-alpha-dehydroxylation |
| **Main Examples** | Cholic acid, Chenodeoxycholic acid | Deoxycholic acid, Lithocholic acid |

*   **Recycling (Enterohepatic Circulation):** About 95-98% of bile salts are actively reabsorbed in the terminal ileum via a sodium-bile salt cotransporter, returning to the liver via the portal vein for resecretion. 
*   **Excretion:** Only about 0.5 g/day is lost in feces, which equals the daily amount synthesized *de novo* by the liver. Lithocholic acid undergoes the least enterohepatic circulation.

#### Clinical Significance
*   **[[Cholelithiasis]] (Cholesterol Gallstone Disease):** Occurs when the ratio of cholesterol to conjugated bile salts and phospholipids in the gallbladder is abnormally high. Cholesterol precipitates out of solution forming gallstones. Treatment may include surgical removal or oral administration of chenodeoxycholic acid (Chenodiol) to gradually dissolve the stones.
*   **Pharmacologic Target (Bile Acid Sequestrants):** Drugs like **[[cholestyramine]]** and **[[colestipol]]** bind bile salts in the gut, preventing their reabsorption. This disrupts the [[enterohepatic circulation]], forcing the liver to convert more plasma cholesterol into bile acids to replenish the pool, effectively lowering serum [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]] levels.
*   **Vitamin C deficiency:** Because Vitamin C is required for the 7-alpha-hydroxylase reaction, scurvy can impair primary bile acid synthesis, leading to potential cholesterol accumulation and increased risk of [[atherosclerosis]].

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
