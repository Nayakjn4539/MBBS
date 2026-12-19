---
status: pending
tags: []
subject: Biochemistry
topic: Cholesterol
up: 391
---

### Chenodeoxycholic Acid

Chenodeoxycholic acid is one of the two major [[Primary bile acids]] synthesized directly from Cholesterol in the human Liver. It plays an essential role in the digestion and absorption of dietary lipids, the regulation of Cholesterol metabolism, and the maintenance of cholesterol solubility in [[Bile]]. 

#### Biosynthesis and Chemistry
The synthesis of Chenodeoxycholic acid is a major catabolic pathway for the elimination of the steroid ring from the body. 

*   **Precursor:** Cholesterol.
*   **Site of Synthesis:** Exclusively in the Hepatocytes of the Liver.
*   **Rate-Limiting Enzyme:** The committed step is catalyzed by 7-alpha-hydroxylase (CYP7A1), a Cytochrome P450 monooxygenase located in the smooth endoplasmic reticulum. 
*   **Chemical Structure:** It is a 24-carbon steroid derivative (a C24 compound) containing two hydroxyl groups (a diol) and terminating in a carboxyl group.

> [!warning] Diagram Alert
> flowchart showing the synthesis of chenodeoxycholic acid from cholesterol in the liver, its conjugation with amino acids, and subsequent bacterial conversion to lithocholic acid in the intestine

#### Conjugation and Secretion
Before being secreted into the biliary system, Chenodeoxycholic acid undergoes conjugation to increase its solubility and amphipathic properties.

*   **Conjugating Agents:** The carboxyl group of the bile acid forms an amide bond with either [[Glycine]] or [[Infant Feeding and Breastfeeding|Taurine]]. 
*   **Products Formed:** This produces Glycochenodeoxycholic acid and Taurochenodeoxycholic acid.
*   **Physiological Purpose:** Conjugation lowers the pKa of the molecule. At the alkaline pH of Bile, these conjugated acids are fully ionized and carry a negative charge, converting them into [[Bile salts]]. Ionized bile salts are vastly superior detergents/emulsifiers compared to their unconjugated protonated forms. 

#### Enterohepatic Circulation and Bacterial Modification
Once secreted into the [[Parts of GI System|Small intestine]], Chenodeoxycholic acid participates in lipid digestion and is subsequently acted upon by the gut microbiome.

*   **Formation of Secondary Bile Acids:** Intestinal bacteria possess enzymes that deconjugate (remove Glycine/Taurine) and dehydroxylate (remove the alpha-hydroxyl group at carbon 7) the primary bile acids. 
*   **Product:** Chenodeoxycholic acid is converted into Lithocholic acid, which is a Secondary bile acid.
*   **Reabsorption:** While most bile salts are efficiently reabsorbed in the Terminal ileum via [[Enterohepatic circulation]], Lithocholic acid is notable for undergoing the *least* amount of enterohepatic circulation and is primarily excreted in the Feces.

| Feature | Primary Bile Acid | Secondary Bile Acid |
| :--- | :--- | :--- |
| **Name** | Chenodeoxycholic acid | Lithocholic acid |
| **Site of Formation** | Liver | Small intestine |
| **Agent of Conversion** | Hepatic enzymes (e.g., 7-alpha-hydroxylase) | Intestinal bacteria |
| **Enterohepatic Recirculation** | Highly efficient | Least efficient |

#### Physiological Functions
1. **Lipid Emulsification:** As an amphipathic molecule, it acts as a powerful detergent, breaking down large fat globules into microscopic Micelles. This drastically increases the surface area for Pancreatic lipase to digest [[Triacylglycerols]] into [[Fatty acids]] and Monoglycerides.
2. **Cholesterol Solubilization:** Alongside [[Phospholipids]] (like lecithin), it maintains Cholesterol in a soluble state within the [[Bilirubin Metabolism|Gallbladder]], preventing the precipitation of cholesterol crystals.
3. **Metabolic Regulation:** Chenodeoxycholic acid is a potent signaling molecule. It binds to and activates the Farnesoid X receptor (FXR), a nuclear bile acid-binding receptor. 
    *   *Effect:* Activation of FXR downregulates the transcription of the 7-alpha-hydroxylase gene, providing negative feedback that halts further Bile acid synthesis.

#### Clinical Significance
**[[Cholelithiasis]] (Cholesterol Gallstones)**
When the ratio of Bile salts and Phospholipids to Cholesterol drops, the bile becomes supersaturated, leading to the precipitation of Cholesterol gallstones.

*   **Therapeutic Application:** Exogenous Chenodeoxycholic acid (pharmacologically known as Chenodiol) is administered orally as a medical treatment to dissolve these gallstones.
*   **Mechanism of Action:** 
    1. It expands the recirculating Bile acid pool, correcting the bile salt-to-cholesterol ratio.
    2. It inhibits the rate-limiting step of Cholesterol biosynthesis (via inhibition of [[HMG-CoA reductase|HMG CoA reductase]]), directly lowering biliary cholesterol secretion.
*   **Clinical Outcome:** Leads to the gradual dissolution of the stones over months to years in patients who are poor surgical candidates for [[Cholecystectomy]].

> **Mnemonic:** 
> To remember the Primary to Secondary bile acid conversions:
> * **C**holic acid becomes **D**eoxycholic acid (**C**hildren **D**evelop)
> * **C**henodeoxycholic acid becomes **L**ithocholic acid (**C**heno leaves a **L**itho [stone])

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
