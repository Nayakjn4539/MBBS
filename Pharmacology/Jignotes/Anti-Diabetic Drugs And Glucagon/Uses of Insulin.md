---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Diabetic Drugs And Glucagon
up: 253
---

# Uses of Insulin

### [[Insulin]] Therapy Indications

#### 1. [[Type 1 Diabetes Mellitus]] (IDDM)
* Patients with Type 1 Diabetes Mellitus lack functional [[beta cells]] in the [[pancreas]] and therefore have an absolute deficiency of endogenous insulin.
* They rely completely on exogenous insulin to control [[Diabetes Mellitus|hyperglycemia]], avoid [[Metabolic Acidosis|ketoacidosis]], and maintain acceptable levels of glycosylated hemoglobin (HbA1c).
* **Goal:** Maintain [[Blood glucose homeostasis|blood glucose]] as close to normal as possible and avoid wide fluctuations.
* **Regimen:** Managed with a combination of long-acting insulin for basal coverage and rapid-acting insulin or short-acting insulin for postprandial (mealtime) coverage. Delivery methods include the basal-bolus regimen or continuous subcutaneous insulin infusion via an insulin pump.

#### 2. [[Type 2 Diabetes Mellitus]] (NIDDM)
* Used when diet,[[Preconceptional Counselling#Lifestyle Modifications|lifestyle modifications]]], and oral hypoglycemic agents (OHAs) (like [[Anti-Diabetic Drugs|metformin]] or [[sulfonylureas]]) fail to control blood glucose (often termed secondary failure to OHAs).
* Indicated in patients presenting with primary failure, meaning they are markedly symptomatic and/or have highly elevated blood glucose levels or HbA1c > 7-9% despite initial oral therapy.
* Used when oral drugs are contraindicated (e.g., severe renal dysfunction where metformin carries a high risk of lactic acidosis).
* **Regimen:** Often initiated as a single daily dose of intermediate-acting insulin (like NPH insulin) or long-acting insulin at bedtime in combination with oral metformin.

#### 3. [[Diabetic Ketoacidosis]] (DKA)
* A life-threatening medical emergency and a complication primarily of Type 1 Diabetes Mellitus, often precipitated by [[Hospital Infection Control|infection]], trauma, or severe stress.
* Characterized by severe hyperglycemia, [[acidosis]], and ketonemia.
* **Treatment of Choice:** Regular insulin administered via the intravenous route is the only suitable preparation for emergencies.
* **Mechanism:** Intravenous insulin completely inhibits [[lipolysis]] and [[gluconeogenesis]] and produces near-maximal stimulation of glucose uptake, facilitating the clearance of [[ketone bodies]] from the blood.
* **Administration:** Given as an IV bolus (0.1-0.2 U/kg) followed by continuous intravenous infusion (0.1 U/kg/hr), carefully adjusting the rate based on the fall of blood glucose.

#### 4. Hyperglycemic Hyperosmolar State (HHS) / Nonketotic Hyperglycemic Coma
* Occurs typically in elderly patients with Type 2 Diabetes Mellitus.
* Characterized by extremely high blood glucose (>600 mg/dL) and high serum osmolality (>320 mOsm/L) without significant [[ketosis]], leading to severe dehydration and altered consciousness or [[coma]].
* **Treatment:** Handled similarly to Diabetic Ketoacidosis using massive intravenous fluid replacement and a continuous intravenous infusion of regular insulin. Patients with HHS may be more sensitive to insulin than those with DKA.

#### 5. Special Situations and Stress States
* **Pregnancy and [[Diabetes Mellitus in Pregnancy\|Gestational Diabetes]]:** Insulin is the preferred and safest agent for managing diabetes mellitus during pregnancy because it provides tight glycemic control without crossing the placental barrier to adversely affect the [[Human Chorionic Gonadotropin|fetus]].
* **Surgery, Trauma, and Severe Infections:** Patients with Type 2 Diabetes Mellitus who are normally well-controlled on oral antidiabetic drugs often require a temporary switch to [[Management of Diabetes Mellitus|insulin therapy]] to manage the stress-induced surge in [[Blood Glucose Regulation#Counter-Regulatory Hormones|counter-regulatory hormones]] (like [[glucagon]], adrenaline, and [[glucocorticoids]]) that elevate blood glucose. 

> [!warning] Diagram Alert
> Flowchart detailing the stepwise approach to insulin therapy initiation in Type 2 Diabetes Mellitus, transitioning from a single basal dose alongside oral agents to a full basal-bolus regimen

#### Mnemonic for Uses of Insulin
To easily recall the primary indications for insulin therapy, use the mnemonic **INSULIN**:
* **I** - **I**DDM (Type 1 Diabetes Mellitus)
* **N** - **N**on-ketotic hyperosmolar state (Hyperglycemic Hyperosmolar State)
* **S** - **S**tress, Surgery, and Severe infections (Temporary transition in Type 2 DM)
* **U** - **U**ncontrolled Type 2 Diabetes Mellitus (Failure of oral hypoglycemic agents)
* **L** - **L**iver or [[Acute renal failure|kidney failure]] (When oral antidiabetic drugs are contraindicated)
* **I** - **I**ntravenous emergency use for Diabetic Ketoacidosis (DKA)
* **N** - **N**ew onset pregnancy / Gestational Diabetes

#### Summary Table: Preferred Insulin Types Based on Indication

| Clinical Indication | Preferred Insulin Preparation | Route of Administration | Rationale |
| :--- | :--- | :--- | :--- |
| **Type 1 Diabetes Mellitus (Maintenance)** | Basal insulin (e.g., Insulin glargine) + Prandial insulin (e.g., Insulin lispro) | Subcutaneous injection | Mimics physiological insulin secretion |
| **Diabetic Ketoacidosis (DKA)** | Regular insulin (Soluble insulin) | Intravenous infusion | Rapid onset, immediate bioavailability in emergency states |
| **Hyperglycemic Hyperosmolar State** | Regular insulin | Intravenous infusion | Rapid correction of severe hyperglycemia |
| **Type 2 Diabetes Mellitus (Add-on)** | Intermediate-acting insulin (NPH insulin) or Long-acting insulin | Subcutaneous injection | Provides basal coverage to supplement oral hypoglycemic agents |
| **Postprandial Hyperglycemia** | Rapid-acting insulin (Insulin aspart, Insulin glulisine) | Subcutaneous injection | Rapid peak action precisely matches the mealtime [[glucose]] load |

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
