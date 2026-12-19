---
status: pending
tags: []
subject: Pediatrics
topic: Fluid And Electrolyte Disturbance
up: 43
---

# Normal maintenance fluid and electrolyte requirements

### Fluid And Electrolyte Disturbance: Normal Maintenance Fluid and Electrolyte Requirements

**Definition**
Maintenance fluid therapy is provided to replace the ongoing normal daily physiological losses of water and electrolytes. This encompasses:
*   **Sensible losses**: Urinary and fecal water losses.
*   **Insensible losses**: Evaporative losses from the respiratory tract and moist surfaces of the skin (which play a critical role in thermoregulation). 

---

### Calculation of Maintenance Fluid Volume
The standard method for calculating maintenance fluid requirement in children is the **Holliday-Segar formula**, which estimates the water requirement based on average caloric expenditure (heat production) and water of evaporation (heat dissipation). 

**Table: Holliday-Segar Formula for Daily and Hourly Fluid Requirements**

| Body Weight | Per Day (24 hours) | Per Hour |
| --- | --- | --- |
| **0–10 kg** | 100 mL/kg | 4 mL/kg |
| **10–20 kg** | 1000 mL + 50 mL/kg for each kg > 10 kg | 40 mL + 2 mL/kg for each kg > 10 kg |
| **> 20 kg** | 1500 mL + 20 mL/kg for each kg > 20 kg | 60 mL + 1 mL/kg for each kg > 20 kg |

*Note*: 
*   For smaller children weighing 6–15 kg, volume calculations based on **[[Normal maintenance fluid and electrolyte requirements|body surface area]] (BSA)** (1400–1500 mL/m²/day) may be preferred. Weight-based formulas can deliver 20–50% more volume in this weight group and overestimate electrolyte-free water, predisposing the child to hyponatremia. 

---

### Normal Electrolyte Requirements
The daily maintenance requirements for electrolytes in a healthy child (assuming no significant gastrointestinal, renal, or skin losses) are originally derived from the electrolyte composition of human and cow's milk:
*   **[[Sodium]] ($Na^+$)**: 3 mEq/kg/day 
*   **[[Potassium]] ($K^+$)**: 2 mEq/kg/day 
*   **Chloride ($Cl^-$)**: 5 mEq/kg/day (usually met by using sodium chloride or potassium chloride salts)
*   **[[Glucose]]**: 5 g/kg/day 

---

### Choice of Maintenance Fluid: Current Concepts
Historically, hypotonic solutions (like Isolyte P, or 0.2% / 0.45% Normal Saline with 5% Dextrose) were widely used for pediatric maintenance therapy based on healthy child parameters. However, the current clinical understanding has evolved significantly due to the risks associated with sick hospitalized children.

*   **Pathophysiology in the sick child**: Acutely ill hospitalized children frequently experience non-osmotic stimuli (such as stress, pain, hypoxia, pneumonia, or surgery) that trigger the inappropriate release of **[[antidiuretic hormone]] (ADH)**. This markedly decreases their ability to excrete electrolyte-free water, making them highly prone to hospital-acquired **[[hyponatremia]]**. 
*   **Current Recommendation**: To prevent hyponatremia, children aged 28 days to 18 years requiring maintenance IV fluids should routinely receive **isotonic fluids** (e.g., 0.9% Normal Saline with 5% Dextrose and 20 mEq/L KCl).
*   **Exceptions**: Isotonic fluids may not be appropriate in specific scenarios such as in neonates, patients undergoing neurosurgery, children with heart disease, liver diseases, **[[acute kidney injury]] (AKI)**, severe watery diarrhea, burns, or **[[diabetes insipidus]]** (where free water replacement is crucial).
*   *Caution*: Pure 5% Dextrose in water or 0.2%/0.45% Saline without dextrose should never be infused alone, as their low osmolality can cause an osmotic shift of free water into red blood cells, leading to hemolysis.

---

### Modifications to Maintenance Fluid Volume
There is no single maintenance intravenous fluid volume that fits all clinical scenarios. The prescription must be individualized and monitored via daily weights, fluid balance, and biochemical parameters. 

**Table: Clinical Conditions Requiring Change in Daily Maintenance Fluid Volume**

| Decrease Maintenance Therapy Volumes | Increase Maintenance Therapy Volumes |
| --- | --- |
| Postoperative children | Increased activity / Fever |
| Brain or lung diseases (e.g., **meningitis**, **[[Rabies\|encephalitis]]**, **[[bronchiolitis]]**, **[[pneumonia]]**) | Increased skin loss: **[[Burns]]** / excessive sweating |
| Coma | Tachypnea / Tachycardia |
| **[[Hypothermia]]** | Dry environment |
| **[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]** | Hyperventilation |
| Oliguria / anuria (e.g., **acute kidney injury**) | Capillary leak / third spacing of fluid |
| Highly humidified atmosphere | Extreme low birth weight |
| Humidified ventilator circuits | Use of overhead heaters / **[[phototherapy]]** units |
| | **Polyuria** |
| | Surgical drains |

**Special Considerations**:
*   **Critically ill children**: It is proposed that sick children in intensive care receive 60–70% of their calculated maintenance fluids to minimize the risk of fluid overload and hyponatremia.
*   **Oligoanuric Acute Kidney Injury (AKI)**: Patients should only receive fluids strictly equivalent to their insensible losses (400 mL/m²/day) plus measured urine output and other sensible losses.
*   **Nutrition Note**: Maintenance IV fluids only provide about 20% of daily caloric needs (enough to avoid starvation ketoacidosis and diminish protein degradation). They do not replace daily nutrient requirements, so the feasibility of transition to enteral fluids and nutrition should always be actively considered.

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
