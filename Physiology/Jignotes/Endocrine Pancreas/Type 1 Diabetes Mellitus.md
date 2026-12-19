---
status: pending
tags: []
subject: Physiology
topic: Endocrine Pancreas
up: 933
---

# Type 1 Diabetes Mellitus

### Definition and Etiology
Type 1 Diabetes Mellitus (previously called juvenile-onset diabetes or insulin-dependent diabetes mellitus, IDDM) is a chronic metabolic disorder characterized by an absolute insulin deficiency. 
* **Cause**: It is primarily caused by an autoimmune disorder that selectively destroys the [[beta cells]] ($\beta$ cells) of the pancreatic islets of Langerhans. The adjacent $\alpha$, $\delta$, and F cells typically remain intact.
* **Triggers**: A combination of genetic factors and [[Echinococcus granulosis#Environmental Factors|environmental factors]] initiates the autoimmune destruction.

### Classic Clinical Features (The "3 P's")
Due to the inability of glucose to enter insulin-sensitive tissues, glucose accumulates in the blood, leading to a cascade of classic symptoms:
* **Polyuria**: Severe hyperglycemia exceeds the renal threshold for glucose reabsorption, resulting in glycosuria. This causes an [[Water diuresis and osmotic diuresis#Osmotic Diuresis|osmotic diuresis]], pulling massive amounts of water and electrolytes into the urine.
* **Polydipsia**: The excessive loss of fluid via urination leads to severe cellular and extracellular dehydration, which intensely stimulates the thirst centers.
* **Polyphagia**: Despite high blood glucose, the lack of [[insulin]] prevents glucose from entering the hypothalamic nucleus. The satiatory center (satiety center) is inhibited, while the feeding center (hunger center) is stimulated, driving an intense increase in food intake.

*Mnemonic to remember the classic triad of Diabetes symptoms:*
> **The 3 P's of DM**: **P**olyuria (Peeing), **P**olydipsia (Thirst), **P**olyphagia (Hunger).

**Other manifestations**:
* Marked weight loss and [[Kwashiorkor|muscle wasting]] (as the body breaks down proteins and fats for energy).
* Electrolyte depletion.

### Pathophysiology and Complications
#### Diabetic Ketoacidosis (DKA)
Because cells cannot utilize glucose, the body shifts to fat metabolism for energy. 
* Without insulin to inhibit [[hormone-sensitive lipase]], fat depots undergo massive [[lipolysis]], releasing large quantities of [[free fatty acids]] into the blood.
* In the liver, these fatty acids are cleaved into [[Acetyl-CoA carboxylase|acetyl-CoA]]. The supply rapidly exceeds the tissues' capacity for oxidation, causing acetyl-CoA to condense into acetoacetic acid.
* Some acetoacetic acid is converted into beta-hydroxybutyric acid and acetone. Together, these are known as [[ketone bodies]], and their massive accumulation causes [[ketosis]].
* The accumulation of these strong acids causes a severe [[metabolic acidosis]] ([[diabetic ketoacidosis]]). 
* *Compensatory mechanisms*: The body attempts to compensate via rapid and deep breathing (Kussmaul breathing) to blow off carbon dioxide, and the kidneys excrete large amounts of acid.
* If untreated, the blood pH drops drastically, leading to acidotic coma and death.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Diabetic Ketoacidosis starting from insulin deficiency to lipolysis, ketone body formation, and metabolic acidosis

### Diagnosis
The diagnosis of Type 1 Diabetes Mellitus relies on demonstrating abnormal glucose homeostasis coupled with evidence of insulin deficiency:
* **Fasting Blood Glucose**: Chronically elevated above normal limits (typically > 115 mg/dL to 126 mg/dL depending on diagnostic criteria thresholds).
* **[[Glucose Tolerance Tests|Oral Glucose Tolerance Test]] (OGTT)**: After ingesting a standard glucose load, blood glucose exhibits a much greater than normal rise and fails to fall below 200 mg/dL even after 2 hours.
* **Plasma Insulin Levels**: Markedly low or completely undetectable, which distinguishes it from the hyperinsulinemia often seen in early [[Type 2 Diabetes Mellitus]].

### Comparison: Type 1 vs. Type 2 Diabetes Mellitus
| Feature | Type 1 DM (IDDM) | Type 2 DM (NIDDM) |
| :--- | :--- | :--- |
| **Alternative Name** | Juvenile diabetes mellitus | Maturity on-set DM |
| **Age of Onset** | Usually develops in childhood (< 20 years) | Usually develops after age 40 |
| **Body Habitus** | Individual is typically not obese | Almost all patients are obese |
| **Primary Cause** | Autoimmune disorder causing destruction of $\beta$ cells | Insulin resistance (down-regulated insulin receptors) |
| **Plasma Insulin** | Low or absent | Normal or elevated (initially) |
| **Acute Complications** | Hyperglycemia strongly associated with ketosis & [[acidosis]] (DKA) | Hyperglycemia rarely associated with ketosis |
| **Genetics** | Genetic and environmental factors involved | Genetic factors, strong family history |
| **Treatment** | Insulin subcutaneous injection (rapid, intermediate, or long-acting) | Oral hypoglycemic drugs (e.g., Sulphonylureas, Metformin), diet, exercise, yoga |

*Table data drawn directly from standard physiological comparisons.*

### Treatment and Management
* **Insulin Replacement Therapy**: Since the pancreas produces no endogenous insulin, exogenous insulin is strictly required to restore carbohydrate, fat, and protein metabolism to normal.
* **Insulin Preparations**: Treatment regimens are highly individualized. Typically, patients require a combination of:
  * *Long-acting insulin* given once daily to provide a basal metabolic level.
  * *Short/Rapid-acting insulin* given at mealtimes to handle the acute spikes in blood glucose (mimicking the physiological insulin burst).
* **Management of DKA**: An absolute medical emergency treated with intravenous fluids (to correct dehydration), [[potassium]] and [[sodium]] replacement (to correct electrolyte depletion), and immediate intravenous insulin to halt ketone production and lower glucose.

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
