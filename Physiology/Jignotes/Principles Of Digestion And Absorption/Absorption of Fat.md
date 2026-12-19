---
status: pending
tags: []
subject: Physiology
topic: Principles Of Digestion And Absorption
up: 700
Date: 2026-09-18
Time: 19:13
video link:
---

# Absorption of Fat

### Prerequisites for Fat Absorption
Dietary lipids, predominantly in the form of [[triglycerides]], are insoluble in water and must be broken down and emulsified before they can be absorbed. Digestion principally occurs in the [[Parts of GI System|duodenum]] where pancreatic lipase and its cofactor, colipase, hydrolyze the triglycerides into [[free fatty acids]] and 2-monoglycerides. 

### Role of Micelles in Lipid Transport
Because the products of [[lipolysis]] are hydrophobic, they cannot cross the aqueous environment of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] on their own. 
*   **Micelle Formation:** [[Bile salts]], synthesized in the liver, possess both hydrophilic and hydrophobic domains (amphipathic property). Together with lecithin and [[cholesterol]], they aggregate to form cylindrical disks called micelles. 
*   **Transport Mechanism:** Micelles incorporate free fatty acids, monoglycerides, and [[Vitamins (Fat Soluble - A, D, E, K)|fat-soluble vitamins]] into their hydrophobic centers, drastically increasing their solubility in the intestinal fluid.
*   **Delivery:** These structures act as ferries, carrying the lipids down their concentration gradient through the unstirred layer to the brush border of the [[Absorption of Carbohydrates|enterocytes]]. 
*   **Release:** Upon reaching the apical membrane of the intestinal mucosal epithelial cells, the micelles dissociate, leaving the bile salts in the lumen while the released lipids passively diffuse into the cell.

> [!warning] Diagram Alert
> Flowchart illustrating the pathway of fat absorption: from micelle formation in the intestinal lumen, passive diffusion into the enterocyte, re-esterification in the smooth endoplasmic reticulum, packaging into chylomicrons, and exocytosis into the central lacteals

### Intracellular Processing within Enterocytes
Once inside the enterocytes, the fate of the [[fatty acids]] is determined strictly by their carbon chain length.

| Lipid Type | Mechanism of Transport | Destination |
| :--- | :--- | :--- |
| **Short-chain and Medium-chain fatty acids** (<10-12 carbon atoms) | Highly water-soluble; pass directly through the [[Absorption of Carbohydrates\|enterocyte]] unmodified via active transport. | Directly enter the portal blood to be transported to the liver. |
| **Long-chain fatty acids** and **2-monoglycerides** | Transported to the [[Cytoplasm and its organelles\|smooth endoplasmic reticulum]] where they are re-esterified to form new triglycerides. | Packaged into [[chylomicrons]] for lymphatic transport. |

### Formation and Secretion of Chylomicrons
*   **Packaging:** Within the smooth endoplasmic reticulum and [[Golgi apparatus]], the newly synthesized triglycerides (making up about 85% of the structure) are aggregated with cholesterol, [[phospholipids]], and specific apoproteins to form lipid-protein complexes known as chylomicrons. 
*   **Exocytosis:** Because chylomicrons are too large to pass through the fenestrations of standard blood capillaries, they exit the basolateral surface of the enterocytes via exocytosis. 
*   **Lymphatic Uptake:** Once in the interstitial space, they are absorbed into highly permeable lymphatic capillaries known as central lacteals located within the intestinal villi. 
*   **Systemic Circulation:** The lipid-rich lymph travels through the lymphatic system and empties into the thoracic duct, finally entering the systemic venous circulation. By utilizing this route, absorbed dietary fats completely bypass the liver during their initial circulation.

### Absorption of Fat-Soluble Vitamins
The absorption of fat-soluble vitamins is highly dependent on the same micellar transport system used by dietary fats. If the concentration of luminal [[bile acids]] falls below the critical micellar concentration, patients can easily become deficient in these essential vitamins. 

*Mnemonic:* **KADE is FAT** 
(Vitamins **K**, **A**, **D**, and **E** are **FAT**-soluble and require normal fat absorption mechanisms to enter the body).

### Clinical Physiology & Applied Aspects
*   **Steatorrhea:** A clinical condition characterized by the presence of excess fat in the stool, resulting in bulky, pale, and foul-smelling feces. It most commonly occurs due to a lack of bile salts (e.g., biliary obstruction) or a lack of pancreatic lipase (e.g., pancreatic deficiency or [[cystic fibrosis]]). 
*   **[[Malabsorption Syndrome]]:** Extensive surgical removal or bypass of the small intestine (known as short gut syndrome) severely compromises overall nutrient absorption. Specifically, resection of the terminal ileum impairs the [[enterohepatic circulation]] and prevents the reabsorption of bile acids. The unabsorbed bile acids enter the colon, stimulating chloride secretion and causing severe [[Epidemiology & control of acute diarrheal disease|diarrhea]], concurrent with deficient fat absorption and marked deficiencies in fat-soluble vitamins.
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
