---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 351
---

# Absorption of Lipids

#### 1. Formation of Mixed Micelles
The primary products of lipid digestion (which include [[free fatty acids]], 2-monoacylglycerol, free cholesterol, and lysophospholipids) are highly hydrophobic. To be absorbed by the intestinal mucosa, they must be made water-soluble.
*   **Role of Bile Salts:** [[bile salts]] act as biological detergents. Due to their amphipathic nature, they cluster around the digested lipids to form molecular aggregates known as mixed micelles.
*   **Structure:** mixed micelles are spherical particles with a hydrophilic exterior (facing the aqueous intestinal environment) and a hydrophobic core (containing the lipids and [[Vitamins (Fat Soluble - A, D, E, K)|fat-soluble vitamins]]).
*   **Function:** They act as transport vehicles, carrying the digested lipids through the unstirred fluid layer to the microvillous surface of the jejunal mucosa.

> [!warning] Diagram Alert
> formation of mixed micelles from digested lipids and bile salts at the intestinal brush border

#### 2. Uptake by Enterocytes
Once the mixed micelles reach the brush border of the [[Absorption of Carbohydrates|enterocytes]] (intestinal mucosal cells), the lipid contents are absorbed.
*   **Passive Diffusion:** The lipids leave the micelle and passively diffuse across the apical cell membrane of the enterocytes.
*   **Carrier-Mediated Transport:** The uptake of long-chain fatty acids is additionally enhanced by specific membrane transporters such as fatty acid transport protein 4 (FATP4).
*   **Fate of Bile Salts:** The bile salts are left behind in the intestinal lumen. They travel down to the terminal ileum, where they are reabsorbed into the portal blood, a process known as the [[enterohepatic circulation]].

#### 3. Intracellular Re-esterification
Inside the enterocytes, the absorbed lipid components are reassembled into their complex forms to maintain a concentration gradient that favors continuous absorption.
*   **Activation of Fatty Acids:** long-chain fatty acids are activated to fatty acyl-CoA by the enzyme fatty acyl-CoA synthetase (also known as thiokinase). This step requires the hydrolysis of two high-energy phosphate bonds from ATP.
*   **Monoacylglycerol Pathway:** Two activated fatty acyl-CoA molecules react with one absorbed 2-monoacylglycerol to resynthesize triacylglycerol. This is the major pathway for triacylglycerol synthesis in the intestine.
*   **Other Re-esterifications:** Absorbed free cholesterol is esterified to cholesteryl esters by the enzyme acyl-CoA cholesterol acyltransferase (ACAT). Similarly, lysophospholipids are re-acylated to form [[phospholipids]].

#### 4. Assembly and Secretion of Chylomicrons
Resynthesized lipids are highly hydrophobic and cannot be transported directly in the aqueous blood plasma. They must be packaged into specific lipoprotein particles.
*   **Assembly:** In the [[endoplasmic reticulum]] and [[Golgi apparatus]], the newly synthesized [[triacylglycerols]] and cholesteryl esters group together to form a hydrophobic core. This core is surrounded by a hydrophilic shell composed of phospholipids, unesterified [[cholesterol]], and a specific structural protein called apolipoprotein B-48 (Apo B-48).
*   **Secretion:** The resulting particles, known as nascent [[chylomicrons]], are secreted from the basolateral side of the enterocytes via exocytosis.
*   **Transport Route:** Because chylomicrons are too large to enter the blood capillaries, they enter the lymphatic vessels (lacteals) within the intestinal villi. The lymph carrying these particles (called chyle) gives a milky appearance. It travels through the thoracic duct and eventually empties into the systemic circulation at the left subclavian vein.

> [!warning] Diagram Alert
> sequence of intracellular re esterification and assembly of chylomicrons inside the enterocyte

#### 5. Absorption of Short and Medium-Chain Fatty Acids
The absorption of short-chain fatty acids (SCFA, 2-6 carbons) and medium-chain fatty acids (MCFA, 8-14 carbons) bypasses several steps required by longer chains.
*   They do not require mixed micelles for absorption due to their higher inherent water solubility.
*   They do not undergo re-esterification inside the enterocytes.
*   They are not packaged into chylomicrons.
*   Instead, they diffuse directly from the enterocytes into the portal blood, where they bind to [[Albumin|serum albumin]] and are transported directly to the liver for immediate energy utilization.

**Comparison of Fatty Acid Absorption Pathways**

| Feature | short-chain fatty acids & medium-chain fatty acids | long-chain fatty acids |
| :--- | :--- | :--- |
| **Micelle Formation** | Not required | Absolutely essential |
| **Intracellular Fate** | Pass directly through the cell | Re-esterified into triacylglycerol |
| **Transport Vehicle** | Bound to serum albumin in portal blood | Packaged into chylomicrons |
| **Entry into Circulation** | Directly into portal vein (to liver) | Enters lacteals (lymphatic system) |

#### 6. Clinical Significance: Lipid Malabsorption
Disturbances in the digestion or absorption of lipids lead to the accumulation of excess fat in the feces, a condition termed steatorrhea.
*   **Pancreatic Insufficiency:** Conditions like [[cystic fibrosis]] or [[chronic pancreatitis]] lead to a lack of pancreatic lipase, resulting in unsplit fat (intact triacylglycerols) in the feces.
*   **Biliary Obstruction:** gallstones or liver diseases block bile flow. Without bile salts, mixed micelles cannot form, severely impairing the absorption of long-chain fatty acids and fat-soluble vitamins. This results in split fat (free fatty acids and monoacylglycerols) in the feces.
*   **Intestinal Diseases:** Conditions that reduce the absorptive surface area, such as [[celiac disease]], [[Crohn's disease]], or extensive surgical bowel resection (short bowel syndrome).

> **Mnemonic for Lipid Absorption:**
> **M**y **U**ncle **R**eally **A**dores **S**teak
> **M**icelles (Formation)
> **U**ptake (by Enterocytes)
> **R**e-esterification (Inside the cell)
> **A**ssembly (into Chylomicrons)
> **S**ecretion (into Lymphatics)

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
