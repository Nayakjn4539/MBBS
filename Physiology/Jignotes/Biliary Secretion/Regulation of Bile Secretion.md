---
status: pending
tags: []
subject: Physiology
topic: Biliary Secretion
up: 654
---

# Regulation of Bile Secretion

The secretion of **[[bile]]** and the emptying of the **gallbladder** are tightly regulated by a combination of hormonal, neural, and chemical factors to ensure that bile is delivered to the **[[Parts of GI System|duodenum]]** exactly when needed for the digestion and absorption of fats. 

#### 1. Hormonal Regulation
Hormones are the primary controllers of both the volume of bile secreted by the liver and the release of stored bile from the gallbladder.

*   **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK)**: 
    *   **Stimulus:** The presence of fatty foods (fatty acids) and amino acids in the **duodenum** stimulates the release of CCK from the **I cells** of the intestinal mucosa.
    *   **Action:** CCK is the most potent **cholagogue** (a substance that stimulates gallbladder emptying). It acts via the bloodstream to cause strong contractions of the **gallbladder** smooth muscle and simultaneous relaxation of the **sphincter of Oddi**. This coordinated action forcefully ejects concentrated bile into the duodenal lumen.
*   **[[Secretin]]**:
    *   **Stimulus:** The entry of highly acidic **chyme** from the stomach into the duodenum stimulates the **S cells** of the intestinal mucosa to release secretin.
    *   **Action:** Secretin travels via the bloodstream and stimulates the epithelial cells lining the **bile ductules** and ducts. It causes a copious secretion of a watery, **[[sodium bicarbonate]]**-rich fluid. 
    *   **Significance:** This bicarbonate-rich secretion adds significantly to the total volume of hepatic bile and helps neutralize the acidic chyme in the duodenum.

#### 2. Chemical Regulation: The Role of Bile Salts
The most important stimulus for the production of bile by the **[[Bilirubin Metabolism|hepatocytes]]** themselves is the presence of bile salts.

*   **Choleretics**: Substances that increase the secretion of bile from the **liver** are known as choleretics. **[[Bile salts]]** are the most powerful physiological choleretics.
*   **[[Enterohepatic Circulation]]**: 
    *   Normally, about 94% of the bile salts released into the intestine are reabsorbed in the terminal **ileum** and returned to the liver via the **portal vein**.
    *   As these absorbed bile salts enter the liver, they strongly stimulate the hepatocytes to secrete even more bile. 
    *   *Clinical Correlation:* The rate of hepatic bile secretion is directly proportional to the amount of bile salts recycling through the enterohepatic circulation. If bile salts are lost (e.g., via a biliary fistula or ileal resection), the rate of bile secretion initially drops until the liver synthesizes new bile salts to replace them.

#### 3. Neural Regulation
While less dominant than hormonal control, the autonomic nervous system plays a supplementary role.

*   **Parasympathetic Nervous System**: 
    *   Stimulation of the **vagus nerve** (which occurs during the cephalic and gastric phases of digestion) causes a weak contraction of the **gallbladder**.
    *   It also provides a minor stimulatory effect on hepatic bile production.
*   **Sympathetic Nervous System**: 
    *   Sympathetic stimulation generally inhibits bile secretion and promotes gallbladder relaxation, allowing it to fill.

---

### Integration: Phases of Bile Secretion
The regulation of bile secretion can be integrated into the three classic phases of digestion:

1.  **Cephalic Phase**: The sight, smell, or thought of food triggers **vagal stimulation**, causing a slight increase in hepatic bile secretion and weak gallbladder contraction.
2.  **Gastric Phase**: Stomach distension activates local and vagovagal reflexes, maintaining a low level of stimulatory input to the liver and gallbladder.
3.  **Intestinal Phase**: This is the major phase. The entry of acidic and fat-rich chyme into the duodenum triggers the massive release of **secretin** and **CCK**. Secretin markedly increases the fluid and bicarbonate volume of the bile from the ducts, while CCK causes powerful gallbladder contraction and relaxation of the **sphincter of Oddi**, delivering a large bolus of bile to emulsify fats.

> [!warning] Diagram Alert
> Flowchart illustrating the enterohepatic circulation of bile salts, alongside the hormonal (CCK, Secretin) and neural (Vagus nerve) pathways that trigger bile synthesis, ductal secretion, and gallbladder contraction.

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
