---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 135
---

# A 4-year-old child presents at the Primary Health

### a) Likely Diagnosis

Based on the clinical presentation of a 2-day history of diarrhoea accompanied by lethargy and sunken eyeballs, the likely diagnosis is **Acute Diarrhoeal Disease with Severe Dehydration**. 

**Brief Epidemiological Profile of Acute Diarrhoeal Disease in Children:**
*   **Agent Factors:** The most common pathogens responsible for acute watery diarrhoea in this age group are *Rotavirus* and *Enterotoxigenic Escherichia coli* (ETEC).
*   **Transmission:** Predominantly via the faeco-oral route through contaminated water, food, or direct contact.
*   **Incubation Period:** Usually very short, ranging from a few hours to a few days.

---

### b) IMNCI Classification

According to the **Integrated Management of Neonatal and Childhood Illnesses (IMNCI)** guidelines for children aged 2 months up to 5 years, the presence of diarrhoea requires an assessment of dehydration status based on specific clinical signs. 

To classify as **SEVERE DEHYDRATION (Pink Category)**, the child must exhibit **two or more** of the following signs:
1.  **Lethargic or unconscious** *(Present in this case)*
2.  **Sunken eyes** *(Present in this case)*
3.  Not able to drink or drinking poorly
4.  Skin pinch goes back very slowly (longer than 2 seconds)

Because the 4-year-old child exhibits *lethargy* and *sunken eyeballs*, the condition strictly falls into the **Pink Category: Severe Dehydration**.

> **Mnemonic to remember IMNCI Severe Dehydration signs: SLED**
> **S**kin pinch goes back very slowly
> **L**ethargic or unconscious
> **E**yes sunken
> **D**rinking poorly / unable to drink
> *(If ≥ 2 signs are present, grab the sled and rush to the hospital!)*

---

### c) Recommended Management Approach

A child classified with Severe Dehydration requires immediate hospitalization and aggressive fluid resuscitation. Under IMNCI, this is managed using **Treatment Plan C**. 

**Step-by-Step Management (Treatment Plan C):**

**1. Intravenous (IV) Fluid Therapy:**
*   **Fluid of choice:** Ringer's Lactate. If unavailable, Normal Saline can be used. Plain glucose solutions are strictly contraindicated as they lack electrolytes.
*   **Total Volume:** 100 ml/kg body weight.
*   **Dosing Schedule (For a 4-year-old / 12 months to 5 years):**
    *   *First phase:* Give **30 ml/kg** rapidly in **30 minutes**. *(Repeat once if radial pulse is still weak/undetectable)*.
    *   *Second phase:* Give the remaining **70 ml/kg** over the next **2 ½ hours**.

> **Mnemonic for Plan C fluid distribution in >1-year-olds:** 
> **"30 in 30, 70 in Two-Fifty!"** (30 ml/kg in 30 mins, 70 ml/kg in 2.5 hours).

**2. Re-assessment & Monitoring:**
*   Re-assess the child every 1-2 hours. If the hydration status is not improving, increase the IV drip rate.
*   Re-assess comprehensively after 3 hours and reclassify the dehydration status to step down to Plan B or Plan A.

**3. Oral Rehydration Solution (ORS):**
*   As soon as the child is conscious and able to drink (usually after 1-2 hours), initiate ORS at a rate of **5 ml/kg/hour** concurrently with the IV drip. Low-osmolarity ORS (245 mOsm/L) is the formulation of choice.

**4. Zinc Supplementation:**
*   Administer Zinc tablets: **20 mg/day for 14 days**. Zinc reduces the duration and severity of the current episode and prevents future episodes for the next 2-3 months.

**5. Continued Feeding:**
*   Resume feeding as soon as the child can eat to prevent malnutrition and promote mucosal healing.

*Clinical Relevance:* Severe dehydration rapidly progresses to hypovolemic shock, metabolic acidosis, and acute renal failure. Timely initiation of Plan C is a crucial life-saving intervention in pediatric emergencies.

> [!warning] Diagram Alert
> Flowchart illustrating IMNCI classification of dehydration (No, Some, Severe) branching down to step-wise management of Treatment Plan C including IV fluid rates based on age

---

### d) National Programs Benefitting this Case

Several national health programs and initiatives in India target the prevention, management, and reduction of childhood diarrhoeal diseases:

| **Program / Initiative** | **Role & Benefit to the Case** |
| :--- | :--- |
| **Integrated Management of Neonatal & Childhood Illnesses (IMNCI)** | A core pillar of the *National Health Mission (NHM)*. It provides the exact syndromic algorithms and color-coded triage system utilized to diagnose and treat this child's illness effectively at the primary care level. |
| **Intensified Diarrhoea Control Fortnight (IDCF)** | Observed typically in July-August, this initiative focuses on achieving zero child deaths from diarrhoea by massively distributing ORS and Zinc, establishing ORS-Zinc corners, and promoting proper feeding practices. |
| **Universal Immunization Programme (UIP)** | Under *Mission Indradhanush*, the **Rotavirus Vaccine** (given at 6, 10, and 14 weeks) is provided free of cost to prevent severe diarrhoeal morbidity in young children, directly targeting one of the chief causative agents. |
| **Integrated Action Plan for Pneumonia and Diarrhoea (IAPPD)** | Launched to specifically curb the mortality associated with these two leading childhood killers by integrating preventive (vaccines, hygiene) and therapeutic (ORS, Zinc) measures. |
| **Swachh Bharat Mission & Jal Jeevan Mission** | Addresses the root environmental determinants (Agent-Host-Environment triad) by eliminating open defecation and providing safe, potable drinking water, thereby cutting the faeco-oral transmission cycle. |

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
