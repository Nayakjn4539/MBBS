---
status: pending
tags: []
subject: Physiology
topic: Biliary Secretion
up: 652
---

# Bile Salts

### Bile Salts and Biliary Secretion

**Definition and Synthesis**
Bile salts are the primary functional components of [[bile]] that act as biological detergents to aid in the digestion and absorption of dietary lipids. 
*   They are synthesized in the liver from [[cholesterol]].
*   The human liver produces approximately 200 to 500 mg of bile salts per day.
*   While the normal synthesis rate averages 0.5 g/day, the actual secretion rate into the intestine is about 30 g/day due to the continuous recycling mechanism.
*   They are actively transported across the apical membrane of [[Bilirubin Metabolism|hepatocytes]] into the bile canaliculi via an adenosine triphosphatase (ATPase) transporter known as the bile salt export pump (BSEP).

---

### Composition and Role in Bile
Bile is a micellar solution produced by the liver and stored in the gallbladder.
*   **Optimal Ratio**: In normal canalicular bile, the ratio of [[bile acids]] to [[phosphatidylcholine]] (lecithin) to cholesterol is strictly maintained at approximately 10:3:1. 
*   **Osmotic Force**: The active secretion of these solutes drives the concomitant movement of water and electrolytes across tight junctions into the biliary ductules.
*   **Concentration**: During storage in the gallbladder, water is reabsorbed, leading to a high concentration of bile salts in gallbladder bile compared to hepatic bile.

| Feature | Hepatic Bile | Gallbladder Bile |
| :--- | :--- | :--- |
| **Water Content** | 97.5 - 98% | 85 - 92% |
| **Bile Salts Concentration** | Less (approx. 1.1 g/dL or 10-20 mmol/L) | More (approx. 6 g/dL or 50-200 mmol/L) |
| **pH** | Alkaline (8-8.5) | Acidic (about 7.0-7.4) |

---

### Physiological Functions of Bile Salts

**1. Emulsification and Absorption of [[Lipids]]**
*   **Amphipathic Nature**: Bile salts possess both hydrophilic and hydrophobic domains. 
*   **Micelle Formation**: Along with lecithin and cholesterol, they form cylindrical disks known as micelles in the aqueous environment of the intestinal lumen. 
*   **Transport**: These micelles act to "ferry" the products of lipid digestion (like [[free fatty acids]], monoglycerides, and free cholesterol) to the membrane of the intestinal mucosal epithelial cells where they are absorbed. Essentially no cholesterol can be absorbed without this ferrying function of the micelles.
*   **Enzyme Interaction**: Bile acids adsorb to the surface of oil droplets and cause pancreatic lipase to dissociate. This requires colipase (a bridging molecule secreted in [[pancreatic juice]]) to anchor the [[lipase]] to the oil droplet despite the presence of bile acids.

**2. Absorption of Fat-Soluble Vitamins**
*   Bile salts are absolutely essential for the intestinal absorption of fat-soluble vitamins. 
*   *Mnemonic to remember fat-soluble vitamins: **"KADE"** (Vitamins K, A, D, and E).* Defective fat absorption invariably leads to the malabsorption of these vitamins.

**3. Solubilization of Cholesterol**
*   Bile salts and lecithin solubilize cholesterol, keeping it suspended in bile. This prevents the precipitation of cholesterol and the formation of gallstones in the gallbladder.

**4. Laxative Action**
*   They act as a physiological purgative, promoting gastrointestinal motility.

> [!warning] Diagram Alert
> Cross-sectional structure of a mixed micelle showing the arrangement of bile acids, phosphatidylcholine, and dietary lipids

---

### Enterohepatic Circulation
The body vigorously conserves its pool of bile salts through a highly efficient recycling loop known as the enterohepatic circulation.
1.  Conjugated bile salts are secreted from the biliary tract into the small intestine.
2.  After assisting in lipid digestion, the majority of bile salts are actively reabsorbed in the terminal portion of the ileum.
3.  They enter the portal blood and are transported back to the liver.
4.  Hepatocytes extract them from the portal circulation and quickly re-secrete them into the bile.
5.  **Compensatory Synthesis**: If this circulation is interrupted (e.g., via a bile fistula that empties bile to the exterior, or due to ileal resection), the liver actively senses the loss and ramps up the production of new bile salts 6 to 10-fold to restore normal levels.

> [!warning] Diagram Alert
> Flowchart demonstrating the enterohepatic circulation of bile salts between the liver, small intestine, and portal vein

---

### Applied Physiology and Clinical Aspects

**1. [[Bile Salts|Steatorrhea]] (Fat Malabsorption)**
*   **Pathophysiology**: A deficiency of bile salts (due to biliary obstruction, severe [[Chronic Liver Disease|liver disease]], or resection of the terminal ileum) leads to an inability to form micelles. 
*   **Clinical Consequence**: Undigested and unabsorbed fats are passed in the feces, resulting in foul-smelling, bulky stools known as steatorrhea. This also leads to severe deficiencies in fat-soluble vitamins.

**2. Gallstones ([[Cholelithiasis]])**
*   **Pathophysiology**: Human bile is often supersaturated with cholesterol. When the concentration of cholesterol is excessively high or the concentration of bile salts and lecithin is too low, the 10:3:1 ratio is disrupted.
*   **Stone Formation**: This supersaturation causes cholesterol to precipitate out of the micellar solution to form cholesterol crystals, which grow into cholesterol stones. 
*   **Contributing Factors**: Bile stasis (decreased gallbladder emptying) and the presence of nucleation factors (such as mucus glycoproteins) strongly favor stone formation.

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
