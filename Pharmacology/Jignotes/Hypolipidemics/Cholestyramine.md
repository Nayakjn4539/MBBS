---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 740
---

# Cholestyramine

### Classification and Overview
Cholestyramine belongs to a class of [[hypolipidemic drugs]] known as bile acid binding resins or [[bile acid sequestrants]]. Other important drugs in this class include [[colestipol]] and [[colesevelam]]. These agents are primarily used to lower plasma levels of [[Low Density Lipoprotein|LDL-C]] (low-density lipoprotein cholesterol). 

### Mechanism of Action
Cholestyramine works locally within the gastrointestinal tract and does not undergo systemic absorption. 

*   **Binding:** It is a highly positively charged resin that binds to negatively charged [[bile acids]] and [[bile salts]] in the small intestine.
*   **Excretion:** This binding forms an insoluble complex that prevents the normal [[enterohepatic circulation]] (reabsorption) of bile acids, leading to their increased excretion in the feces.
*   **Hepatic Compensation:** To replace the lost bile acids, the liver converts more intracellular [[cholesterol]] into bile acids via the enzyme cholesterol 7-alpha-hydroxylase.
*   **Receptor Upregulation:** The depletion of hepatic intracellular cholesterol triggers a compensatory upregulation of LDL receptors on the surface of [[Bilirubin Metabolism|hepatocytes]].
*   **Clearance:** Increased LDL receptors enhance the clearance of LDL-C from the bloodstream, effectively lowering plasma LDL-C levels.

> [!warning] Diagram Alert
> flowchart showing mechanism of action of cholestyramine from bile acid binding in the intestine to the upregulation of hepatic ldl receptors and reduction of plasma ldl-c

### Effects on Lipid Profile
| Lipid Parameter | Effect of Cholestyramine | Clinical Significance |
| :--- | :--- | :--- |
| **LDL-C** | Decreased (â†“â†“) | Primary therapeutic goal; reduces risk of atherosclerotic cardiovascular disease. |
| **[[High Density Lipoprotein\|HDL-C]]** | Slightly Increased (â†‘) | Minor beneficial effect. |
| **[[Triglycerides]]** | Increased (â†‘) | Unwanted effect; hepatic synthesis of [[Very low density Lipoprotein\|VLDL]] increases as a compensatory mechanism. |

### Clinical Uses
1.  **[[Hypercholesterolemia]]:** Used primarily as an add-on therapy to statins (e.g., [[atorvastatin]], [[rosuvastatin]]) for patients who cannot achieve target LDL-C levels, or in patients with [[familial hypercholesterolemia]].
2.  **Safe Populations:** Because cholestyramine is not systemically absorbed, it is the preferred hypolipidemic agent for use in:
    *   **Pregnancy**
    *   **Children**
3.  **Other Uses:** Sometimes used off-label to treat bile acid malabsorption and resulting secretory diarrhea. 

### Pharmacokinetics
*   **Route:** Oral administration.
*   **Absorption:** Minimal to no systemic absorption.
*   **Excretion:** Excreted entirely in the feces as an insoluble complex with bile acids.

### Adverse Effects
Because it remains in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], the adverse effects are predominantly localized. 

*   **Gastrointestinal upset:** Includes [[constipation]], bloating, nausea, and flatulence. (Note: Colesevelam has the least GI side effects among the bile acid binding resins).
*   **Vitamin Deficiency:** Decreases the absorption of fat-soluble vitamins, leading to potential deficiencies in [[Vitamin A]], [[Vitamin D]], [[Vitamin E]], and [[Vitamin K]]. Reduced Vitamin K can lead to hypoprothrombinemia and increased bleeding risk.
*   **Hyperchloremic acidosis:** Can occasionally occur because the resin releases chloride ions in exchange for bile acids.
*   **[[Hypertriglyceridemia]]:** Can dangerously elevate plasma triglycerides.

**Mnemonic to remember Cholestyramine side effects:**
Think of the word **BILE**:
*   **B** - **Bloating** and bowel issues (constipation)
*   **I** - **Impaired drug absorption**
*   **L** - **Lipid alteration** (specifically â†‘ Triglycerides)
*   **E** - **[[Folic Acid#Excretion|Excretion]]** of fat-soluble vitamins (A, D, E, K deficiency)

### Drug Interactions and Contraindications
#### Drug Interactions
Cholestyramine binds to and significantly decreases the gastrointestinal absorption of many other concurrently administered drugs.
*   *Key interacting drugs include:* [[Digoxin]], Warfarin, [[Thiazide diuretics]], [[Thyroxine]], [[Tetracyclines]], and [[Ezetimibe]]. 
*   *Management strategy:* Other medications should be administered at least 1 to 2 hours before or 4 to 6 hours after taking cholestyramine.

#### Contraindications
*   **Severe Hypertriglyceridemia:** It is strictly contraindicated in patients with elevated triglycerides (especially > 400 mg/dL) due to the risk of precipitating [[acute pancreatitis]].
*   **Complete Biliary Obstruction:** Ineffective if [[bile]] cannot reach the intestine.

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
