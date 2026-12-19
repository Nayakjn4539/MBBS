---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Diabetic Drugs And Glucagon
up: 252
---

# Insulin Long Preparations, Delivery Methods, and Adverse Effects

### **Long and Intermediate-Acting Insulin Preparations**

Long-acting and intermediate-acting insulins are designed to provide a continuous, basal level of [[insulin]] to mimic the physiological fasting secretion of the [[pancreas]]. They suppress hepatic gluconeogenesis and [[lipolysis]] between meals and overnight.

#### **Intermediate-Acting Insulins**
*   **NPH insulin (Neutral Protamine Hagedorn / Isophane insulin):** 
    *   Created by complexing regular insulin with protamine and zinc at neutral pH.
    *   The complex delays absorption from the subcutaneous tissue.
    *   **Duration:** 18–24 hours. Often given twice daily for basal coverage.
*   **Lente insulin / Protamine zinc insulin (PZI):** Formulated with varying ratios of amorphous and crystalline zinc insulin to prolong the duration of action.

#### **Long-Acting Insulin Analogues**
Modifications to the amino acid sequence of human insulin alter pharmacokinetic properties to create a delayed, prolonged, and more predictable absorption profile.

*   **Insulin glargine:** 
    *   **Structure:** Two [[arginine]] residues are added to the C-terminus of the B chain, and an [[asparagine]] is replaced by [[glycine]] at the A21 position.
    *   **Mechanism:** Formulated at an acidic pH (pH 4). Upon subcutaneous injection into physiological neutral pH, it precipitates and forms a micro-precipitate depot in the subcutaneous tissue. Monomeric insulin slowly and steadily dissociates from this depot.
    *   **Clinical Profile:** Provides a smooth, "peakless" effect lasting up to 24 hours. Typically given once daily at bedtime.
    *   *Important Note:* Due to its acidic formulation, it **cannot be mixed** in the same syringe with any other insulin preparations.
*   **Insulin detemir:**
    *   **Mechanism:** Contains a fatty acid chain that causes it to strongly bind to [[Albumin|plasma albumin]] and tissue albumin after absorption.
    *   **Clinical Profile:** Slow dissociation from albumin provides a prolonged duration of action with minimal peaks. Frequently administered twice daily. 
*   **Insulin degludec:**
    *   Ultra-long-acting analogue with a duration of action exceeding 24 hours. Forms multi-hexamers in subcutaneous tissue, resulting in very slow, continuous absorption.

**Table: Comparison of Basal Insulin Preparations**

| Insulin Type | Onset of Action | Peak Effect | Duration of Action |
| :--- | :--- | :--- | :--- |
| **NPH insulin** | 1–2 hours | 4–12 hours | 18–24 hours |
| **Insulin detemir** | 1–2 hours | Minimal peak | 12–24 hours |
| **Insulin glargine** | 1–2 hours | Peakless | Up to 24 hours |
| **Insulin degludec** | 1–2 hours | Peakless | > 24 hours |

> [!warning] Diagram Alert
> A line graph comparing the plasma insulin levels over a 24-hour period for NPH (showing a distinct peak) versus Glargine and Detemir (showing a flat, peakless basal plateau).

---

### **Insulin Delivery Methods**

Because insulin is a polypeptide, it is rapidly degraded by proteolytic enzymes in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and undergoes massive first-pass metabolism. Therefore, it cannot be administered via the oral route.

*   **Subcutaneous injection (SC):** 
    *   The standard and most common route for routine management.
    *   Administered via insulin syringes or prefilled pen injectors.
    *   **Preferred sites:** Abdomen (around the umbilicus), anterior thigh, buttocks, and dorsum of the arm. Sites must be rotated to prevent local tissue complications.
*   **Intravenous infusion (IV):** 
    *   Used *only* in emergencies such as [[diabetic ketoacidosis]] (DKA) or severe hyperosmolar hyperglycemic state (HHS). 
    *   *Crucial Rule:* **Only regular insulin** (soluble insulin) can be administered intravenously. Suspensions (like NPH) or modified depot analogues (like glargine) must never be given IV.
*   **Continuous subcutaneous insulin infusion (CSII) / Insulin pump:**
    *   A portable device delivers a continuous basal rate of a rapid-acting insulin analogue (e.g., insulin lispro, insulin aspart).
    *   Allows the patient to trigger a bolus dose to cover mealtime carbohydrate intake or correct [[Diabetes Mellitus|hyperglycemia]].
    *   Eliminates the need for multiple daily injections and mimics physiological insulin secretion closely.
*   **Inhaled insulin:** 
    *   Formulated as a dry powder (e.g., Technosphere insulin) delivered directly to the lungs for rapid systemic absorption.
    *   Used for mealtime coverage.
    *   **Contraindications:** Patients with chronic pulmonary diseases, such as [[bronchial asthma]] or chronic obstructive pulmonary disease (COPD), due to the risk of bronchospasm.

---

### **Adverse Effects of [[Management of Diabetes Mellitus|Insulin Therapy]]**

Despite its life-saving benefits, exogenous insulin administration carries several risks. 

*   **[[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia|Hypoglycemia]]:** 
    *   The most common and dangerous complication. 
    *   Caused by an insulin overdose, delayed or missed meals, or excessive physical exertion.
    *   *Symptoms:* [[Tachycardia]], [[Sweating Mechanism|sweating]], palpitations, tremors, anxiety, and potentially neuroglycopenia (confusion, seizures, coma).
    *   *Treatment:* Conscious patients are given oral [[carbohydrates]] (glucose). Unconscious patients require intravenous glucose (dextrose) or intramuscular [[glucagon]].
*   **Weight gain / [[Obesity]]:** Insulin promotes [[lipogenesis]] and [[glycogenesis]] while inhibiting lipolysis and protein degradation. Improved metabolic control and reduced [[glycosuria]] also contribute to weight gain.
*   **Lipodystrophy:** 
    *   *Lipoatrophy* (loss of subcutaneous fat) or *Lipohypertrophy* (enlargement of fat mass) can occur at the injection site.
    *   This delays and disrupts insulin absorption. Prevented by routinely rotating the injection sites.
*   **Insulin allergy / [[Hypersensitivity]]:** 
    *   Local or systemic allergic reactions ([[urticaria]], [[anaphylaxis]]) were historically common with animal-derived insulins. 
    *   Extremely rare today with the use of highly purified recombinant human insulin.
*   **[[Edema]]:** Rare occurrence of salt and water retention due to insulin-mediated sodium reabsorption in the renal tubules.
*   **[[Hypokalemia]]:** Insulin drives potassium ions into the intracellular space. This is a therapeutic advantage in treating hyperkalemia but can cause dangerous hypokalemia during the aggressive treatment of diabetic ketoacidosis.

**Mnemonic to remember Insulin Adverse Effects:**
**HALO**
*   **H**ypoglycemia (Most common)
*   **A**llergy (Rare with human insulin)
*   **L**ipodystrophy (Prevent by rotating sites)
*   **O**besity / Weight gain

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
