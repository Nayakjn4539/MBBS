---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Diabetic Drugs And Glucagon
up: 251
---

# Insulin Intermediate Preparations, Delivery Methods, and Adverse Effects

### Intermediate-Acting Insulin Preparations

Intermediate-acting insulin preparations are designed to mimic basal insulin secretion and provide glycemic control between meals and overnight. They have a delayed onset, a pronounced peak, and a longer duration of action compared to short-acting insulin.

*   **Neutral Protamine Hagedorn (NPH) / Isophane insulin**: 
    *   Created by complexing regular insulin with protamine (a highly basic protein) and zinc at a neutral pH.
    *   The complexing delays the absorption of [[insulin]] from the subcutaneous injection site. 
    *   **Onset**: 2–4 hours.
    *   **Peak**: 4–12 hours.
    *   **Duration**: 18–24 hours.
    *   Often mixed with rapid-acting or short-acting insulins to provide both basal and prandial coverage.
*   **Lente insulin**: 
    *   An insulin zinc suspension that does not contain foreign proteins like protamine.
    *   Composed of a mixture of **30% amorphous insulin** (semilente, which is rapid-acting) and **70% crystalline insulin** (ultralente, which is long-acting).
*   **Premixed insulin analogs**:
    *   e.g., **Biphasic insulin aspart**: A 70:30 mixture of isophane complex of insulin aspart with uncomplexed insulin aspart. It provides a rapid and predictable onset along with an intermediate duration of action.

> [!warning] Diagram Alert
> Plasma concentration vs. time graph comparing the onset, peak, and duration of intermediate-acting insulin (NPH) with rapid, short, and long-acting insulins

### Insulin Delivery Methods

Insulin is a polypeptide and is completely degraded by proteolytic enzymes in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]; therefore, it cannot be administered orally. Various parenteral and alternative delivery systems are utilized.

| Delivery Method | Description | Clinical Notes & Devices |
| :--- | :--- | :--- |
| **Subcutaneous injection (SC)** | The standard and most common route for daily insulin administration. | **Preferred sites:** Abdomen, anterior thigh, buttocks, and dorsum of arm. Requires site rotation to prevent local complications. Uses prefilled syringes or pen injectors. |
| **Intravenous administration (IV)** | Delivers insulin directly into the systemic circulation for immediate effect. | **Only regular insulin** (soluble insulin) can be administered IV. Lifesaving in [[diabetic ketoacidosis]] (DKA) and hyperglycemic hyperosmolar state. |
| **Continuous subcutaneous insulin infusion (CSII)** | Also known as an **insulin pump**. A programmable device that delivers a continuous basal rate of insulin and patient-triggered boluses. | Utilizes rapid-acting insulin analogs (e.g., insulin lispro, insulin aspart). Eliminates the need for multiple daily injections and tightens glycemic control. |
| **Inhalational insulin** | Powdered regular human insulin (e.g., Technosphere insulin/Afrezza) delivered directly into the lungs. | Rapid onset. **Contraindicated** in patients with chronic lung diseases like [[bronchial asthma]] or chronic obstructive pulmonary disease (COPD). |

> [!warning] Diagram Alert
> Human body map highlighting the preferred subcutaneous injection sites for insulin: abdomen, anterior thighs, buttocks, and posterior upper arms

### Adverse Effects of Insulin

*   **[[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia|Hypoglycemia]]**: The most common and dangerous complication. Caused by an absolute or relative excess of insulin (e.g., overdose, skipped meals, strenuous physical exertion). 
    *   *Management:* Administer oral carbohydrates (if conscious) or intravenous glucose / intramuscular glucagon (if unconscious). 
*   **[[Hypokalemia]]**: Insulin promotes the shift of potassium ions (K+) along with [[glucose]] into the intracellular space via activation of the [[sodium-potassium pump]] (Na+/K+-ATPase). 
*   **Weight gain**: Due to the anabolic effects of insulin, including increased [[lipogenesis]], [[glycogenesis]], and protein synthesis, as well as the prevention of [[glycosuria]].
*   **Lipodystrophy**: Includes lipoatrophy (hollowing of fat) or lipohypertrophy (thickening/lumps of fat) at the injection site. This is minimized by utilizing highly purified recombinant human insulin and rotating injection sites regularly.
*   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]]**: Localized erythema, itching, or rarely systemic [[anaphylaxis]]. Extremely rare nowadays due to the shift away from animal-derived insulins (bovine/porcine) to human insulin.
*   **Insulin edema**: Mild and transient fluid retention, possibly due to insulin-mediated renal sodium retention.

> **Mnemonic: Adverse Effects of Insulin**
> Remember **WHALE-H**:
> **W**eight gain
> **H**ypoglycemia (Most common)
> **A**llergy (Hypersensitivity)
> **L**ipodystrophy (at injection site)
> **E**dema
> **H**ypokalemia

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
