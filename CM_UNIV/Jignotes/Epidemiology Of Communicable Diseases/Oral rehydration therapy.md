---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 157
---

# Oral rehydration therapy

### Oral Rehydration Therapy (ORT)

**Definition & Principle**
*   **Definition:** ORT is the administration of fluid by mouth to prevent or treat the dehydration that is a consequence of diarrhea. It is widely considered one of the most important medical advances of the 20th century.
*   **Core Principle:** The physiological basis of ORT relies on the **coupled transport of sodium and glucose** in the small intestine. Even in severe diarrhea, this transport mechanism remains intact. Glucose accelerates the absorption of solute and water, effectively correcting electrolyte and water deficits.

**Composition of WHO Reduced Osmolarity ORS**
The WHO and UNICEF currently recommend a **Reduced Osmolarity ORS** formulation for all etiologies of diarrhea to avoid the possible adverse effects of hypertonicity seen with the older standard formulation.

| Component | Weight (grams/Litre) | Osmolar Concentration (mmol/Litre) |
| :--- | :--- | :--- |
| **Sodium chloride** | 2.6 | Sodium: 75 |
| **Glucose, anhydrous** | 13.5 | Chloride: 65 |
| **Potassium chloride** | 1.5 | Glucose: 75 |
| **Trisodium citrate, dihydrate** | 2.9 | Potassium: 20 |
| | | Citrate: 10 |
| **Total** | **20.5 g** | **Total Osmolarity: 245 mOsm/L** |

*Note: The previous standard ORS had a higher total osmolarity of 311 mOsm/L.*

**Mnemonic for ORS Composition:**
**S**uper **G**eniuses **P**refer **C**itrate
*   **S**odium chloride (2.6g)
*   **G**lucose (13.5g)
*   **P**otassium chloride (1.5g)
*   **C**itrate (Trisodium citrate dihydrate - 2.9g)

**Why the Shift to Reduced Osmolarity ORS?**
*   Reduces the need for unscheduled intravenous (IV) therapy by **33%**.
*   Reduces total stool output by **20%**.
*   Reduces vomiting by **30%**.

**Why Trisodium Citrate replaced Sodium Bicarbonate?**
*   It is chemically **more stable**, giving the packet a longer shelf life in hot and humid climates.
*   It directly increases the intestinal absorption of sodium and water, reducing total stool output—a critical advantage in high-output diarrheal diseases like Cholera.

**Specialized ORS Formulations**
*   **ReSoMal (Rehydration Solution for Malnourished):** Specifically tailored for children with Severe Acute Malnutrition (SAM). It contains significantly *less sodium* (45 mmol/L) to prevent heart failure, *more potassium* (40 mmol/L) to correct severe hypokalemia, and is fortified with essential minerals like Magnesium, Zinc, and Copper.
*   **Super ORS:** Modifies the standard formula by replacing glucose with complex carbohydrates (like amylase-resistant starch or rice powder) or amino acids (glycine, alanine). This promotes the colonic salvage of salts and water via short-chain fatty acids, reducing stool volume by over 25%.

> [!warning] Diagram Alert
> Flowchart detailing the clinical assessment of dehydration (No dehydration, Some dehydration, Severe dehydration) and their corresponding therapeutic actions (Plan A, Plan B, Plan C)

**Clinical Relevance: WHO Treatment Plans for Diarrheal Dehydration**

**1. Plan A (No Dehydration) – Treat at Home**
*   Give extra fluids using **Home Available Fluids (HAF)** like rice water, dal water, buttermilk, or shikanji.
*   Continue regular feeding and exclusive breastfeeding to prevent malnutrition.
*   Instruct the mother to watch for danger signs (repeated vomiting, marked thirst, blood in stool).

**2. Plan B (Some Dehydration) – Rehydrate in the Clinic**
*   Give ORS over the first 4 hours under observation.
*   **Calculation Formula:** `Weight (in kg) x 75 = Volume of ORS (in ml) required in the first 4 hours`.
*   If the child wants more ORS than calculated, give more.
*   Reassess after 4 hours: if no dehydration, shift to Plan A; if signs of severe dehydration appear, shift to Plan C.

**3. Plan C (Severe Dehydration) – Immediate IV Therapy**
*   Rapid IV infusion of **Ringer's Lactate** (or Normal Saline if RL is unavailable, though Normal Saline does not correct acidosis or replace potassium).
*   Total IV fluid dose: **100 ml/kg**.
    *   *Infants (<12 months):* Give 30 ml/kg in the first 1 hour, then 70 ml/kg in the next 5 hours.
    *   *Older children/Adults:* Give 30 ml/kg in the first 30 minutes, then 70 ml/kg in the next 2.5 hours.
*   Begin administering ORS orally (about 5 ml/kg/hour) as soon as the patient is conscious and can drink safely.

**Important Adjunct: Zinc Supplementation**
Zinc is an essential adjunct to ORT. It accelerates mucosal repair, reduces the duration and severity of the current episode, and provides protection against subsequent episodes for 2-3 months.
*   **< 6 months of age:** 10 mg/day for 14 days.
*   **> 6 months of age:** 20 mg/day for 14 days.

**Fluids to Strictly Avoid**
Do not administer commercially sweetened carbonated beverages, commercial fruit juices, or overly sweetened tea during diarrhea. These are dangerously hyperosmolar, which can pull water *into* the gut, worsening osmotic diarrhea and leading to hypernatremia.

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
