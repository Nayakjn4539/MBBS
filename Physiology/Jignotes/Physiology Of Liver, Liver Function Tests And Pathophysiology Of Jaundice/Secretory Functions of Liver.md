---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Liver, Liver Function Tests And Pathophysiology Of Jaundice
up: 644
---

# Secretory Functions of Liver

The primary secretory function of the liver is the continuous synthesis and secretion of [[bile]]. The human liver secretes approximately 0.5 to 1 liter of bile per day. This secretion is essential for the digestion and absorption of dietary [[lipids]] and serves as a major excretory route for lipid-soluble waste products.

#### Overview of Bile Secretion
Bile secretion occurs in two distinct stages involving different cellular structures within the [[hepatobiliary system]]:

1. **Initial Secretion by Hepatocytes:**
   * The principal functional cells of the liver, the [[Bilirubin Metabolism|hepatocytes]], actively synthesize and secrete the initial portion of bile. 
   * This secretion is rich in [[bile acids]], [[cholesterol]], lecithin, and bile pigments (primarily [[bilirubin]]).
   * It is secreted into minute bile canaliculi that originate between adjacent hepatocytes.
2. **Modification by Ductal Secretion:**
   * Bile flows from the bile canaliculi into terminal bile ductules and then into progressively larger hepatic ducts.
   * As bile flows through these ducts, cholangiocytes (ductal epithelial cells) secrete a watery fluid rich in [[sodium bicarbonate]] (NaHCO3) into the lumen. 
   * This secondary secretion significantly increases the total volume of bile and provides alkalinity to neutralize acidic chyme in the [[Parts of GI System|duodenum]].

> [!warning] Diagram Alert
> Flowchart detailing the two-stage mechanism of bile secretion from hepatocytes through the biliary tree

#### Composition of Hepatic Bile
Bile is an alkaline fluid that contains both organic and inorganic constituents. 

| Component | Characteristics / Average Percentage in Hepatic Bile |
| :--- | :--- |
| **Water** | Constitutes ~97.0% of hepatic bile. |
| **Bile acids / [[Bile salts]]** | ~0.7%; Essential for emulsifying large fat droplets and forming mixed micelles for lipid absorption. |
| **Bile pigments** | ~0.2%; Primarily conjugated bilirubin and biliverdin, which impart the golden-yellow/green color to bile. |
| **[[Phospholipids]]** | ~0.2%; Mainly lecithin (phosphatidylcholine), which aids in cholesterol solubilization. |
| **Cholesterol** | ~0.06%; Excreted via bile to maintain whole-body cholesterol homeostasis. |
| **Inorganic salts** | ~0.7%; Includes [[sodium]], [[potassium]], [[calcium]], chloride, and bicarbonate ions. |

#### Excretory Secretions of the Liver
The liver uses bile to excrete metabolic waste products and toxins that cannot be eliminated by the kidneys:
* **Bilirubin Excretion:** Bilirubin (a breakdown product of [[hemoglobin]]) is extracted from the blood by hepatocytes, conjugated with [[glucuronic acid]] via the enzyme UDP glucuronyl transferase, and actively secreted into the bile canaliculi via the multidrug resistance protein 2 (MRP2) transporter.
* **Xenobiotic Excretion:** Drug metabolites, heavy metals, and environmental toxins detoxified via cytochrome P450 enzymes are secreted into bile for elimination in feces. 

#### Regulation of Biliary Secretion
The secretion of bile is highly regulated by hormonal, neural, and chemical mechanisms to coordinate with the digestive phases:

* **Chemical Regulation ([[Enterohepatic Circulation]]):** The most potent stimulus for bile secretion is the return of bile salts to the liver from the ileum via the portal vein. This recycling process actively drives more bile production by the hepatocytes (a positive feedback loop). Substances that increase the secretion of bile are known as **choleretics**.
* **Hormonal Regulation:**
  * **[[Secretin]]:** Released from intestinal S cells in response to acidic chyme. It strongly stimulates the cholangiocytes of the bile ducts to secrete large quantities of aqueous, bicarbonate-rich fluid.
  * **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK):** Released from intestinal I cells in response to [[fatty acids]] and [[amino acids]]. CCK acts as a **cholagogue**; it induces contraction of the gallbladder and relaxation of the sphincter of Oddi, propelling stored and concentrated bile into the duodenum.
* **Neural Regulation:** Parasympathetic stimulation via the vagus nerve causes weak contraction of the gallbladder and increases hepatic bile flow during the cephalic and gastric phases of digestion.

#### Endocrine Secretory Functions
While bile is the primary exocrine secretion, the liver also secretes important hormones and proteins directly into the systemic circulation:
* **Somatomedin C (IGF-1):** Secreted in response to [[growth hormone]] to mediate tissue and bone growth.
* **Angiotensinogen:** A plasma protein secreted into the blood, serving as the precursor in the [[renin-angiotensin-aldosterone system]].
* **Thrombopoietin:** Promotes the proliferation of megakaryocytes and platelet production.
* **Hepcidin:** A peptide hormone that regulates whole-body iron homeostasis.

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
