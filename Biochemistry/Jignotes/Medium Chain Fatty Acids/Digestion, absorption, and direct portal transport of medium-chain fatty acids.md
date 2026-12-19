---
status: pending
tags: []
subject: Biochemistry
topic: Medium Chain Fatty Acids
up: 434
---

# Digestion, absorption, and direct portal transport of medium-chain fatty acids

### Overview of Medium Chain Fatty Acids (MCFA)
Medium chain fatty acids (MCFAs) are lipid molecules containing 8 to 14 carbon atoms. Common examples include capric acid (10C), lauric acid (12C), and myristic acid (14C), which are abundantly found in coconut oil and human [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]]. Their unique chain length grants them distinct properties regarding digestion, absorption, and transport compared to long-chain fatty acids.

### Digestion of Medium Chain Fatty Acids
The digestion of [[triacylglycerols]] containing MCFAs begins early in the gastrointestinal tract and is highly efficient:
*   **Stomach Digestion:** Digestion is primarily catalyzed by lingual lipase (from the back of the tongue) and gastric lipase (secreted by the gastric mucosa). These are acid-stable lipases with an optimum pH of 4 to 6. 
*   **Bile Salts and Pancreatic Enzymes are NOT Required:** Unlike long-chain fatty acids, MCFAs do not require prolonged digestion. They do not rely on pancreatic lipase or emulsification by [[bile salts]] and mixed micelles for proper breakdown and absorption. 
*   **Infant Nutrition:** Because milk fat consists largely of short- and medium-chain fatty acids, lingual lipase and gastric lipase play a particularly critical role in lipid digestion in neonates.

### Absorption and Direct Portal Transport
The absorption of MCFAs is rapid and bypasses several complex lipid processing steps inside the intestine:
*   **Cellular Uptake:** MCFAs passively diffuse across the brush border directly into the intestinal mucosal cell (enterocyte).
*   **No Re-esterification:** Once inside the enterocyte, MCFAs are *not* converted to their CoA derivatives and are *not* re-esterified to form triacylglycerols. 
*   **No Chylomicron Packaging:** Because they remain free fatty acids, they are not packaged into [[chylomicrons]].
*   **Direct Portal Transport:** MCFAs diffuse out of the enterocyte directly into the portal vein. In the portal circulation, they travel bound to [[Albumin|serum albumin]] and are delivered directly to the liver.

> [!warning] Diagram Alert
> flowchart showing the digestion and absorption pathway of medium chain fatty acids directly into the portal vein bypassing chylomicron formation

### Intracellular Metabolism and Oxidation
Once delivered to the liver and peripheral tissues, MCFAs are immediately utilized for energy production:
*   **Mitochondrial Entry:** MCFAs easily cross the inner mitochondrial membrane to undergo [[beta-oxidation]]. 
*   **Carnitine-Independent:** Crucially, MCFAs do not require the carnitine shuttle for transport into the mitochondrial matrix. 

### Comparison: Medium Chain vs. Long Chain Fatty Acids

| Feature | Medium Chain Fatty Acids (MCFA) | Long Chain Fatty Acids (LCFA) |
| :--- | :--- | :--- |
| **Carbon Chain Length** | 8 to 14 carbons | 16 or more carbons |
| **Need for Bile Salts / Micelles** | Not required | Absolutely essential |
| **Pancreatic Lipase** | Not necessary | Essential |
| **Intracellular Re-esterification** | No (remain free fatty acids) | Yes (re-esterified to TAG) |
| **Transport Vehicle** | Serum albumin in portal blood | Chylomicrons in lymphatics |
| **Entry into Bloodstream** | Directly into portal circulation | Lymphatic system via thoracic duct |
| **Carnitine Shuttle Requirement** | Not required | Required for mitochondrial entry |

### Clinical Significance of Medium Chain Fatty Acids

#### 1. Therapeutic Dietary Supplementation
Because MCFAs bypass micelle formation, chylomicron packaging, and lymphatic transport, they are highly valuable in medical nutrition therapy:
*   **Malabsorption Syndromes:** Administered as medium-chain triglycerides (MCTs) to patients with steatorrhea, [[Crohn's disease]], [[celiac disease]], or surgical removal of the intestine.
*   **Pancreatic Insufficiency & Biliary Obstruction:** Ideal for patients with [[cystic fibrosis]] or gallstones, as MCTs do not require pancreatic enzymes or bile salts.
*   **Chyluria and Chylothorax:** Used in these conditions because they are absorbed via the portal vein, bypassing the lymphatic vessels entirely.

#### 2. Disorders of Medium Chain Fatty Acid Oxidation
*   **MCAD deficiency (Medium Chain Acyl-CoA Dehydrogenase Deficiency):** This is a genetic defect in beta-oxidation causing impaired breakdown of MCFAs. It typically presents in infants after an overnight fast with profound [[von Gierke Disease|fasting hypoglycemia]], hypoketonemia, and dicarboxylic aciduria. The condition is responsible for some cases of [[sudden infant death syndrome]]. Treatment relies on a high-carbohydrate diet and strict avoidance of fasting.
*   **Jamaican Vomiting Sickness:** Ingestion of unripe Ackee fruit contains hypoglycin A, a toxin that inactivates medium and short-chain acyl-CoA dehydrogenases. This blocks beta-oxidation, leading to severe hypoglycemia, convulsions, coma, and death.

> **Mnemonic for MCFA Absorption and Fate:**
> Remember the acronym **FAST**:
> **F** - **F**ree fatty acids inside enterocytes (No re-esterification)
> **A** - **A**lbumin transports them in the blood
> **S** - **S**hortcut to the liver via the portal vein (bypasses lymphatics)
> **T** - **T**ransported into mitochondria without carnitine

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
