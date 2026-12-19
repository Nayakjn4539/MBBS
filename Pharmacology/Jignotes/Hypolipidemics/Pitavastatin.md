---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 734
---

# Pitavastatin

### Introduction to Pitavastatin

Pitavastatin is a highly potent, lipid-lowering medication belonging to the class of 3-hydroxy-3-methylglutaryl coenzyme A reductase inhibitors, more commonly known as statins. It is primarily utilized in the management of [[Hyperlipidemia|dyslipidemia]] and for the prevention of cardiovascular events by effectively modifying the body's lipoprotein profile. On a per-milligram basis, it is recognized as one of the most potent statins available in clinical practice.

### Mechanism of Action

The mechanism of Pitavastatin involves the targeted disruption of [[hepatic cholesterol synthesis]]:
*   **Enzyme Inhibition:** It acts as a competitive inhibitor of 3-hydroxy-3-methylglutaryl-coenzyme A reductase ([[HMG-CoA reductase]]).
*   **Pathway Blockade:** This enzyme catalyzes the rate-limiting step in cholesterol biosynthesis (the conversion of HMG-CoA to [[Mevalonate Pathway\|mevalonate]]).
*   **Receptor Upregulation:** The resulting decrease in intracellular [[cholesterol]] prompts the [[Bilirubin Metabolism|hepatocytes]] to upregulate LDL receptors on their surface, enhancing the clearance of cholesterol from the bloodstream.

**Overall Lipid Profile Effects:**
*   Significantly decreases low-density lipoprotein cholesterol ([[Low Density Lipoprotein|LDL-C]]).
*   Decreases serum [[triglycerides]].
*   Increases high-density lipoprotein cholesterol ([[High Density Lipoprotein|HDL-C]]).

> [!warning] Diagram Alert
> Flowchart demonstrating the cholesterol synthesis pathway, specifically highlighting the blockade of HMG-CoA conversion to mevalonate by Pitavastatin within the hepatocyte, leading to increased surface LDL receptors

### Therapeutic Uses

*   **Primary Prevention:** Used in patients with hyperlipidemia or elevated LDL-C who are at an increased risk for atherosclerotic cardiovascular disease (ASCVD).
*   **Secondary Prevention:** Initiated in patients with a known history of [[Myocardial Infarction)|myocardial infarction]], [[Stroke and Rheumatic Heart Disease|stroke]], or other clinical ASCVD to prevent recurrent events. 

### Dosage and Administration

Because of its high potency, Pitavastatin requires much lower milligram doses compared to older statins to achieve comparable lipid-lowering effects.

| Statin Therapy Intensity | Pitavastatin Daily Dose | 
| :--- | :--- | 
| **Low Intensity** | 1 mg | 
| **Moderate Intensity** | 2 to 4 mg | 

### Adverse Effects

While generally well-tolerated, Pitavastatin shares the class-specific side effects of all statins:
*   **Musculoskeletal:** The most common adverse effects include myalgia (muscle pain), [[Muscular Dystrophy|myopathy]] (muscle weakness), and rarely, life-threatening [[rhabdomyolysis]] (muscle breakdown leading to kidney damage).
*   **Hepatic:** Can cause [[Alcohol Toxicity\|hepatotoxicity]]. Baseline liver enzymes, particularly alanine aminotransferase ([[Alanine transaminase|ALT]]), must be measured prior to starting therapy and monitored if clinically indicated.
*   **Metabolic:** Statins have been associated with a modest increase in the risk of developing [[diabetes mellitus]] or mild hyperglycemia.

### Contraindications and Precautions

*   **Pregnancy:** Pitavastatin is strictly contraindicated in pregnancy due to the critical need for cholesterol in fetal development and the risk of teratogenicity.
*   **Renal Insufficiency:** Patients with a history of renal impairment have a notably higher incidence of developing myopathy and rhabdomyolysis due to potential drug accumulation.
*   **Active [[Chronic Liver Disease|Liver Disease]]:** Contraindicated in patients with active, ongoing hepatic dysfunction.

### Drug Interactions

*   **Fibrates:** Concomitant administration of Pitavastatin with [[gemfibrozil]] is strongly avoided. Gemfibrozil significantly increases the plasma concentration of statins, drastically elevating the risk of myopathy and rhabdomyolysis. 

### Mnemonic for Statin Pharmacology

To remember the key side effects and clinical pearls for Pitavastatin, use the acronym **STATIN**:
*   **S** - **S**ore muscles (Myalgia and Myopathy)
*   **T** - **T**oxicity to the liver (Hepatotoxicity)
*   **A** - **A**void in Pregnancy (Absolute contraindication)
*   **T** - **T**ests required (Check baseline ALT and creatine phosphokinase)
*   **I** - **I**nteractions with gemfibrozil (Increases muscle breakdown risk)
*   **N** - **N**ephrotoxicity risk (Secondary to severe rhabdomyolysis)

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
