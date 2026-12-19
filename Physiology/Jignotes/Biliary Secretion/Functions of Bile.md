---
status: pending
tags: []
subject: Physiology
topic: Biliary Secretion
up: 650
---

# Functions of Bile

[[Bile]] is a complex, alkaline fluid secreted by the liver and stored in the gallbladder. It serves two primary roles: as a digestive fluid essential for lipid assimilation, and as a critical excretory fluid for the elimination of lipid-soluble waste products. The physiologic functions of bile are largely attributed to the presence of [[bile salts]] and [[bile acids]].

#### 1. Digestive and Absorptive Functions
*   **Emulsification of Lipids:** Bile salts and [[phosphatidylcholine]] act as biological detergents. They break down large fat globules into smaller droplets, drastically decreasing surface tension and increasing the surface area available for the action of digestive enzymes.
*   **Formation of Micelles:** Bile salts aggregate to form micelles, which encapsulate the hydrophobic products of lipid digestion (such as [[fatty acids]] and monoglycerides). This solubilizes the lipids in the aqueous environment of the intestinal lumen and ferries them to the [[Absorption of Carbohydrates|enterocytes]] for absorption.
*   **Activation of Pancreatic Lipase:** Bile salts are crucial for activating pancreatic lipase, the primary enzyme responsible for dietary fat digestion.
*   **Absorption of Fat-Soluble Vitamins:** Bile promotes the intestinal absorption of [[Vitamins (Fat Soluble - A, D, E, K)|fat-soluble vitamins]], which include [[vitamin A]], [[vitamin D]], [[vitamin E]], and [[Vitamin K\|vitamin K]]. A deficiency in bile secretion or obstruction of the biliary tract leads to malabsorption of these essential nutrients.

#### 2. Excretory Functions
*   **Excretion of Cholesterol:** Bile provides the sole physiological route for the body to dispose of [[cholesterol]]. It is excreted either in its native form or after being converted into bile acids in the [[Bilirubin Metabolism|hepatocytes]].
*   **Excretion of Bilirubin:** [[Bilirubin]], the metabolic breakdown product of [[hemoglobin]] from senescent red blood cells, is conjugated in the liver and excreted into bile. These bile pigments (bilirubin and biliverdin) impart the characteristic greenish-yellow color to the gallbladder and its contents.
*   **Excretion of Xenobiotics:** The body disposes of various lipid-soluble waste products, drug metabolites, and xenobiotics via biliary excretion.

#### 3. Choleretic Action
*   **Stimulation of Bile Secretion:** Absorbed bile salts that are returned to the liver via the [[enterohepatic circulation]] act as potent choleretics. They directly stimulate the hepatocytes to increase the secretion of more bile.

#### 4. Protective and Regulatory Functions
*   **Neutralization of Acidic Chyme:** Secretions from the bile ductules and ducts contain bicarbonate, which works synergistically with [[pancreatic juice]] to neutralize acidic chyme entering the [[Parts of GI System|duodenum]] from the stomach.
*   **Mucosal Defense:** The biliary ductules secrete [[IgA#Immunoglobulin A|immunoglobulin A]] ([[IgA]]) and mucus, which confer immunological protection and prevent bacterial overgrowth within the biliary tree, particularly during gallbladder storage.

> [!warning] Diagram Alert
> Flowchart illustrating the enterohepatic circulation of bile salts and their role in micelle formation at the intestinal brush border

#### Mnemonic to Remember Bile Functions
**"F-A-C-E-D"**
*   **F** - **F**at emulsification and absorption (including fat-soluble vitamins)
*   **A** - **A**ctivation of pancreatic lipase
*   **C** - **C**holeretic action (stimulates its own secretion)
*   **E** - **E**xcretion of bilirubin, cholesterol, and xenobiotics
*   **D** - **D**efense (IgA secretion) and neutralization of acid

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
