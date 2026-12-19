---
status: pending
tags: []
subject: Physiology
topic: Metabolism By Liver
up: 750
---

# Enterohepatic Circulation

**Enterohepatic Circulation** is the continuous, cyclic process by which specific substancesâ€”primarily [[bile salts]] and [[bile acids]]â€”are secreted by the liver into the [[bile]], transit through the biliary tract into the small intestine, and are subsequently reabsorbed into the portal venous system to be returned to the [[Bilirubin Metabolism|hepatocytes]] for re-secretion.

> [!warning] Diagram Alert
> Flowchart demonstrating the enterohepatic circulation of bile salts from the liver to the intestine and back via the portal vein

#### Mechanism and Steps of Enterohepatic Circulation
The recycling of bile salts and bile acids is highly efficient, conserving essential molecules required for fat digestion.

1. **Synthesis and Conjugation:**
   * The liver synthesizes [[primary bile acids]] (e.g., [[cholic acid]]) from [[cholesterol]].
   * These are conjugated with amino acids to form conjugated bile salts, making them more water-soluble.
2. **Biliary Secretion:**
   * Conjugated bile salts are actively secreted into the bile canaliculi and stored/concentrated in the gallbladder.
3. **Intestinal Phase:**
   * Following a meal, [[cholecystokinin]] (CCK) stimulates gallbladder contraction, releasing bile into the [[Parts of GI System|duodenum]]. 
   * In the small intestine, bile salts emulsify dietary fats and form mixed micelles to facilitate fat absorption.
4. **Bacterial Modification:**
   * In the distal intestine and colon, intestinal bacteria deconjugate and dehydroxylate the primary bile acids, converting them into [[secondary bile acids]] (which are more hydrophobic).
5. **Reabsorption:**
   * **Active Transport:** Approximately 95% of the bile salts are actively reabsorbed in the terminal ileum.
   * **Passive Diffusion:** The unconjugated, highly hydrophobic secondary bile acids are passively reabsorbed across the colonic mucosa.
   * The unabsorbed fraction (about 5%) is excreted in the feces.
6. **Return to the Liver:**
   * Reabsorbed bile acids and salts enter the portal circulation bound to plasma proteins.
   * Hepatocytes highly efficiently extract them from the portal blood and re-secrete them into the bile, completing the cycle.

#### Physiological Significance
* **Metabolite Conservation:** Prevents the loss of important metabolites from the body and ensures their repetitive utilization.
* **Energy Efficiency:** The liver only needs to synthesize a small amount of new bile acids (approx. 200 to 500 mg/day) to compensate for the daily fecal loss, saving substantial cellular energy.
* **Maintenance of the Bile Acid Pool:** Maintains an adequate bile acid pool essential for continuous lipid digestion and absorption of [[Vitamins (Fat Soluble - A, D, E, K)|fat-soluble vitamins]].
* **Cholesterol Homeostasis:** Facilitates the elimination of cholesterol from the body, as bile acid synthesis and subsequent fecal loss of the 5% unabsorbed bile acids is a primary route of cholesterol excretion.

#### Substances Undergoing Enterohepatic Circulation
| **Substance** | **Role/Significance in Enterohepatic Circulation** |
| :--- | :--- |
| **Bile Salts and Bile Acids** | The primary physiological molecules utilizing this loop; 95% are recycled to maintain the bile acid pool. |
| **[[Bilirubin Metabolism\|Urobilinogen]]** | A byproduct of bilirubin metabolism by [[Intestinal Bacterial Flora\|intestinal flora]]; roughly 20% is reabsorbed into the portal blood and either re-excreted in bile or processed by the kidneys (giving urine its yellow color). |
| **Certain Pharmacological Drugs** | Many drugs (e.g., [[estrogens]] in [[oral contraceptive pills]], antibiotics) undergo hepatic conjugation, biliary excretion, intestinal bacterial deconjugation, and reabsorption. This prolongs their biological half-life and therapeutic or toxic effects. |

#### Clinical and Applied Aspects
* **[[Malabsorption Syndrome]] / Terminal Ileum Resection:** Surgical removal or disease of the terminal ileum (e.g., [[Crohn's disease]]) disrupts the active reabsorption of bile salts. This depletes the bile acid pool, leading to defective fat absorption and steatorrhea (fatty stool).
* **[[Gallstone Formation]] ([[Cholelithiasis]]):** A disruption in the enterohepatic circulation can lower the concentration of bile salts in the gallbladder, causing cholesterol to precipitate and form cholesterol gallstones.
* **Blind Loop Syndrome:** Bacterial overgrowth in the small intestine can prematurely deconjugate bile salts. Unconjugated bile salts are absorbed too early in the upper tract, preventing them from assisting in fat digestion, mimicking malabsorption.

> **Mnemonic for the flow of Enterohepatic Circulation:**
> **L I P S**
> **L**iver (secretes into bile)
> **I**ntestine (acts on fats, gets reabsorbed)
> **P**ortal Vein (carries it back)
> **S**ystemic pool protection (saves resources)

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
