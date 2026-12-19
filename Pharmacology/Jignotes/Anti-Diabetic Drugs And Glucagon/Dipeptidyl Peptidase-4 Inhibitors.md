---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Diabetic Drugs And Glucagon
up: 261
---
# Dipeptidyl Peptidase-4 Inhibitors

### Dipeptidyl Peptidase-4 Inhibitors (DPP-4 Inhibitors)

**Overview**
Dipeptidyl Peptidase-4 Inhibitors, commonly identified by the suffix "gliptins," are a class of oral hypoglycemic agents used extensively in the management of [[Type 2 Diabetes Mellitus]]. They function by enhancing the body's natural incretin system to regulate [[Blood glucose homeostasis|blood glucose levels]] without inducing weight gain. 

**Mechanism of Action**
*   Following the ingestion of a meal, the gut releases incretin hormones, primarily Glucagon-like peptide 1 (GLP-1) and Glucose-dependent insulinotropic polypeptide (GIP).
*   These incretins stimulate insulin exocytosis from pancreatic beta cells and suppress glucagon secretion.
*   Under normal physiological conditions, the capillary endothelial enzyme Dipeptidyl Peptidase-4 (DPP-4) rapidly inactivates GLP-1 and GIP.
*   **DPP-4 inhibitors** reversibly and competitively block this enzyme, preventing the degradation of these endogenous incretins.
*   This blockade leads to elevated plasma levels of active GLP-1 and GIP, markedly accentuating the insulin response to ingested glucose and effectively attenuating post-prandial glycaemia.

> [!warning] Diagram Alert
> Flowchart illustrating the normal release of incretins after a meal, their rapid degradation by the DPP-4 enzyme, and how DPP-4 inhibitors block this step to enhance glucose-dependent insulin secretion and inhibit glucagon release

**Available Drugs in the Class**
*   Sitagliptin
*   Vildagliptin
*   Saxagliptin
*   Alogliptin
*   Linagliptin

**Clinical Pharmacology & Pharmacokinetics**
*   **Administration:** Taken orally.
*   **Weight Effect:** These agents are weight-neutral, meaning they do not cause significant weight gain or weight loss, unlike sulfonylureas or thiazolidinediones.
*   **Gastric Emptying:** Unlike GLP-1 receptor agonists, DPP-4 inhibitors have no significant effect on [[gastric emptying]] or appetite.
*   **Risk of Hypoglycemia:** There is a very low risk of [[Hypoglycemia in neonate|hypoglycemia]] when used as monotherapy. This is because their stimulation of insulin release is strictly glucose-dependent.

**Special Considerations in Renal and Hepatic Impairment**
| Drug | Excretion / Metabolism | Dose Adjustment Profile |
| :--- | :--- | :--- |
| **Sitagliptin** | Primarily cleared by the kidneys via [[tubular secretion]]. | Requires dose reduction in moderate to severe renal insufficiency. |
| **Linagliptin** | Predominantly hepatic/biliary excretion. | **Does not need dose reduction** in patients with renal disease. |
| **Vildagliptin** | Hepatic metabolism and renal excretion. | Requires dose reduction in both [[Chronic Liver Disease\|liver disease]] and renal disease. |

**Adverse Effects**
*   DPP-4 inhibitors are generally well-tolerated with a favorable safety profile.
*   **Severe joint pain:** The FDA has issued a specific warning that this class of drugs is rarely associated with severe joint pain.
*   **[[Acute Pancreatitis|Pancreatitis]]:** Treatment is associated with rare but notable occurrences of acute pancreatitis.
*   May cause mild gastrointestinal upset.

**Mnemonics**
*   **"GLIPTINS keep the GLP IN"** - To remember that **Gliptins** (DPP-4 inhibitors) prevent the breakdown of **GLP-1**, keeping it IN the body.
*   **"Lina Leaves through the Liver"** - To remember that **Linagliptin** is excreted mainly via the liver and bile, making it the only gliptin that is safe and requires **no dose adjustment** in [[Acute renal failure|renal failure]].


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
