---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Diabetic Drugs And Glucagon
up: 263
---

# Glucagon-Like Peptide-1 Receptor Agonists

### Glucagon-Like Peptide-1 Receptor Agonists (GLP-1 RAs)

**Overview and Classification**
Glucagon-like peptide 1 (GLP-1) is an endogenous incretin hormone that lowers [[Blood glucose homeostasis|blood glucose]] by stimulating insulin secretion and suppressing glucagon release. Glucagon-Like Peptide-1 Receptor Agonists (GLP-1 RAs) are synthetic agents that mimic these actions to treat [[Type 2 diabetes mellitus]].

The commonly used GLP-1 RAs include:
*   **Short-acting agents:** Exenatide, Lixisenatide.
*   **Long-acting agents:** Liraglutide, Dulaglutide, Albiglutide, Semaglutide.

*Mnemonic to remember common GLP-1 RAs:* 
**LEADS** to weight loss! 
**L**iraglutide
**E**xenatide
**A**lbiglutide
**D**ulaglutide
**S**emaglutide

> [!warning] Diagram Alert
> mechanism of action of GLP-1 receptor agonists on the pancreatic beta cell, central nervous system, and gastrointestinal tract

**Mechanism of Action**
All GLP-1 RAs share a common mechanism by binding to and activating the GLP-1 receptor, which belongs to the glucagon receptor family of [[G Proteins|G protein-coupled receptors]] (class B GPCRs).
*   **In the Pancreas:** Activation of the GLP-1 receptor on pancreatic beta cells stimulates the Gs-adenylyl cyclase-cAMP-PKA/EPAC2 pathway. This directly increases insulin biosynthesis and promotes glucose-dependent insulin exocytosis. 
*   **In the Central Nervous System (CNS):** Activation of GLP-1 receptors in the [[central nervous system]] decreases appetite and reduces food intake, contributing to significant weight loss.
*   **In the Gastrointestinal Tract:** These agents delay [[gastric emptying]], which helps to blunt postprandial hyperglycemia.

**Pharmacokinetics (ADME)**
*   **Route of Administration:** Most are administered via subcutaneous injection. Semaglutide is unique as it is also available in an approved oral formulation.
*   **Exenatide:** Typically administered twice daily before meals. It is rapidly absorbed (peak concentrations in ~2 hours) with a plasma half-life of 2 to 3 hours. It is cleared primarily by [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] and tubular proteolysis. A weekly extended-release preparation utilizing a polymeric microsphere is also available.
*   **Lixisenatide:** Has an elimination half-life of approximately 3 hours and involves a significant degree of renal clearance.
*   **Liraglutide, Dulaglutide, Semaglutide:** Designed for extended duration, allowing for once-daily or once-weekly dosing.

**Clinical Uses**
*   **Type 2 Diabetes Mellitus:** Used as an adjunct to diet and exercise to improve glycemic control. They are highly recommended for patients with established atherosclerotic cardiovascular disease or at high risk for [[Cardiovascular Diseases|cardiovascular disease]].
*   **[[Obesity]]:** Both Liraglutide and Semaglutide are FDA-approved for chronic weight management and induce significant weight loss.

**Cardiovascular Benefits**
A major advantage of specific long-acting GLP-1 RAs is their proven cardiovascular safety and benefit:
*   Liraglutide, Dulaglutide, and Semaglutide have demonstrated superiority to placebo by significantly reducing the risk of a composite endpoint that includes cardiovascular death, [[Stroke and Rheumatic Heart Disease|stroke]], or [[Myocardial Infarction)|myocardial infarction]].
*   Exenatide and Lixisenatide are considered to confer no increased risk for cardiovascular events (non-inferior to placebo).

**Adverse Effects and Clinical Pearls**
*   **Gastrointestinal Disturbances:** The most prominent side effects include nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]], largely driven by delayed gastric emptying and direct CNS effects.
*   **Low Hypoglycemia Risk:** They have a lower risk of precipitating [[Hypoglycemia in neonate|hypoglycemia]] in normoglycemic patients compared to [[sulfonylureas]], because their enhancement of insulin secretion is entirely glucose-dependent.
*   **Weight Loss:** Unlike sulfonylureas or [[thiazolidinediones]] which can cause weight gain, GLP-1 RAs consistently cause weight loss.

### Comparison of Anti-Diabetic Drug Mechanisms
| Drug Class | Mechanism of Action | Risk of Hypoglycemia | Effect on Weight |
| :--- | :--- | :--- | :--- |
| **GLP-1 RAs** | Activate GLP-1 receptor, ↑ glucose-dependent insulin, ↓ gastric emptying | Low | Loss |
| **Sulfonylureas** | Close ATP-sensitive K+ channels on [[beta cells]], ↑ insulin release | High | Gain |
| **DPP-4 Inhibitors** | Inhibit dipeptidyl peptidase-4, preventing endogenous GLP-1 breakdown | Low | Neutral |
| **SGLT2 Inhibitors** | Inhibit sodium-glucose cotransporter 2 in kidney, ↑ urinary glucose excretion | Low | Loss |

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
