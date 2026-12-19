---
status: pending
tags: []
subject: Surgery
topic: Skin, Plastic And Reconstructive Surgery
up: 70
---

# Burns - Fluid resuscitation

Based on the provided medical sources, here are the detailed notes on Fluid Resuscitation in Burns.

### **Burns - Fluid Resuscitation**

Fluid resuscitation is a critical component of the early management of burn injuries, primarily aimed at preventing and treating **burn shock** (a form of [[hypovolemic shock]]). The physiological response to severe burns involves a massive shift of fluid from the intravascular space to the interstitium, necessitating aggressive fluid replacement.

#### **1. Initial Assessment**
Before calculating fluid requirements, an accurate assessment of the burn size is essential.
*   **Extent of Burns:** The Total Body Surface Area (TBSA) involved is estimated using the **Rule of Nines**.
    *   **Head:** 9%
    *   **Each Upper Limb:** 9%
    *   **Anterior Torso:** 18% (Chest 9% + Abdomen 9%)
    *   **Posterior Torso and Buttocks:** 18%
    *   **Each Lower Limb:** 18%
    *   **Genitalia:** 1%
*   **Limitations:** The Rule of Nines tends to overestimate burn size in some cases and requires modification for obese patients (where torso/leg surface area proportion increases) and children under 10 years of age (where the head represents a larger proportion).

#### **2. Indications for Fluid Resuscitation**
Fluid resuscitation is generally indicated for patients meeting specific referral or severity criteria:
*   Partial thickness burns involving **>10% TBSA**.
*   Full-thickness (3rd degree) burns.
*   Burns involving critical areas (face, hands, genitalia).
*   Electrical or chemical burns.
*   Inhalation injury.

#### **3. Choice of Fluid**
*   **Crystalloids:** Isotonic fluids are the mainstay of initial resuscitation.
    *   **Ringer's Lactate** or Hartmann's solution is typically preferred as it closely mimics physiological electrolytes and buffers metabolic acidosis.,
    *   **Warm Fluids:** Fluids should be warmed to prevent [[hypothermia]], which is part of the "lethal triad" in trauma (hypothermia, acidosis, coagulopathy).,,
*   **Avoid:** Initial use of dextrose-containing fluids is often avoided to prevent hyperglycemia and worsening cerebral edema, although specific maintenance protocols may vary.,

#### **4. Calculation of Fluid Requirements**
The volume of fluid required is calculated based on the patient's weight and the percentage of TBSA burned.
*   **Parkland Formula:** This is the most widely used formula for calculating fluid needs in the first 24 hours post-burn.
    *   The total calculated volume is typically divided:
        *   **First 50%:** Given in the first 8 hours from the **time of injury** (not time of arrival).
        *   **Remaining 50%:** Given over the subsequent 16 hours.
*   **Monitoring:** The formula provides a starting point; infusion rates must be titrated based on physiological response, primarily urine output.

#### **5. Monitoring and Endpoints**
Effective resuscitation requires continuous monitoring to ensure adequate tissue perfusion without causing fluid overload.
*   **Urine Output (UO):** The most reliable clinical indicator of adequate resuscitation.
    *   **Target:** Maintain UO at **0.5–1 mL/kg/hr** in adults and **1–2 mL/kg/hr** in children.,
*   **Vital Signs:** Monitor Heart Rate (HR), Blood Pressure (BP), and Mean Arterial Pressure (MAP). Tachycardia and hypotension are signs of ongoing shock.,
*   **Acid-Base Balance:** Monitor for metabolic acidosis and lactate levels, which indicate tissue hypoperfusion.,
*   **Central Venous Pressure (CVP):** May be monitored in severe cases or those with comorbidities to assess volume status.

#### **6. Complications and Special Considerations**
*   **[[Compartment Syndrome]]:**
    *   Massive fluid resuscitation can lead to increased tissue pressure, particularly in circumferential burns of the limbs or chest.
    *   **Clinical Features:** Severe pain on passive extension, loss of distal pulses (late sign), and tenseness of the limb.,
    *   **Management:** **[[Burns - treatment#Escharotomy|Escharotomy]]** is performed to release the pressure. Incisions are made through the eschar (burnt skin) down to the deep fascia to allow expansion. If muscle compartments are involved, a **Fasciotomy** may be required.,
*   **Abdominal Compartment Syndrome:** Large volume resuscitation can increase intra-abdominal pressure, compromising renal and respiratory function. Monitor intra-abdominal pressure (IAP).
*   **Inhalation Injury:** Patients with airway burns often require significantly more fluid than calculated by standard formulas due to systemic inflammation.
*   **Electrical Burns:** These patients are at risk of Myoglobinuria and renal failure (Acute Tubular Necrosis). They require higher fluid volumes to maintain higher urine output and flush out myoglobin.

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
