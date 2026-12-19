---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 737
---
# Gemfibrozil

**Drug Class:** Fibrates (also known as fibric acid derivatives)

#### Mechanism of Action
*   **Receptor Activation:** Gemfibrozil primarily acts by activating the peroxisome proliferator-activated receptor alpha (PPAR-alpha).
*   **Enzyme Stimulation:** It significantly stimulates the activity of [[lipoprotein lipase]], the primary enzyme responsible for the clearance of triglyceride-rich lipoproteins.
*   **Lipid Lowering Effects:** 
    *   Markedly reduces plasma [[Very low density Lipoprotein|VLDL]] (very-low-density lipoprotein) and [[triglycerides]].
    *   Inhibits hepatic cholesterol synthesis and promotes the excretion of cholesterol into the [[bile]].

> [!warning] Diagram Alert
> flowchart showing the activation of PPAR-alpha by fibrates leading to increased lipoprotein lipase activity and subsequent degradation of VLDL and triglycerides

#### Clinical Indications
*   **Severe Hypertriglyceridemia:** The primary clinical goal in patients with significantly elevated triglycerides (e.g., > 1000 mg/dL) is the prevention of acute [[Acute Pancreatitis|pancreatitis]]. Gemfibrozil is highly effective as a first-line agent in this setting.
*   **Specific Hyperlipidemias:** It is the drug of choice for treating patients with Type III hyperlipoproteinemia.
*   **Mixed Dyslipidemias:** Used to treat elevated triglyceride and [[Low Density Lipoprotein|LDL]] levels when combined dietary and initial pharmacological therapies are insufficient.

#### Pharmacokinetics and Administration
*   **Dosage:** The standard dose is 600 mg taken twice daily.
*   **Timing:** It should be administered approximately 30 minutes before the morning and evening meals.
*   **Transporter Inhibition:** Gemfibrozil acts as an inhibitor of the OATP1B1 transporter, which is critical for the hepatic uptake of several other medications.

#### Adverse Effects
*   **Musculoskeletal Toxicity:** The most concerning adverse effects are myalgias, [[Muscular Dystrophy|myopathy]], and potentially fatal [[rhabdomyolysis]]. The risk of these complications is significantly elevated in patients with underlying renal insufficiency.
*   **Biliary Tract Disease:** Because it enhances the excretion of cholesterol into the bile, gemfibrozil carries an increased risk for the formation of [[cholelithiasis]] (gallstones).
*   **Gastrointestinal Disturbances:** Nausea, dyspepsia, and general abdominal discomfort are the most common routine complaints.

#### Drug Interactions
| Co-administered Drug | Interaction Mechanism | Clinical Consequence |
| :--- | :--- | :--- |
| **[[HMG-CoA Reductase Inhibitors\|Statins]]** (e.g., [[Lovastatin]], [[Simvastatin]]) | Gemfibrozil inhibits OATP1B1 (reducing hepatic uptake) and blocks statin glucuronidation. | Markedly increased plasma statin levels, resulting in a severe risk of myopathy and rhabdomyolysis. The concurrent use of gemfibrozil and statins should be avoided. |
| **Repaglinide** | Gemfibrozil is a strong inhibitor of CYP2C8, the primary isoenzyme responsible for metabolizing repaglinide. | Dramatically increased systemic exposure to repaglinide, leading to a severe risk of hypoglycemia. |

#### Mnemonic for Gemfibrozil and Fibrates
**FIBRATES**
*   **F**ibrates lower triglycerides (via lipoprotein lipase stimulation)
*   **I**ncrease risk of cholelithiasis (gallstones)
*   **B**ad for skeletal muscle (risk of myopathy)
*   **R**habdomyolysis risk jumps when combined with statins
*   **A**ctivates PPAR-alpha
*   **T**ype III hyperlipoproteinemia treatment
*   **E**xcretion of cholesterol in bile is enhanced
*   **S**top before eating (dose 30 mins before meals)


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
