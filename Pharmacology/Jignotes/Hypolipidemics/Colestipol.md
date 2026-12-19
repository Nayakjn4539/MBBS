---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 741
---

# Colestipol

### Overview
*   **Class:** [[Bile acid sequestrants]] (also known as bile acid binding resins).
*   **Role:** An orally administered antihyperlipidemic agent used primarily to lower elevated [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]] levels.
*   **Related Drugs:** [[Cholestyramine]], [[Colesevelam]].

### Mechanism of Action
*   Acts locally in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and is completely devoid of systemic absorption.
*   Binds to negatively charged [[bile acids]] in the small intestine, forming an insoluble complex that is excreted in the feces.
*   By preventing the [[enterohepatic circulation]] of bile acids, the liver is forced to synthesize new bile acids from hepatic [[cholesterol]] stores.
*   This depletion of the intrahepatic cholesterol pool leads to a compensatory up-regulation of hepatic LDL receptors.
*   Increased receptor activity enhances the clearance of LDL particles from the blood, thereby lowering plasma LDL levels.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of bile acid sequestrants from intestinal binding to hepatic ldl receptor upregulation

### Clinical Uses
*   **Primary Hyperlipidemia:** Primarily used to treat Type IIa hyperlipoproteinemia (characterized by elevated LDL cholesterol).
*   **Special Populations:** Considered a preferred agent (along with other bile acid sequestrants) for treating [[hypercholesterolemia]] in pregnancy and in children, because the drug lacks systemic absorption, minimizing systemic toxicity and teratogenic risk.
*   **Adjunctive Therapy:** Often used in combination with [[HMG-CoA reductase inhibitors]] (statins) or [[ezetimibe]] for synergistic lipid-lowering effects.

### Adverse Effects
Because colestipol is not absorbed into the bloodstream, its side effects are largely confined to the gastrointestinal system.
*   **Gastrointestinal Disturbances:** [[Constipation]] (most common), bloating, flatulence, nausea, and dyspepsia.
*   **Lipid Alterations:** Can paradoxically increase hepatic VLDL production, leading to elevated triglyceride levels.
*   **Metabolic Abnormalities:** Hyperchloremic acidosis (the resin exchanges chloride ions for bile acids in the gut).
*   **Nutritional Deficiencies:** Can impair the intestinal absorption of [[Vitamins (Fat Soluble - A, D, E, K)|fat-soluble vitamins]] ([[Vitamin A]], [[Vitamin D]], [[Vitamin E]], [[Vitamin K]]). Prolonged use may result in a bleeding diathesis (due to [[Vitamin K#Vitamin K Deficiency|Vitamin K deficiency]]) or [[osteomalacia]] (due to [[Vitamin D#Vitamin D Deficiency|Vitamin D deficiency]]).

### Contraindications
*   **Severe Hypertriglyceridemia:** Should not be used in patients with significantly elevated [[triglycerides]] (e.g., > 400 mg/dL) because it can further exacerbate the condition and increase the risk of [[acute pancreatitis]].
*   **Bowel Obstruction:** Contraindicated in patients with complete biliary obstruction or bowel obstruction.

### Drug Interactions
Colestipol can non-specifically bind to various other medications in the gut, reducing their bioavailability. 

| Interacting Drug | Mechanism & Consequence | Management Strategy |
| :--- | :--- | :--- |
| **[[Digoxin]]** | Decreased gastrointestinal absorption | Administer digoxin 1–2 hours before or 4–6 hours after colestipol. |
| **Warfarin** | Decreased gastrointestinal absorption | Separate administration times; closely monitor the international normalized ratio (INR). |
| **[[Thiazide diuretics]]** | Decreased gastrointestinal absorption | Separate administration times. |
| **Statins** | Reduced bioavailability of some statins | Stagger dosing times appropriately. |

### Mnemonic for Bile Acid Sequestrants
**"COLE" blocks the HOLE:**
*   **C**holesterol lowering (specifically lowers LDL cholesterol)
*   **O**ral administration only (stays in the gut lumen)
*   **L**acks systemic absorption (safe in pregnancy and children)
*   **E**xcretes bile acids in feces
*   *Blocks the HOLE:* Causes constipation (most common side effect) and blocks the absorption of other drugs and fat-soluble vitamins.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
