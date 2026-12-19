---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 271
---

# Persistent Diarrhoea

### Definition and Epidemiology

Persistent Diarrhoea is defined as an episode of diarrhoea that begins with an abrupt or acute onset, presumed to be of infectious etiology, and lasts for **at least 14 days**. 
*   **Contrast with Chronic Diarrhea**: While [[chronic diarrhoea]] typically has an insidious onset and is non-infectious (often due to malabsorption syndromes), persistent diarrhoea begins as an acute infection that fails to resolve.
*   **Epidemiological Burden**: It accounts for 3% to 20% of all diarrhoeal episodes in children under 5 years of age, but is responsible for a disproportionately high mortality rate, causing **36% to 54% of all diarrhoea-related deaths**. Hydration is often well-preserved, but [[Immunization during illness#Malnutrition|malnutrition]] of varying degrees is a hallmark feature.

### Etiology and Risk Factors

The condition usually stems from a protracted course of an initial gastrointestinal infection or reinfection, compounded by secondary mucosal injury. 
*   **Infectious Agents**: Enteropathogenic Escherichia coli (EPEC), [[Gram Negative Bacilli infections#Salmonella species|Salmonella species]], [[Shigella]], and [[Clostridium difficile]].
*   **Secondary Complications**: 
    *   Small intestinal bacterial overgrowth (SIBO) leading to carbohydrate malabsorption.
    *   Transient [[lactase deficiency]] resulting in secondary [[lactose intolerance]].
    *   Cow's milk protein allergy (CMPA).

### IMNCI Classification and Triage

According to the Integrated Management of Neonatal and Childhood Illness (IMNCI) guidelines, persistent diarrhoea is classified based on the presence or absence of dehydration.

| **Clinical Signs** | **Classification** | **Action / Treatment Strategy** |
| :--- | :--- | :--- |
| Diarrhoea lasting $\ge$ 14 days **WITH** signs of dehydration (Some or Severe) | **Severe Persistent Diarrhoea** (Pink Category) | Treat dehydration first (unless the child has another severe classification), then **refer urgently to hospital**. |
| Diarrhoea lasting $\ge$ 14 days **WITHOUT** signs of dehydration | **Persistent Diarrhoea** (Yellow Category) | Manage at home. Advise on special feeding, give [[Vitamin A]], Zinc supplements, and multivitamins. Follow up in 5 days. |

### Indications for Hospitalization

Not all cases of persistent diarrhoea require hospital admission. Outpatient management is preferred unless specific red-flag criteria are met. 
*Mnemonic for Hospitalization*: **M.A.I.D.S.**
*   **M** - Severe Malnutrition (e.g., [[Severe Acute Malnutrition]] / SAM)
*   **A** - **A**ge less than 4 months (and not breastfed)
*   **I** - **I**nfection (Associated systemic infections like [[pneumonia]] or sepsis)
*   **D** - **D**ehydration (Some or Severe dehydration present)
*   **S** - **S**tool contains blood ([[Acute Diarrhoeal Diseases|Dysentery]])

### Diagnostic Investigations

Routine laboratory tests are not universally required but are tailored to the child's clinical status, especially if hospitalized.
*   **Stool Routine and Microscopy**: To look for ova/cysts, specifically trophozoites of [[Entamoeba histolytica]] and [[Giardia lamblia]]. Fat globules may indicate malabsorption.
*   **Complete Blood Count** (CBC): To check for anemia or systemic infection.
*   **[[HIV  AIDS\|HIV testing]]**: Should be considered, especially if the child presents with failure to thrive or recurrent infections.

### Management Protocol

The cornerstone of managing persistent diarrhoea is nutritional rehabilitation, as mortality is largely driven by malnutrition rather than acute fluid loss.

#### 1. Dietary Management (Nutritional Therapy)
Appropriate feeding aids in the repair of the [[intestinal mucosa]] and prevents further weight loss.
*   **Breastfeeding**: Encourage the mother to breastfeed more frequently and for longer durations, day and night.
*   **Milk Modification**:
    *   If the child is taking animal milk, replace it with **fermented milk products** like yoghurt or curd, which contain less lactose and are much better tolerated.
    *   If animal milk *must* be given, limit the volume to **50 mL/kg/day** (larger amounts aggravate the diarrhoea) and mix the milk with the child's cereal instead of giving it as a standalone drink. **Do not dilute the milk**.
    *   Alternatively, replace half of the milk intake with nutrient-rich semi-solid foods.
*   **Meal Frequency**: Provide frequent, small meals—at least **6 times a day**—to maximize absorption without overwhelming the compromised gut.
*   **Dietary Additions**: Adding green banana or pectin to the diet has proven effective in reducing the severity and duration of persistent diarrhoea.

#### 2. Micronutrient Supplementation
Micronutrients are heavily depleted during prolonged diarrhoeal episodes and are vital for mucosal repair and immune function.
*   **Zinc Supplementation**: 10–20 mg per day for **14 days**.
*   **Vitamin A**: Administer a single large dose in the clinic to boost mucosal immunity.
*   **Multivitamins and Minerals**: Give daily supplements containing [[copper]], [[iron]], and [[magnesium]] for 2 weeks.

#### 3. Fluid and Electrolyte Management
*   Prevent dehydration using **Oral Rehydration Solution** (ORS) following WHO Plan A.
*   If dehydration is present, correct it with ORS (Plan B) or intravenous fluids (Plan C) before transferring the child to a hospital.

#### 4. Pharmacological Therapy
*   **Antibiotics/Antiparasitics**: **NOT routinely recommended** for persistent diarrhoea. Antimicrobial therapy (e.g., [[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]] $\pm$ [[Metronidazole]]) is only initiated if:
    1.  There is visible blood in the stool (Dysentery).
    2.  There is an associated systemic infection.
    3.  Trophozoites of *Giardia* or *Amoeba* are confirmed on stool microscopy.

> [!warning] Diagram Alert
> Algorithm for Management of Persistent Diarrhea outlining triage, nutritional steps, and hospitalization criteria

### Follow-Up Care (IMNCI Guidelines)

A mandatory follow-up visit must be scheduled after **5 days**. 
*   **Assess**: Ask if the diarrhoea has stopped and how many loose stools the child is having per day.
*   **If Diarrhoea has NOT stopped** ($\ge$ 3 loose stools/day): Do a full reassessment of the child. Identify any new problems (e.g., new-onset dehydration), provide necessary pre-referral treatment, and **refer to the hospital**.
*   **If Diarrhoea HAS stopped** (< 3 loose stools/day): Instruct the mother to transition back to the usual age-appropriate feeding recommendations. Ensure she continues the oral zinc therapy to complete the full 14-day course. 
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
