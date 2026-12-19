---
status: pending
tags: []
subject: Biochemistry
topic: Cholesterol
up: 385
---
# HMG-CoA reductase

### Overview of HMG-CoA Reductase

HMG-CoA reductase (3-hydroxy-3-methylglutaryl-CoA reductase) is an integral membrane protein of the [[Cytoplasm and its organelles|smooth endoplasmic reticulum]] (SER) and serves as the primary, rate-limiting, and committed enzyme in the pathway of cholesterol biosynthesis. 

*   **Substrate:** [[HMG-CoA reductase|HMG-CoA]] (3-hydroxy-3-methylglutaryl-CoA)
*   **Product:** Mevalonate
*   **Cofactors Required:** 2 molecules of [[NADPH]] (which provide reducing equivalents)
*   **Byproducts:** NADP+ and Coenzyme A (CoA)

> [!warning] Diagram Alert
> biochemical reaction converting HMG-CoA to mevalonate catalyzed by HMG-CoA reductase highlighting the requirement of 2 NADPH

### Regulation of HMG-CoA Reductase

Because [[cholesterol synthesis]] is an energy-expensive process, HMG-CoA reductase is tightly regulated by multiple mechanisms to balance cellular cholesterol supply and demand.

#### 1. Covalent Modification (Phosphorylation/Dephosphorylation)
The enzyme's activity is rapidly modulated by reversible phosphorylation, driven by the cell's energy status and hormonal signals.
*   **Active State:** Dephosphorylated.
*   **Inactive State:** Phosphorylated.
*   **Role of AMPK:** During low cellular energy states (high AMP/low ATP), AMP-activated protein kinase (AMPK) phosphorylates and **inactivates** HMG-CoA reductase, shifting cellular resources away from energy-consuming synthetic pathways. 

#### 2. Hormonal Regulation
Hormones regulate both the covalent modification and the long-term genetic expression of the enzyme.

| Hormone | Effect on HMG-CoA Reductase | Mechanism of Action |
| :--- | :--- | :--- |
| **[[Insulin]]** | **Activates** | Stimulates protein phosphatase 1, which dephosphorylates the enzyme into its active form. Also upregulates gene transcription. |
| **[[Thyroxine]]** | **Activates** | Enhances the overall activity and transcription of the enzyme. |
| **[[Glucagon]]** | **Inhibits** | Elevates [[Adenylyl Cyclase-cAMP System\|cAMP]] levels, activating cAMP-dependent protein kinase, which promotes phosphorylation (inactivation). |
| **[[Glucocorticoids]]** | **Inhibits** | Decreases enzyme activity and downregulates synthesis. |

#### 3. Transcriptional Regulation (Genetic Control)
Long-term regulation of the enzyme's quantity is governed by intracellular cholesterol levels via the sterol regulatory element-binding protein (SREBP), specifically SREBP-2.
*   **When intracellular cholesterol is low:** The [[SREBP pathway|SREBP]]-SCAP complex moves from the [[endoplasmic reticulum]] to the [[Golgi apparatus]]. Two proteases cleave SREBP, releasing its active DNA-binding domain. This domain enters the [[nucleus]], binds to the sterol regulatory element (SRE) on DNA, and increases the transcription of the HMG-CoA reductase gene.
*   **When intracellular cholesterol is high:** Cholesterol binds to SCAP, causing the SREBP-SCAP complex to be retained in the ER by binding to an anchoring protein called Insig. Transcription of the enzyme is consequently downregulated.

#### 4. Proteolytic Degradation
High levels of cholesterol and its oxidized derivatives (oxysterols) promote the binding of HMG-CoA reductase to Insig proteins in the ER membrane. This interaction recruits enzymes that add [[ubiquitin]] molecules to the reductase, marking it for rapid extraction and destruction by the [[proteasome]].

#### 5. Feedback Inhibition
The enzyme is allosterically inhibited by its immediate product, mevalonate, as well as by its final pathway product, cholesterol. Diets rich in cholesterol will strongly suppress hepatic HMG-CoA reductase activity.

### Clinical and Pharmacological Significance

#### Statin Drugs
Statin drugs (e.g., [[atorvastatin]], [[simvastatin]], [[lovastatin]], [[pravastatin]]) are structural analogs of HMG-CoA and act as powerful **competitive inhibitors** of HMG-CoA reductase. 
*   **Mechanism in Hypercholesterolemia:** By inhibiting the enzyme, statins decrease *de novo* cholesterol biosynthesis. 
*   **Secondary Effect:** The resulting drop in intracellular cholesterol triggers the SREBP pathway to upregulate the synthesis of LDL receptors on the cell surface (especially on [[Bilirubin Metabolism|hepatocytes]]).
*   **Net Outcome:** Increased clearance of circulating [[Low-Density Lipoproteins|low-density lipoprotein]] (LDL) from the blood, resulting in drastically lowered serum [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]] levels and a reduced risk of [[atherosclerosis]] and coronary heart disease.

### Mnemonics for HMG-CoA Reductase Regulation

**Mnemonic for Hormonal Regulation:** 
**"I T**hink **G**enes **G**row"
*   **I**nsulin & **T**hyroxine = **Increase** enzyme activity (Dephosphorylated = Active)
*   **G**lucagon & **G**lucocorticoids = **Go down** (Decrease enzyme activity / Phosphorylated = Inactive)

**Mnemonic for Active vs Inactive State:**
*   **D**ephosphorylated = **D**oing its job (Active)
*   **P**hosphorylated = **P**aused (Inactive)

> [!warning] Diagram Alert
> flowchart showing the regulation of HMG-CoA reductase by insulin, glucagon, intracellular cholesterol levels, and statins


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
