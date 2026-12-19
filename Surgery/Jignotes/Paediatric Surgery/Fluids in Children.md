---
status: pending
tags: []
subject: Surgery
topic: Paediatric Surgery
up: 20
---
# Fluids in Children

### Physiological Considerations

Children are not merely small adults; their physiological parameters regarding fluids differ significantly based on age.

**Total Blood Volume (TBV) by Age**
*   **Neonate:** ~85 mL/kg
*   **Infant (1 month):** ~100 mL/kg
*   **Child:** 75–80 mL/kg

### Preoperative Fluid Management

Modern guidelines advocate for minimizing starvation times to reduce the metabolic stress response.

*   **Fasting Guidelines:** Clear fluids are allowed up to **2 hours** before surgery.
*   **Carbohydrate Loading:** Administration of a carbohydrate drink reduces perioperative anxiety, thirst, and postoperative [[Metabolic Syndrome|insulin resistance]].
*   **Maintenance:** Avoiding unnecessary fasting and initiating early oral/enteral/parenteral nutrition preserves body mass. Intravenous 4% dextrose/0.18% sodium chloride is often cited for maintenance to provide glucose and spare protein.

### Trauma Resuscitation in Children

Trauma is the leading cause of death in children >1 year old. Fluid resuscitation aims to restore age-adjusted cardiovascular parameters.

**Initial Management**
*   **Vascular Access:** Establish IV access. (See Cannula color coding below).
*   **Initial Bolus:** Administer **10 mL/kg** of a **warmed isotonic fluid**.
*   **Reassessment:** If the capillary refill time remains >2 seconds and the child has lost mainly blood, proceed to blood transfusion.
*   **Blood Type:** Use **O rhesus-negative** blood until type-specific or cross-matched blood is available.

> [!warning] Diagram Alert
> Flowchart showing the algorithm for paediatric fluid resuscitation in trauma starting with 10mL/kg bolus

**Definition of Major Haemorrhage in Children**
Major hemorrhage is defined as:
*   Loss of 50% of Total Blood Volume in <3 hours.
*   Loss of 100% of TBV in 24 hours.
*   Loss of >20% of TBV in <1 hour.

**Management of Severe Trauma-Induced Coagulopathy**
If point-of-care testing like Thromboelastography (TEG) or ROTEM is unavailable, administer products in the following ratios:

| Blood Product | Dose |
| :--- | :--- |
| Packed Red Blood Cells | 20 mL/kg |
| [[Blood\|Fresh Frozen Plasma]] | 20 mL/kg |
| [[Platelets]] | 10 mL/kg |
| Cryoprecipitate | 5 mL/kg |

*   **Targets:** Aim for Haemoglobin >80 g/L, Platelets >75 × 10⁹/L, [[Fibrinogen]] >1.5 g/L.
*   **Tranexamic Acid (TXA):** If major hemorrhage occurred within 3 hours, give a slow bolus of **15 mg/kg** followed by an infusion of **15 mg/kg over 8 hours**.

### Vascular Access (Cannula Color Coding)

Quick identification of cannula size is crucial for rapid fluid delivery.

| Color | Gauge (G) | Flow Rate (mL/min) | Use |
| :--- | :--- | :--- | :--- |
| **Yellow** | 24G | 13 | Neonates/Infants |
| **Blue** | 22G | 31 | Children/Older infants |
| **Pink** | 20G | 60 | Older Children/Adults |
| **Green** | 18G | 90 | Trauma/Blood (Adults) |
| **Grey** | 16G | 200 | Major Trauma |
| **Orange** | 14G | 270 | Major Trauma |

### Condition-Specific Fluid Management: Pyloric Stenosis

**Congenital Hypertrophic Pyloric Stenosis (CHPS)** presents a specific metabolic challenge requiring fluid correction before surgery (Ramstedt's pyloromyotomy).

*   **Metabolic Derangement:** Hypochloremic [[Metabolic Alkalosis]] with Paradoxical Aciduria.
*   **Electrolyte Abnormalities:** Hypokalemia, Hyponatremia.
*   **Management Steps:**
    1.  **Correct Dehydration & Metabolic Abnormality:** This is the priority before surgery.
    2.  **Fluid Choice:**
        *   **Normal Saline (0.9% NaCl)** or double strength saline is used to correct volume and chloride.
        *   **Preferred Regimen:** **0.45% NaCl + Dextrose + KCl** (Potassium is added *only* when urine output and renal function are confirmed normal).
        *   Ringer's Lactate may be used but saline is often preferred for chloride replacement.
    3.  **Stomach Wash:** Using normal saline to clean stomach contents and reduce gastric oedema.

### Intraoperative Considerations

*   **Fluid Selection:** Avoid Dextrose containing fluids in neurosurgical trauma or head injuries as they can worsen [[cerebral edema]].
*   **Urine Output:** A key monitor for organ perfusion. In shock, oliguria or anuria may be present. Normalization of urine output is a sign of successful resuscitation.

### Mnemonics

**Mnemonic for Trauma Blood Volumes:**
**"80-80-100"** (Rough guide)
*   **80** mL/kg (Child)
*   **80** mL/kg (Neonate - approx 85)
*   **100** mL/kg (Infant)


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
