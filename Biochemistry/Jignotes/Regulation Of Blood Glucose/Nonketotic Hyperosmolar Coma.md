---
status: pending
tags: []
subject: Biochemistry
topic: Regulation Of Blood Glucose
up: 347
---
# Nonketotic Hyperosmolar Coma

### Nonketotic Hyperosmolar Coma (Hyperglycemic Hyperosmolar State)

Nonketotic hyperosmolar coma, also widely known as Hyperglycemic Hyperosmolar State (HHS), is a severe, life-threatening complication of [[Type 2 Diabetes Mellitus]]. It is characterized by extreme [[Diabetes Mellitus|hyperglycemia]], profound dehydration, and altered mental status or [[coma]], occurring without significant [[Metabolic Acidosis|ketoacidosis]]. 

#### Epidemiology and Risk Factors
*   **Demographics:** Most commonly seen in the **elderly population**.
*   **Underlying Condition:** Typically occurs in patients with Type 2 Diabetes Mellitus, sometimes presenting as the very first manifestation of previously unrecognized diabetes.
*   **Precipitating Factors:** 
    *   Metabolic stress or acute illness (e.g., [[Hospital Infection Control|infection]], [[Myocardial Infarction)\|myocardial infarction]]).
    *   Failure to take hypoglycemic drugs or [[insulin]].
    *   Decreased ability to sense thirst or physical inability to obtain fluids (common in the elderly).

#### Pathophysiology
The cascade of events leading to nonketotic hyperosmolar coma involves a vicious cycle of hyperglycemia and fluid loss:

1.  **Initial Trigger:** An underlying stressor or missed medication leads to a spike in [[Blood glucose homeostasis|blood glucose levels]].
2.  **[[Water diuresis and osmotic diuresis#Osmotic Diuresis|Osmotic Diuresis]]:** Severe hyperglycemia exceeds the [[renal threshold]] for glucose reabsorption. This causes massive urinary losses of water, [[glucose]], and essential [[Normal maintenance fluid and electrolyte requirements|electrolytes]] (including [[sodium]], chloride, and [[potassium]]).
3.  **Volume Depletion:** The resulting osmotic diuresis drastically reduces the circulating blood volume (hypovolemia).
4.  **Stress Hormone Release:** The physiological stress of dehydration and hypovolemia triggers the release of counterregulatory hormones (like [[epinephrine]] and [[cortisol]]).
5.  **Worsening Cycle:** These hormones further worsen [[Metabolic Syndrome|insulin resistance]] and drive hepatic [[gluconeogenesis]], driving the blood glucose levels even higher—often exceeding **1000 mg/dL**.

> [!warning] Diagram Alert
> Flowchart illustrating the vicious cycle of nonketotic hyperosmolar coma, starting from a precipitating stressor, leading to severe hyperglycemia, massive osmotic diuresis, profound dehydration, release of stress hormones, and worsening hyperglycemia leading to coma

#### Why is there NO Ketoacidosis?
The distinct absence of [[ketosis]] (unlike in [[Diabetic Ketoacidosis]]) is primarily due to the hormonal balance in Type 2 Diabetes Mellitus:
*   **Residual Insulin Secretion:** Patients still produce small, basal amounts of insulin. This residual insulin concentration in the portal blood is sufficient to inhibit [[lipolysis]] in adipose tissue and block hepatic [[ketogenesis]].
*   **Unaffected Gluconeogenesis:** While the low insulin levels prevent ketone body formation, they are *not* high enough to suppress hepatic gluconeogenesis or facilitate peripheral glucose uptake, leading to unopposed hyperglycemia.
*   **Free Fatty Acid Levels:** Circulating levels of [[free fatty acids]] may not be elevated enough to drive ketone production.

#### Clinical Presentation
*   **Extreme Hyperglycemia:** Blood glucose levels frequently >1000 mg/dL.
*   **Severe Dehydration:** Poor skin turgor, dry mucous membranes, and [[Postural Hypotension|hypotension]].
*   **Neurological Symptoms:** Ranging from lethargy and confusion to extreme coma.
*   **Absence of Acidosis:** No [[Kussmaul breathing]] and no fruity acetone breath (which are hallmarks of ketoacidosis).

#### Medical Management
The immediate therapeutic approach focuses on aggressive stabilization:
1.  **Fluid Resuscitation:** Restoring water balance and [[Blood Volume Measurement|blood volume]] via intravenous fluids is the absolute most critical first step. 
2.  **Electrolyte Correction:** Careful monitoring and replacement of electrolytes, specifically potassium and sodium, which are depleted due to prolonged osmotic diuresis.
3.  **Insulin Therapy:** Intravenous insulin to slowly and safely correct the hyperglycemia. 
4.  **Treating the Underlying Cause:** Identifying and managing the precipitating infection or medical event.

*Note: The mortality rate for nonketotic hyperosmolar coma is considerably higher than that of Diabetic Ketoacidosis (DKA), making rapid recognition and treatment essential.*

---

### Mnemonic 
To remember the core features and triggers of HHS, think of the **5 H's**:
*   **H**yperglycemia (Extreme, >1000 mg/dL)
*   **H**yperosmolarity (Due to massive water loss)
*   **H**ypovolemia (Profound dehydration)
*   **H**idden (Often unrecognized diabetes or masked thirst in the elderly)
*   **H**eart/Health stress (Triggered by MI, Infection, or missed meds)

---

### Comparative Table: HHS vs. DKA

| Feature | Nonketotic Hyperosmolar Coma (HHS) | Diabetic Ketoacidosis (DKA) |
| :--- | :--- | :--- |
| **Typical Patient** | Elderly, Type 2 Diabetes Mellitus | Young, [[Type 1 Diabetes Mellitus]] |
| **Blood Glucose** | Extremely high (> 1000 mg/dL) | High (usually 250 - 600 mg/dL) |
| **Ketone Bodies** | Absent or trace | Markedly elevated (Ketonemia/Ketonuria) |
| **Acidosis / pH** | Normal or mild | Severe Metabolic Acidosis |
| **Dehydration** | Profound / Severe | Moderate to Severe |
| **Mortality** | Higher | Lower |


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
