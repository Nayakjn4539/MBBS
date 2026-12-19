---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 736
---

# Fenofibrate

**Drug Class:** Fibric acid derivatives (Fibrates).

#### Mechanism of Action
*   **Receptor Target:** Fenofibrate acts as an agonist at the intracellular nuclear hormone receptors, specifically targeting the peroxisome proliferator-activated receptor alpha (PPAR-alpha).
*   **Enzyme Activation:** The activation of PPAR-alpha leads to the up-regulation and increased activity of the enzyme [[lipoprotein lipase]] (LPL).
*   **Lipid Alteration:** Increased LPL activity causes increased clearance of triglyceride-rich lipoproteins from the blood. Furthermore, it decreases the synthesis of very low-density lipoprotein ([[Very low density Lipoprotein|VLDL]]) in the liver. The overall therapeutic effect is a marked reduction in plasma [[triglycerides]] (TG) and [[chylomicrons]].

> [!warning] Diagram Alert
> flowchart showing activation of ppar-alpha leading to increased lipoprotein lipase activity and subsequent reduction in plasma triglycerides and vldl

#### Clinical Indications
*   **Primary Use:** It is the drug of choice for severe [[hypertriglyceridemia]], especially when plasma triglycerides exceed 500 mg/dL. 
*   **Combination Therapy:** It may be used as an add-on to statins for patients with mixed [[Hyperlipidemia|dyslipidemia]] who have an inadequate response to monotherapy, although caution is required due to overlapping toxicity profiles.

#### Adverse Effects
*   **Muscle Toxicity:** Can cause myalgia, [[Muscular Dystrophy|myopathy]], and, in severe cases, [[rhabdomyolysis]]. This risk is significantly increased when it is co-administered with HMG CoA reductase inhibitors (statins).
*   **Biliary Tract:** Increased risk of [[cholelithiasis]] (gallstones) due to increased cholesterol excretion into the bile.
*   **Gastrointestinal:** General gastrointestinal disturbance is a common side effect of antihyperlipidemic drug therapy.

*Mnemonic for Fibrate Side Effects & Features:* **"FIBRATES"**
*   **F** - Formation of gallstones (cholelithiasis)
*   **I** - Increased risk of myopathy (especially with statins)
*   **B** - Bad for kidneys (Avoid in renal insufficiency)
*   **R** - Rhabdomyolysis risk
*   **A** - Abdominal pain/GI distress
*   **T** - Triglyceride lowering (Therapeutic effect)
*   **E** - Enzyme induction (LPL)
*   **S** - Statin combination needs extreme caution

#### Contraindications and Precautions

| Condition | Rationale / Recommendation |
| :--- | :--- |
| **Renal insufficiency** | Fenofibrate and other fibrates should not be used in patients with a history of renal impairment, as decreased renal clearance leads to drug accumulation and higher incidence of developing myopathy and rhabdomyolysis. |
| **Concurrent Statin Use** | Co-administration of fibrates with statins increases the risk of severe muscle toxicity. While fenofibrate is generally considered safer than [[gemfibrozil]] when a statin must be used, the combination still requires careful clinical monitoring. |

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
