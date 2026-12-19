---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Diabetic Drugs And Glucagon
up: 256
Date: 2026-11-09
Time: 07:51
video link:
---
# Biguanides

### Overview
Biguanides are a major class of oral antidiabetic drugs used extensively in the management of [[Type 2 Diabetes Mellitus]]. The prototype and most commonly prescribed drug in this class is [[Anti-Diabetic Drugs|Metformin]]. An older medication in this class, Phenformin, has been banned in many countries due to a high risk of fatal [[Metabolic Acidosis\|lactic acidosis]]. #pg 

### Mechanism of Action
Biguanides are fundamentally different from insulin secretagogues (like [[sulfonylureas]]) because they do not stimulate the pancreatic beta cells to release [[insulin]]. Consequently, they rarely cause [[Hypoglycemia in neonate|hypoglycemia]] and are more accurately described as "euglycaemic" agents. However, the presence of endogenous or exogenous insulin is essential for their efficacy. 

The primary mechanisms include:
*   **AMPK Activation:** Metformin activates AMP-dependent protein kinase (AMPK), which is crucial for mediating its metabolic effects.
*   **Hepatic Action:** Suppresses hepatic gluconeogenesis and hepatic glycogenolysis, thereby reducing the amount of [[glucose]] added to the [[blood]] by the liver.
*   **Peripheral Action:** Increases peripheral utilization of glucose by enhancing insulin sensitivity, particularly in skeletal muscle.
*   **Intestinal Action:** Slows the alimentary absorption of glucose.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of Biguanides: AMPK activation leading to decreased hepatic gluconeogenesis and increased peripheral glucose utilization
```mermaid
flowchart TD
    %% Biguanides Mechanism of Action Flowchart

    Start["Metformin<br>(Biguanides)"] --> AMPK["AMPK Activation<br>(AMP-dependent protein kinase)"]

    AMPK --> Hepatic["Hepatic Action"]
    AMPK --> Peripheral["Peripheral Action"]
    AMPK --> Intestinal["Intestinal Action"]

    Hepatic --> H1["Suppress Hepatic Gluconeogenesis & Glycogenolysis"]
    H1 --> H2["Decreased glucose output into blood"]

    Peripheral --> P1["Enhance Insulin Sensitivity<br>(Skeletal Muscle)"]
    P1 --> P2["Increased Peripheral Glucose Utilization"]

    Intestinal --> I1["Slow Alimentary Absorption of Glucose"]

    H2 --> Result["Euglycaemic Effect<br>(Minimal Risk of Hypoglycemia)"]
    P2 --> Result
    I1 --> Result

    %% Styling
    classDef primary fill:#2b4c7e,stroke:#fff,stroke-width:1px,color:#fff;
    classDef process fill:#1f618d,stroke:#fff,stroke-width:1px,color:#fff;
    classDef action fill:#2980b9,stroke:#fff,stroke-width:1px,color:#fff;
    classDef outcome fill:#27ae60,stroke:#fff,stroke-width:1px,color:#fff;

    class Start primary;
    class AMPK process;
    class Hepatic,Peripheral,Intestinal,H1,H2,P1,P2,I1 action;
    class Result outcome;
```
### Pharmacokinetics
*   **Administration:** Typically administered orally. Metformin is available in immediate-release (twice-daily dosing) and sustained-release (once-daily dosing) preparations.
*   **Metabolism & Excretion:** It does not undergo significant hepatic metabolism and is cleared almost entirely by the kidneys. 
*   **Dose Modifications:** Because it is renally excreted, dose reductions or discontinuation are required in patients with renal disease or [[Acute renal failure|renal failure]] to prevent drug accumulation and toxicity.

### Clinical Uses
*   **First-Line Therapy:** Metformin is the consensus first-line pharmacological treatment for Type 2 Diabetes Mellitus and should be initiated alongside dietary and lifestyle modifications at the time of diagnosis.
*   **Weight Management:** Unlike many other antidiabetic agents, Metformin does not cause weight gain; it aids in weight reduction, making it highly suitable for overweight or obese patients. #pgpharm 
*   **Cardiovascular Protection:** Chronic use helps delay the progression of [[Diabetes Mellitus|diabetes]] and prevents both microvascular complications and macrovascular complications (such as [[Myocardial Infarction)\|myocardial infarction]] and [[Stroke and Rheumatic Heart Disease\|stroke]]).
*   **Combination Therapy:** Can be prescribed alone or safely combined with other agents such as sulfonylureas, [[thiazolidinediones]] (e.g., pioglitazone), DPP-4 inhibitors (e.g., sitagliptin), GLP-1 receptor agonists, SGLT2 inhibitors, or insulin.

### Adverse Effects & Toxicity
*   **Lactic Acidosis:** A rare but severe complication. The risk is significantly higher with Phenformin (which caused its ban) but can also occur with Metformin, especially if it accumulates due to renal dysfunction.
*   **Gastrointestinal issues:** While generally safe, it can cause initial mild gastrointestinal disturbances.
*   **Lack of Hypoglycemia:** A major clinical advantage is that Metformin does not typically induce hypoglycemia when used as monotherapy.

### Contraindications & Precautions
*   **Renal Impairment:** Contraindicated or requires strict dose modification in renal failure due to the risk of accumulation and subsequent lactic acidosis.
*   **Hepatic Disease and Hypoxia:** Should be used with caution in conditions that predispose a patient to tissue hypoxia (such as severe [[Heart failure|congestive heart failure]] or respiratory failure) due to increased risk of lactic acidosis.

### Mnemonic
To remember the key profile of **METFORMIN**:
*   **M** - **M**echanism involves AMPK activation & decreased [[gluconeogenesis]]
*   **E** - **E**xcreted entirely by the kidneys
*   **T** - **T**ype 2 DM first-line therapy
*   **F** - **F**atal lactic acidosis risk (in renal failure)
*   **O** - **O**bese patients benefit (causes weight reduction)
*   **R** - **R**enal dysfunction is a major contraindication
*   **M** - **M**acrovascular and microvascular complications are prevented
*   **I** - **I**nsulin presence is required for action
*   **N** - **N**o hypoglycemia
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
