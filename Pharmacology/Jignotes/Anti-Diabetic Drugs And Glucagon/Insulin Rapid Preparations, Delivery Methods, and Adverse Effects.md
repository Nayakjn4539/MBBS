---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Diabetic Drugs And Glucagon
up: 250
---

# Insulin Rapid Preparations, Delivery Methods, and Adverse Effects

### Rapid-Acting Insulin Preparations

Exogenous [[insulin]] is administered to replace absent insulin secretion in [[type 1 diabetes mellitus]] or to supplement insufficient insulin secretion in [[type 2 diabetes mellitus]]. Human insulin is produced by [[recombinant DNA technology]] using genetically altered strains of [[Escherichia coli]] or [[yeast]]. Modification of the amino acid sequence of human insulin produces insulin analogs with altered pharmacokinetic properties, primarily varying their onset and duration of activity. 

Rapid-acting [[type 1 diabetes mellitus#Insulin Preparations|insulin preparations]] have a rapid onset and short duration of action, closely mimicking the physiological insulin release pattern that normally occurs after a meal. They are administered right before meals to reduce postprandial [[Blood glucose homeostasis|blood glucose]] elevations. 

*   **Insulin lispro**: Created by the reversal of amino acids proline and lysine at positions B28 and B29.
*   **Insulin aspart**: Created by replacing the proline at position B28 with aspartic acid. This structural change reduces the tendency of the insulin molecules for self-aggregation.
*   **Insulin glulisine**: Created by replacing asparagine with lysine at position B23, and replacing lysine with glutamic acid at position B29.

| Insulin Preparation | Onset of Action | Clinical Application |
| :--- | :--- | :--- |
| **Insulin lispro** | Rapid | Controls mealtime [[Diabetes Mellitus\|hyperglycemia]]; used in continuous subcutaneous insulin infusion |
| **Insulin aspart** | Rapid | Taken just before major meals; available in biphasic mixtures |
| **Insulin glulisine** | Rapid | Covers prandial carbohydrate intake; suitable for insulin pump use |

**Mnemonic to remember rapid-acting insulins:** 
*“There is no **LAG** with rapid insulin!”*
*   **L** = **Insulin Lispro**
*   **A** = **Insulin Aspart**
*   **G** = **Insulin Glulisine**

---

### Delivery Methods of Insulin

Because insulin is a polypeptide, it is readily degraded by proteolytic enzymes in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] if taken orally, necessitating alternative routes of administration. 

*   **Subcutaneous injection**: The most common and standard route for routine [[Management of Diabetes Mellitus|insulin therapy]]. Absorption rates can be influenced by the exact injection site, local blood supply, temperature, and physical activity. 
*   **Continuous subcutaneous insulin infusion (CSII)**: Commonly known as an insulin pump. This programmable device eliminates the need for multiple daily injections by delivering a continuous basal rate of a rapid-acting insulin analog and allowing the patient to self-administer a bolus of insulin to cover mealtime carbohydrate intake.
*   **Intravenous administration**: Regular insulin (soluble insulin) is the only type of insulin suitable for intravenous use. This route is exclusively reserved for the management of hyperglycemic emergencies, such as [[diabetic ketoacidosis]] and hyperglycemic hyperosmolar state, where a rapid correction of metabolic abnormalities is required. 
*   **Inhaled insulin**: Formulations (e.g., Technosphere, Afrezza) are available for pulmonary delivery. This provides a needle-free alternative but is strictly contraindicated in patients with chronic pulmonary diseases, such as [[bronchial asthma]] or chronic obstructive pulmonary disease (COPD).

> [!warning] Diagram Alert
> flowchart comparing subcutaneous, intravenous, and inhalational routes of insulin administration including indications and contraindicated patient populations

---

### Adverse Effects of Insulin Therapy

The use of exogenous insulin requires strict monitoring, as it carries a narrow therapeutic index with potentially life-threatening complications.

**1. [[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia|Hypoglycemia]]**
This is the most common and dangerous adverse effect of insulin therapy.
*   *Precipitating Factors:* Occurs due to an excessive injected insulin dose, missed meals (insufficient caloric intake), or sudden/excessive physical exertion. 
*   *Clinical Manifestations:* Initial warning signs include anxiety, sweating, palpitations, tremors, and weakness (often mediated by counter-regulatory [[Autonomic Nervous System|sympathetic nervous system]] activation). 
*   *Treatment:* Primary therapy is immediate administration of oral carbohydrates. In cases of severe hypoglycemia or coma where the patient cannot safely consume oral glucose, the treatment is intravenous glucose or intramuscular/subcutaneous injection of [[glucagon]].

**2. Weight Gain**
Intensive insulin therapy promotes the cellular uptake of glucose, lipogenesis, and protein synthesis while inhibiting catabolism (such as lipolysis and gluconeogenesis). This overall anabolic effect frequently results in modest to significant weight gain in treated patients.

**3. Hypersensitivity Reactions**
While historically common with animal-derived bovine insulin and porcine insulin, localized or systemic immune responses and allergic reactions are now significantly less frequent due to the nearly universal use of recombinant human insulin. 

**4. Hypokalemia**
Insulin administration drives the rapid intracellular shift of potassium ions. If given aggressively, particularly during the rapid correction of diabetic ketoacidosis with intravenous fluids and regular insulin, it can precipitate severe [[hypokalemia]], necessitating careful monitoring and potassium supplementation.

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
