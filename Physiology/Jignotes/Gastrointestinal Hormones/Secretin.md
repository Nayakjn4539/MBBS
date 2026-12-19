---
status: pending
tags: []
subject: Physiology
topic: Gastrointestinal Hormones
up: 612
---

# Secretin

### Structure and Discovery
Secretin belongs to the secretin family of gastrointestinal hormones, which also includes [[glucagon]], [[vasoactive intestinal peptide]] (VIP), and gastric inhibitory polypeptide (GIP). Historically, it holds the distinction of being the very first Functional Organization Of The Human Body And Control Of Internal Environment discovered, identified by physiologists William Maddock Bayliss and Ernest Henry Starling. 

### Source and Synthesis
*   **Site of Production:** Secretin is primarily secreted by the S cells located in the mucosal lining of the upper small intestine, particularly the [[Parts of GI System|duodenum]] and jejunum.
*   **Precursor:** It is stored in its inactive form, known as prosecretin, within the S cells. 

### Stimuli for Secretion
*   **Primary Stimulus:** The most potent trigger for the release of secretin is the arrival of highly acidic chyme (specifically, [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] with a pH less than 4.5 to 5.0) from the stomach into the duodenum. 
*   **Secondary Stimuli:** Products of protein digestion can also stimulate its secretion to a lesser extent.

> [!warning] Diagram Alert
> flowchart showing the regulation of secretin release by acidic chyme, its action on the pancreas to release bicarbonate, and the resulting negative feedback loop as the intestinal pH normalizes

### Mechanism of Action
Secretin exerts its physiological effects on target cells through a [[G Proteins|G-protein coupled receptor]] pathway. It acts on the cell membrane enzyme adenylate cyclase, which subsequently increases the intracellular formation of the second messenger [[cyclic AMP]] ([[Adenylyl Cyclase-cAMP System\|cAMP]]). 

### Physiological Functions
The overarching goal of secretin is to neutralize the acidic environment of the duodenum to protect the [[intestinal mucosa]] and provide an optimal pH for the function of pancreatic enzymes. 

*   **Effects on the Pancreas:** It stimulates the pancreatic duct cells to secrete a copious volume of [[pancreatic juice]] that is highly rich in bicarbonate ions (HCO3â») and water (the aqueous component). 
*   **Effects on the Stomach:** It acts as an enterogastrone, meaning it inhibits gastric acid secretion. Furthermore, it decreases gastric motility, thereby delaying [[gastric emptying]] to allow the duodenum adequate time to process the incoming acid and nutrients.
*   **Effects on the Biliary System:** It stimulates biliary secretion, specifically increasing the secretion of bicarbonate and water from the bile ducts into the [[bile]]. 
*   **Synergistic Actions:** Secretin significantly augments the action of [[cholecystokinin]] (CCK) to produce an alkaline, enzyme-rich pancreatic secretion.

### Summary of Secretin Actions
| Target Organ | Major Physiological Action | Purpose |
| :--- | :--- | :--- |
| **[[Pancreas]]** | Increases secretion of bicarbonate and water. | Neutralizes acidic chyme to protect the duodenum. |
| **Stomach** | Inhibits gastric acid secretion and decreases gastric emptying. | Slows down the delivery of acid to the intestine. |
| **Liver / Biliary System** | Increases bicarbonate and water secretion in bile ducts. | Further aids in the neutralization of intestinal contents. |

> **Mnemonic to Remember Secretin's Primary Role:**
> **"Secretin is Nature's Antacid"**
> *It senses acid, stops the stomach from making more acid, and tells the pancreas to secrete bicarbonate (an antacid) to neutralize it.*

### Applied Physiology: The Secretin Stimulation Test
The physiological properties of secretin are utilized clinically to evaluate the exocrine function of the pancreas. 
*   **Procedure:** A standardized dose of secretin (e.g., 12.5 units/kg) is administered intravenously.
*   **Measurement:** The volume and bicarbonate concentration of the resulting pancreatic juice are collected and measured over a period of time. 
*   **Clinical Significance:** A normal response displays a reciprocal increase in bicarbonate concentration and secretion volume, alongside a relative fall in chloride and amylase concentration (due to dilution). An impaired response can indicate pancreatic deficiencies, such as those seen in [[chronic pancreatitis]] or [[cystic fibrosis]].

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
