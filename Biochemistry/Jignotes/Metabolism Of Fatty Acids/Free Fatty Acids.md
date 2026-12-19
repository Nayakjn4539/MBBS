---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 379
---
# Free Fatty Acids

### Free Fatty Acids (FFA)

Free fatty acids (FFA), also known as nonesterified fatty acids (NEFA), represent the metabolically active, unesterified lipid fraction circulating in the body. Although they account for less than 5% of total [[plasma lipids]], their incredibly rapid turnover makes them a vital and dynamic metabolic fuel for multiple organ systems. 

#### Origins and Sources of Free Fatty Acids
The physiological pool of FFAs in the bloodstream is derived from three primary sources:
*   **Adipose Tissue Lipolysis (Pool-1):** The major source of plasma FFAs is the breakdown of stored triacylglycerol within adipose tissue via the enzyme [[hormone-sensitive lipase]].
*   **Lipoprotein Degradation (Pool-2):** FFAs are liberated in capillary beds by the action of [[lipoprotein lipase]] on circulating [[chylomicrons]] and [[very low-density lipoproteins]] (VLDL).
*   **Dietary Absorption:** A minor portion is absorbed directly from the diet, specifically small and medium-chain fatty acids that pass directly into the portal circulation.

#### Transport and Cellular Uptake
Because long-chain fatty acids are highly hydrophobic, they require specialized transport mechanisms in aqueous environments.
*   **Extracellular Transport:** In the plasma, FFAs circulate tightly bound to [[Albumin|serum albumin]], the most abundant protein in blood. 
*   **Biological Half-Life:** FFAs exhibit a very rapid turnover rate in the plasma, with a half-life of only 1 to 3 minutes. 
*   **Cellular Entry:** At the [[plasma membrane]], the FFA-albumin complex dissociates. FFAs enter the cell by binding to a membrane fatty acid transport protein, which acts as a sodium co-transporter. 
*   **Intracellular Trafficking:** Once inside the cytosol, FFAs are bound by intracellular fatty acid-binding proteins, also known as Z-proteins, which ferry them to various organelles like [[mitochondria]] for oxidation. 

> [!warning] Diagram Alert
> Flowchart demonstrating the release of free fatty acids from adipocytes, their transport via albumin in the bloodstream, and their subsequent uptake and beta-oxidation within the mitochondria of peripheral tissues

#### Metabolic Fates 
Once taken up by target tissues, activated FFAs (fatty acyl-CoA) have several distinct metabolic fates:
1.  **Energy Production:** In tissues like skeletal muscle, [[cardiac muscle]], and the liver, FFAs undergo [[beta-oxidation]] to produce [[Acetyl-CoA carboxylase|acetyl-CoA]], [[NADH]], and FADH2, driving massive [[adenosine triphosphate]] (ATP) synthesis. During starvation, FFAs meet 40-50% of the body's total energy requirements. 
2.  **Ketogenesis:** In the liver, when the production of acetyl-CoA from FFA oxidation exceeds the capacity of the tricarboxylic acid cycle, the excess is diverted into the synthesis of [[ketone bodies]] (acetoacetate, beta-hydroxybutyrate, and acetone). 
3.  **Re-esterification:** FFAs can be incorporated into tissue lipids, forming storage [[triacylglycerols]], structural [[phospholipids]], or cholesterol esters.
4.  **Eicosanoid Synthesis:** Specific polyunsaturated FFAs, such as [[arachidonic acid]], act as vital precursors for hormone-like [[eicosanoids]] (e.g., [[prostaglandins]], [[thromboxanes]]). 

#### Plasma Levels in Various Physiological States
Blood FFA levels are a direct reflection of the body's immediate metabolic and nutritional status. 

| Physiological State | Plasma FFA Concentration | Metabolic Context |
| :--- | :--- | :--- |
| **Well-Fed State** | Low | High [[insulin]] promotes lipogenesis and suppresses lipolysis. Dietary fats are stored. |
| **Post-Absorptive State** | 10 to 30 mg/dL | Baseline fasting state; early mobilization begins. |
| **Starvation** | 0.7 to 0.8 mEq/mL | Massive mobilization from adipose tissue to spare [[glucose]] for the brain. |
| **Uncontrolled Diabetes** | Up to 2.0 mEq/mL | Profound insulin deficiency triggers unchecked lipolysis. |

#### Hormonal Regulation of Free Fatty Acids
The release of FFAs into the bloodstream via [[lipolysis]] is tightly regulated by the ratio of insulin to counter-regulatory hormones.

*   **Decreases FFA levels:** Insulin and glucose.
*   **Increases FFA levels:** [[Catecholamines]] ([[epinephrine]], [[norepinephrine]]), [[glucocorticoids]] ([[cortisol]]), [[growth hormone]], and [[thyroid hormones]]. 

> **Mnemonic for Hormones that INCREASE Free Fatty Acids:**
> **C**ats **A**lways **G**et **G**ood **T**reats!
> **C**ortisol, **A**drenaline (catecholamines), **G**lucagon, **G**rowth Hormone, **T**hyroid Hormones.

#### Clinical Significance
*   **Fatty Liver Disease:** In states of excessive lipolysis (e.g., starvation, [[diabetes mellitus]]), massive amounts of FFAs flood the liver. If FFA uptake exceeds the liver's capacity for beta-oxidation and very low-density lipoprotein (VLDL) secretion, they are re-esterified into triacylglycerols, leading to hepatic fatty infiltration and ultimately [[fatty liver]].
*   **Diabetic Ketoacidosis:** In untreated [[type 1 diabetes mellitus]], the absence of insulin causes unrestrained FFA release. The liver rapidly oxidizes these FFAs, producing an overwhelming amount of ketone bodies, leading to severe [[metabolic acidosis]] and ketonemia.
*   **Glucose-Fatty Acid Cycle (Randle Cycle):** During carbohydrate deprivation, mobilized FFAs are actively oxidized by skeletal muscle and cardiac muscle. This oxidation generates acetyl-CoA and ATP, which allosterically inhibit [[glycolysis]] and pyruvate oxidation, effectively "sparing" glucose to be used strictly by the brain and [[Red Cells|erythrocytes]].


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
