---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 885
Date: 2026-09-18
Time: 14:40
video link:
---

# Acute Metabolic Complications of Diabetes Mellitus

### Diabetic Ketoacidosis (DKA)

[[Diabetic ketoacidosis]] is a severe, acute metabolic complication almost exclusively seen in patients with **Type 1** [[Diabetes mellitus]]. It is typically precipitated by exposure to stress, infections, or a failure to take [[insulin]] therapy.

**Pathogenesis of DKA**
The fundamental mechanism of DKA involves a severe lack of insulin combined with an excess of [[glucagon]].
1. **Lipid Breakdown:** Severe insulin deficiency triggers massive [[lipolysis]] within adipose tissue, releasing large amounts of [[free fatty acids]] into the plasma. 
2. **Ketogenesis:** The free fatty acids are transported to the liver, where they undergo oxidation through acetyl coenzyme-A to form [[ketone bodies]] (primarily acetoacetic acid and beta-hydroxybutyric acid). This oxidation process is drastically accelerated by elevated glucagon levels.
3. **Acidosis:** When the rate of [[ketogenesis]] exceeds the tissues' ability to utilize these ketone bodies, it results in ketonemia (ketones in blood) and ketonuria (ketones in urine). Associated severe dehydration limits urinary excretion, culminating in a systemic metabolic ketoacidosis.

> [!warning] Diagram Alert
> flowchart showing the sequence of evolution of diabetic ketoacidosis from absolute insulin deficiency to massive lipolysis, hepatic ketogenesis, and decreased alkali reserve

**Clinical Features of DKA**
*   **Age and Onset:** More common in younger age groups with a rapid prodromal phase of < 24 hours.
*   **Symptoms:** Anorexia, nausea, vomiting, mental confusion, and ultimately [[coma]].
*   **Signs:** Deep and fast breathing known as Kussmaul's respiration and severe [[Chronic abdominal pain|abdominal pain]].

*Mnemonic to remember DKA features: **DKA***
*   **D** - [[Metabolic Acidosis|Dehydration]] / Delirium
*   **K** - Kussmaul's respiration / Ketones
*   **A** - [[Acidosis]] / Abdominal pain

### Hyperosmolar Hyperglycemic State (HHS)

Hyperosmolar hyperglycemic state (also known as hyperosmolar non-ketotic coma) is an acute complication that predominantly affects older patients with **Type 2** Diabetes mellitus.

**Pathogenesis and Features of HHS**
Unlike DKA, patients with HHS have sufficient residual insulin to prevent massive lipolysis and ketogenesis, thus severe acidosis is absent. However, the insulin is insufficient to facilitate [[glucose]] utilization, leading to profound hyperglycemia.
*   **Onset:** Insidious prodromal clinical features developing over several days.
*   **Glucose Levels:** Extremely high plasma glucose levels, frequently exceeding 600 mg/dL.
*   **Osmolarity:** Results in severe dehydration and a highly elevated serum osmolarity (> 330 mOsm/L).
*   **Symptoms:** Leads to profound altered mental status, stupor, or coma but lacks the classic abdominal pain or Kussmaul's respiration seen in DKA.

### Comparison: DKA vs. HHS

The following table contrasts the critical laboratory and clinical parameters distinguishing the two primary hyperglycemic emergencies:

| Parameter | Diabetic ketoacidosis (DKA) | Hyperosmolar hyperglycemic state (HHS) |
| :--- | :--- | :--- |
| **Common Patient Profile** | Type 1 DM, younger age | Type 2 DM, older age |
| **Prodromal Period** | < 24 hours | Several days |
| **Abdominal Pain / Kussmaul's** | Present | Absent |
| **Plasma Glucose** | > 250 mg/dL | Very high (> 600 mg/dL) |
| **Arterial pH** | < 7.30 (often < 7.00 in severe cases) | > 7.30 |
| **Serum Bicarbonate** | < 15 mEq/L | > 15 mEq/L (often > 20 mEq/L) |
| **Blood / Urine Ketones** | Markedly increased (++++) | Absent or mild increase (±) |
| **Beta-hydroxybutyrate** | High | Normal or mildly raised |
| **Effective Serum Osmolarity** | Variable (< 320 mOsm/L) | Markedly high (> 330 mOsm/L) |
| **Anion Gap** | > 12 (High) | Variable |
| **Serum Lactate** | 2-3 mmol/L | 1-2 mmol/L |

### Hypoglycemia

[[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia|Hypoglycemia]] is a common acute, life-threatening metabolic complication primarily affecting patients with **Type 1** Diabetes mellitus.

**Causes and Complications**
*   **Precipitating Factors:** An episode is typically triggered by excessive administration of insulin, missing a meal, or sudden exposure to physical or emotional stress.
*   **Consequences:** If not promptly corrected, severe hypoglycemic episodes can produce permanent brain damage. 
*   **Somogyi Effect:** Severe hypoglycemia can occasionally trigger a massive counter-regulatory hormone response, resulting in worsening of diabetic control and rebound hyperglycemia, a phenomenon known as the Somogyi effect.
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
