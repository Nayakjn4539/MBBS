---
status: pending
tags: []
subject: Physiology
topic: Biliary Secretion
up: 651
---

# Bile Acids

### Synthesis and Types of Bile Acids

Bile acids are steroid acids synthesized primarily in the liver from [[cholesterol]]. They are the major organic constituents of [[bile]] and play a crucial role in the digestion and absorption of dietary lipids. 

Once synthesized, bile acids are conjugated with the amino acids [[glycine]] or taurine to lower their pKa, making them more water-soluble at intestinal pH. These conjugated bile acids readily bind with sodium or potassium to form **[[bile salts]]**.

#### Classification of Bile Acids

| Type | Origin | Examples |
| :--- | :--- | :--- |
| **[[Primary bile acids]]** | Synthesized directly from cholesterol by [[Bilirubin Metabolism\|hepatocytes]] in the liver. | [[Cholic acid]], [[Chenodeoxycholic acid]] |
| **[[Secondary bile acids]]** | Formed in the small intestine and colon via dehydroxylation of primary bile acids by intestinal bacteria. | Deoxycholic acid, Lithocholic acid |

> [!warning] Diagram Alert
> flowchart showing the synthesis of primary bile acids from cholesterol in the liver and their conversion to secondary bile acids by intestinal bacteria

### Functions of Bile Acids

1. **Emulsification of Dietary Fats:**
   * Bile salts have both a hydrophilic and a hydrophobic face (amphipathic nature). 
   * They exert a **detergent action** on fat particles in the food, decreasing the surface tension of the particles and allowing intestinal agitation to break fat globules into minute sizes.
2. **Formation of Micelles:**
   * Bile salts spontaneously aggregate to form cylindrical, spherical, or disk-like structures called micelles.
   * The hydrophobic cores of the micelles surround digested lipids (fatty acids, monoglycerides, and cholesterol), while the hydrophilic outer surfaces interface with the aqueous intestinal fluid.
   * **"Ferrying" Action:** Micelles act as transport vehicles, carrying insoluble lipid digestion products to the brush border of the intestinal epithelium for absorption.
3. **Absorption of [[Vitamins#Fat-Soluble Vitamins|Fat-soluble vitamins]]:**
   * Micelles are essential for the adequate absorption of vitamins A, D, E, and K.
   * *Mnemonic:* **KADE** is fat (Vitamins **K**, **A**, **D**, **E** require fat and bile for absorption).
4. **Excretion of Waste Products:**
   * Bile serves as the major excretory route for cholesterol and [[bilirubin]] (bile pigments).
5. **Choleretic Action:**
   * Bile salts themselves are powerful **choleretics**; their reabsorption and return to the liver strongly stimulate the hepatocytes to secrete more bile.

### The Enterohepatic Circulation

The [[enterohepatic circulation]] is the continuous recycling pathway of bile salts between the liver and the intestine. This mechanism prevents the rapid depletion of the body's bile acid pool.

* **Secretion:** Hepatocytes actively secrete conjugated bile salts into the bile canaliculi via the bile salt export pump (BSEP).
* **Action:** Bile travels to the [[Parts of GI System|duodenum]] (aided by [[cholecystokinin]] which contracts the gallbladder and relaxes the sphincter of Oddi) and participates in fat digestion.
* **Reabsorption:** About 90% to 95% of bile salts are reabsorbed into the blood from the terminal ileum via specialized sodium-dependent bile acid cotransporters.
* **Return:** Reabsorbed bile salts travel through the portal vein back to the liver.
* **Extraction:** The liver efficiently extracts these bile salts from the portal blood and re-secretes them into the bile.
* **Frequency:** The entire bile acid pool circulates 6 to 8 times per day. The small percentage (5-10%) lost in feces is replaced by new hepatic synthesis from cholesterol.

> [!warning] Diagram Alert
> schematic representation of the enterohepatic circulation showing liver secretion gallbladder storage intestinal transit ileal reabsorption and portal venous return

### Biliary Secretion Mechanism

Bile is formed through two main stages:
1. **Hepatic Secretion (Primary Bile):** Hepatocytes secrete bile acids, [[phosphatidylcholine]] (lecithin), and cholesterol into bile canaliculi. This primary secretion is an active process that drives the osmotic flow of water and electrolytes.
2. **Ductal Modification:** As bile flows through the biliary ductules and hepatic ducts, cholangiocytes (duct epithelial cells) secrete a watery, sodium bicarbonate-rich fluid. This secondary secretion is heavily stimulated by the hormone **[[secretin]]**, which helps neutralize acidic chyme entering the duodenum.

### Clinical and Applied Physiology

#### Gallstone Disease (Cholelithiasis)
* Normal bile contains a precise ratio of bile acids, phosphatidylcholine, and cholesterol (approximately 10:3:1).
* If the liver secretes excess cholesterol, or if there is a deficit of bile salts/lecithin, the bile becomes supersaturated. 
* Cholesterol precipitates out of the micellar solution, forming cholesterol gallstones.
* Factors promoting this include prolonged fasting, obesity, and excess [[estrogen]] (which increases hepatic cholesterol secretion).

#### [[Malabsorption Syndrome]] and Ileal Resection
* If the terminal ileum is diseased (e.g., [[Crohn disease]]) or surgically resected, bile salts cannot be adequately reabsorbed.
* The loss of bile salts in feces exceeds the liver's synthetic capacity, leading to a depleted bile acid pool.
* Deficient micelle formation results in fat malabsorption and **steatorrhea** (excess fat in stool). 
* Unabsorbed bile acids entering the colon act as secretagogues, stimulating colonic water and chloride secretion, which causes severe watery diarrhea.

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
