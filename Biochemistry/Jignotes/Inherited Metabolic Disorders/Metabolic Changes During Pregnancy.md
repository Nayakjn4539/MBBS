---
status: pending
tags: []
subject: Biochemistry
topic: Inherited Metabolic Disorders
up: 547
---
# Metabolic Changes During Pregnancy

### Normal Metabolic Adaptations During Pregnancy

During pregnancy, the maternal body undergoes significant metabolic adaptations to support the demands of the developing [[Human Chorionic Gonadotropin|fetus]]. The fetus acts as a nutrient-requiring organism that relies predominantly on [[glucose]] for energy, but also utilizes [[amino acids]], lactate, [[fatty acids]], and [[ketone bodies]]. 

> [!warning] Diagram Alert
> Flowchart showing the maternal-fetal transfer of glucose, amino acids, and lipids, and the corresponding hormonal shifts in the maternal circulation

#### 1. Hormonal Shifts and Insulin Resistance
The placenta plays a central role in altering maternal metabolism by secreting hormones that mobilize nutrients.
*   **Placental Hormones:** The placenta secretes placental lactogen and two steroid hormones, [[Cholesterol to steroid hormones|estradiol]] and [[progesterone]]. 
*   **Lipid Mobilization:** Placental lactogen actively stimulates [[lipolysis]] in maternal adipose tissue.
*   **Insulin Sensitivity:** Estradiol and progesterone induce maternal [[Metabolic Syndrome\|insulin resistance]]. This is a crucial physiological adaptation that decreases maternal insulin sensitivity, thereby preventing maternal tissues from fully utilizing [[Blood glucose homeostasis|blood glucose]] so that an adequate supply of glucose remains available for the fetus.

#### 2. The Exaggerated Starve-Feed Cycle
The regular starve-feed cycle is significantly perturbed during pregnancy, leading to rapid metabolic swings.

*   **Fasting State (Accelerated Starvation):** 
    *   Pregnant women enter the starved state much more rapidly after meals due to the continuous consumption of glucose and amino acids by the fetus. 
    *   Levels of plasma glucose, amino acids, and [[insulin]] fall rapidly.
    *   Concurrently, levels of [[glucagon]] and placental lactogen rise, which strongly stimulates lipolysis and [[ketogenesis]].
    *   **Clinical Consequence:** The high fetal demand can easily precipitate maternal hypoglycemia, particularly if there are long intervals between meals or during the night.
*   **Fed State:** 
    *   In the fed state, pregnant women exhibit elevated levels of insulin and glucose.
    *   They demonstrate a marked resistance to exogenous insulin.

#### 3. Lipid and Cholesterol Metabolism
*   **Cholesterol Transfer:** Maternal LDL cholesterol serves as a highly important precursor for the synthesis of placental steroids, specifically estradiol and progesterone.

---

### Pathological Metabolic Disorders in Pregnancy

When the normal metabolic adaptations of pregnancy become dysregulated, or when specific genetic mutations are present, several life-threatening metabolic complications can arise. 

#### 1. Gestational Diabetes Mellitus (GDM)
*   **Pathogenesis:** A serious pregnancy-associated disorder where the normal pregnancy-induced insulin resistance becomes overly exaggerated, and the maternal [[pancreas]] is unable to compensate with increased insulin secretion. 
*   **Impact:** Leads to maternal [[Diabetes Mellitus\|hyperglycemia]], which adversely affects [[Apoptosis|fetal development]] and increases the incidence of fetal malformation.

#### 2. Acute Fatty Liver of Pregnancy
*   **Pathogenesis:** Caused by a maternal and fetal defect in mitochondrial fatty acid oxidation. Specifically, there is reduced activity of the enzyme long chain 3-hydroxyacyl-CoA dehydrogenase. 
*   **Clinical Features:** Patients present with nausea, malaise, [[jaundice]], and [[Systemic hypertension|hypertension]] in the second half of pregnancy.
*   **Metabolic Consequences:** The defect leads to massive fatty infiltration of the liver, depletion of glycogen stores, and impaired [[gluconeogenesis]], ultimately resulting in profound [[Hypoglycemia in neonate|hypoglycemia]], [[Clotting Factors|coagulopathy]], and hepatic coma.

#### 3. Cholestasis of Pregnancy
*   **Pathogenesis:** High levels of [[estrogen]] and progesterone slow down gallbladder function, impeding the normal flow of [[bile]].
*   **Clinical Features:** Accumulation of [[bile salts]] in the blood leads to severe generalized pruritus (itching) and sometimes jaundice, typically in the third trimester.

#### 4. Toxemia of Pregnancy (Preeclampsia/Eclampsia)
*   **Genetic/Metabolic Link:** In some cases, severe hypertension and [[eclampsia]] are associated with a mutation in the mineralocorticoid receptor (the S810L mutation).
*   **Mechanism:** In this mutated state, the elevated pregnancy hormones (specifically progesterone) function anomalously as an agonist rather than an antagonist, inducing massive sodium reabsorption in the [[kidney]], leading to severe hypertension.

#### 5. Physiological vs. Pathological Glycosuria
*   **Physiological Glycosuria:** Occurs in 15-20% of normal pregnancies due to a lowering of the [[renal threshold]] for glucose.
*   **Pathological Glycosuria:** If accompanied by elevated fasting blood glucose, it indicates [[diabetes mellitus]]. 

---

### Summary Table: Normal vs. Pathological Shifts

| Metabolic Parameter | Normal Pregnancy Adaptation | Pathological Pregnancy State |
| :--- | :--- | :--- |
| **Blood Glucose** | Mild fasting hypoglycemia; reduced insulin sensitivity | Severe hyperglycemia ([[Diabetes Mellitus in Pregnancy\|Gestational Diabetes Mellitus]]) |
| **Lipid Metabolism** | Increased lipolysis to spare glucose for the fetus | Impaired [[Hepatic Fatty Acid Oxidation\|fatty acid oxidation]] leading to [[Acute Fatty Liver of Pregnancy]] |
| **Renal Function** | Mildly lowered renal threshold causing benign [[glycosuria]] | Massive sodium retention via mutant mineralocorticoid receptors causing toxemia of pregnancy |
| **Bile Flow** | Mildly slowed due to hormones | Severe accumulation of bile salts causing Cholestasis of pregnancy |

---

### Mnemonic for Metabolic Adaptations in Pregnancy
To remember the major normal metabolic adaptations during pregnancy, remember the acronym **PREG**:
*   **P**lacental hormones drive the changes (placental lactogen, estradiol, progesterone).
*   **R**esistance to insulin occurs in maternal tissues.
*   **E**xaggerated starve-feed cycle (accelerated fasting ketogenesis and lipolysis).
*   **G**lucose is spared for the fetus.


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
