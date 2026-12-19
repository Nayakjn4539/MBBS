---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 332
---

# Guidelines for assessing dehydration and for oral rehydration

### **Guidelines for Assessing Dehydration**

Assessment of dehydration is the critical first step in managing acute diarrhoeal diseases. It determines the degree of fluid loss and dictates the choice of treatment plan. The assessment relies on the "Look, Feel, Decide" approach.

> [!warning] Diagram Alert
> Flowchart depicting the algorithmic "Look, Feel, Decide" approach for assessing dehydration in a child

**Table: "Look, Feel, Decide" Chart for Assessment of Dehydration**

| Feature | No Dehydration (Plan A) | Some Dehydration (Plan B) | Severe Dehydration (Plan C) |
| :--- | :--- | :--- | :--- |
| **LOOK: General Condition** | Well, alert | Restless, irritable | Lethargic or unconscious; floppy |
| **LOOK: Eyes** | Normal | Sunken | Very sunken and dry |
| **LOOK: Tears** | Present | Absent | Absent |
| **LOOK: Mouth and Tongue** | Moist | Dry | Very dry |
| **LOOK: Thirst** | Drinks normally, not thirsty | Thirsty, drinks eagerly | Drinks poorly or is not able to drink |
| **FEEL: Skin Pinch (Turgor)** | Goes back quickly | Goes back slowly | Goes back very slowly (> 2 seconds) |
| **DECIDE** | If the patient has no signs of dehydration | If the patient has **two or more** signs from this column | If the patient has **two or more** signs from this column |

**💡 Funny & Useful Mnemonic for Severe Dehydration!**
Remember the word **S L O P S** (Because diarrhoea is essentially watery slops!):
*   **S**unken eyes 
*   **L**ethargic / unconscious
*   **O**ral intake is poor (unable to drink)
*   **P**inch skin goes back *very* slowly
*   **S**evere dehydration confirmed! 

---

### **Oral Rehydration Therapy (ORT) & ORS Composition**

**Oral Rehydration Therapy (ORT)** is the administration of fluid by mouth to prevent or treat the dehydration caused by diarrhoea. 

**New WHO Reduced Osmolarity ORS Formulation**
The standard formulation focuses on reducing osmolarity to avoid adverse effects of hypertonicity on net fluid absorption.

| Ingredient | Grams / Litre | Electrolyte/Component | mmol / Litre |
| :--- | :--- | :--- | :--- |
| **Sodium chloride** | 2.6 | Sodium | 75 |
| **Glucose, anhydrous** | 13.5 | Chloride | 65 |
| **Potassium chloride** | 1.5 | Glucose, anhydrous | 75 |
| **Trisodium citrate, dihydrate** | 2.9 | Potassium | 20 |
| | | Citrate | 10 |
| **Total Weight** | **20.5 g** | **Total Osmolarity** | **245 mOsm/L** |

*Note: Trisodium citrate makes the ORS more stable and directly increases intestinal absorption of sodium and water, reducing stool output.*

**🩺 Clinical Relevance:**
Why switch to *Reduced Osmolarity ORS*? The 245 mOsm/L solution significantly improves efficacy by reducing the need for unscheduled IV therapy by 33%, decreasing stool volume by 20%, and lowering the incidence of vomiting by 30%.

---

### **Management Guidelines: Treatment Plans A, B, and C**

Based on the assessment, patients are triaged into one of three treatment plans.

#### **1. Treatment Plan A: No Dehydration (Home Management)**
Aim: *Prevention* of dehydration in early diarrhoea. Counsel the mother on the **4 Rules of Home Treatment**:
1.  **Give extra fluids:** Give more fluids than usual (ORS, soup, rice water, buttermilk, clean water) after each loose stool.
    *   *Up to 2 years:* 50 - 100 ml after each loose stool.
    *   *2 to 10 years:* 100 - 200 ml after each loose stool.
    *   *Older children/adults:* As much as desired.
2.  **Give Zinc supplements:** Reduces duration and severity of the episode, and lowers incidence of diarrhoea over the next 2-3 months.
    *   *2 months to 6 months:* 10 mg (1/2 tablet) daily for 14 days.
    *   *> 6 months:* 20 mg (1 tablet) daily for 14 days.
3.  **Continue feeding:** *Never withhold food!* Continue exclusive breastfeeding if <6 months. Offer nutrient-rich, easily digestible food (mashed banana, cereal) 6 times a day to prevent malnutrition.
4.  **When to return:** Advise returning immediately if the child develops many watery stools, repeated vomiting, marked thirst, poor eating/drinking, fever, or blood in stool.

#### **2. Treatment Plan B: Some Dehydration (Clinic Management)**
Aim: *Correction* of water and electrolyte deficits over 4 hours in the clinic.
*   **Dose Calculation:** The approximate amount of ORS required (in ml) = **Weight (kg) × 75 ml**.
*   **Administration:** Show the mother how to give frequent small sips from a cup. If the child vomits, wait 10 minutes, then continue more slowly (e.g., a spoonful every 2-3 minutes).
*   **Reassessment:** Reassess the child after 4 hours using the "Look, Feel, Decide" chart. 
    *   If no signs of dehydration remain -> Shift to Plan A.
    *   If some dehydration persists -> Repeat Plan B and start offering food/milk.
    *   If severe dehydration appears -> Shift to Plan C.

#### **3. Treatment Plan C: Severe Dehydration (Urgent IV Therapy)**
Aim: Rapid fluid replacement via Intravenous (IV) infusion for patients in shock or unable to drink.
*   **Fluid of Choice:** Ringer's Lactate (Hartmann's solution). If unavailable, Normal Saline (0.9% NaCl) may be used, though it does not correct acidosis or replace potassium losses. *Avoid plain glucose solutions!*.
*   **Dosage & Administration:** Give **100 ml/kg** divided as follows:
    *   **Infants (< 12 months):** First give 30 ml/kg in **1 hour**, then give 70 ml/kg in **5 hours**.
    *   **Older children/Adults (12 months to 5 years+):** First give 30 ml/kg in **30 minutes**, then give 70 ml/kg in **2½ hours**.
*   **Monitoring:** Reassess the patient every 1-2 hours. If the radial pulse is still weak, repeat the first bolus. If hydration is not improving, increase the IV drip rate.
*   **Transition to ORS:** Give ORS (5 ml/kg/hour) as soon as the patient is conscious and can drink—usually after 3-4 hours in infants and 1-2 hours in older patients. Reassess after 6 hours (infants) or 3 hours (older patients) to classify and choose ongoing Plan A, B, or C.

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
