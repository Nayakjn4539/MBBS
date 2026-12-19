---
status: pending
tags: []
subject: Surgery
topic: Paediatric Surgery
up: 24
---

# Physiologic Considerations in Newborn Infants

Neonates are not simply "small adults"; they possess distinct physiologic and metabolic characteristics that significantly influence surgical management, anesthesia, and postoperative care. Understanding these differences is critical for the management of [[congenital anomalies]] and neonatal emergencies.

### 1. Thermoregulation
Neonates are extremely susceptible to heat loss and [[hypothermia]]. This is a critical factor during transport and surgery.

*   **Surface Area:** They have a large surface area to body weight ratio, facilitating rapid heat loss.
*   **Insulation:** There is a lack of subcutaneous fat for insulation.
*   **Heat Production:** Neonates rely on non-shivering thermogenesis (metabolism of [[brown fat]]), which is metabolically expensive and increases oxygen consumption.
*   **Surgical Implication:**
    *   Surgery should ideally be performed in a unit co-located with a Neonatal Intensive Care Unit (NICU) to minimize transfer distance.
    *   **Management:** Use of warmed fluids, overhead heaters, and maintaining a warm ambient temperature in the operating theatre is mandatory.

> [!warning] Diagram Alert
> Chart showing mechanisms of heat loss in neonates: Evaporation, Conduction, Convection, and Radiation

---

### 2. Fluid and Electrolyte Balance
Fluid management is challenging due to the transition from fetal to neonatal circulation and immature renal function.

#### Total Blood Volume (TBV)
Understanding TBV is essential for calculating allowable blood loss and transfusion requirements.
*   **Neonate:** Approximately **85 mL/kg**.
*   **Infant (1 month):** Rises to **100 mL/kg**.
*   **Child:** Falls to **75–80 mL/kg**.

#### Fluid Resuscitation
*   **Initial Bolus:** **10 mL/kg** of a warmed isotonic fluid is the standard for resuscitation.
*   **Major Haemorrhage Definition:**
    *   Loss of 50% of TBV in <3 hours.
    *   Loss of 100% of TBV in 24 hours.
    *   Loss of >20% of TBV in <1 hour.
*   **Transfusion:** If capillary refill is >2 seconds and blood loss is the cause, O rhesus-negative blood is used until cross-matched blood is available.
*   **Coagulopathy Management:**
    *   Packed cells: 20 mL/kg.
    *   [[Blood|Fresh Frozen Plasma]]: 20 mL/kg.
    *   Platelets: 10 mL/kg.
    *   Cryoprecipitate: 5 mL/kg.

#### Maintenance and Correction (e.g., Pyloric Stenosis)
In conditions like Infantile Hypertrophic Pyloric Stenosis, metabolic derangement (hypochloraemic, hypokalaemic alkalosis) must be corrected before surgery.
*   **Fluid:** 0.9% saline with 0.15% KCl in 5% glucose.
*   **Rate:** 6–7.5 mL/kg/hour is generally effective for maintenance and deficit correction.

---

### 3. Respiratory Physiology
*   **Oxygen Consumption:** Neonates have a high metabolic rate and oxygen demand.
*   **Ventilation:**
    *   Newborns requiring ventilation are best managed in specialized surgical units.
    *   There is a risk of tracheomalacia or respiratory compromise associated with anomalies like oesophageal atresia or [[Anantomical development of lungs#VACTERL Association|VACTERL association]].
*   **Decompression:** Neonates with bowel obstruction (e.g., duodenal atresia) require a nasogastric tube to decompress the stomach to prevent aspiration and facilitate breathing. This should be left on free drainage and aspirated regularly.

---

### 4. Metabolic Considerations
*   **Glucose Metabolism:** Neonates have low glycogen stores and high metabolic demands, making them prone to hypoglycaemia. Intraoperative glucose monitoring and supplementation are often required.
*   **Metabolic Response to Injury:**
    *   The metabolic response is graded: the more severe the injury, the greater the response.
    *   Neonates mount a significant stress response to surgery, which can lead to catabolism.
    *   **Preoperative Fasting:** Should be limited to prevent metabolic stress and dehydration.

---

### 5. Surgical Technique Implications
Due to the small size and physiological fragility of tissues, specific technical modifications are required:
*   **Tissue Handling:** Requires meticulous and gentle handling to avoid necrosis or edema.
*   **Haemostasis:** Strict haemostasis is vital due to small total blood volumes.
*   **Instrumentation:** Use of magnification (loupes) and fine sutures is standard.
*   **Intestinal Anastomosis:** Can be performed with single-layer interrupted or continuous extramucosal sutures.
*   **Wound Closure:**
    *   Absorbable sutures are preferred for layers.
    *   **Skin:** Absorbable subcuticular sutures or skin glue are preferred.
    *   **Avoid:** Skin staples and puncturing the skin with toothed forceps (can form epidermal tunnels or "blackheads").

### 6. General Assessment & Anomalies
Neonatal physiology is often complicated by the presence of congenital anomalies which affect surgical planning.

| Primary Abnormality | Incidence (per 100k births) | Physiological/Screening Implications |
| :--- | :--- | :--- |
| Oesophageal Atresia | 24 | Screen for **VACTERL** (Vertebral, Anorectal, Cardiac, TEF, Renal, Limb). |
| Duodenal Atresia | 13 | High association with **Trisomy 21** and cardiac defects. |
| Congenital Diaphragmatic Hernia | - | Causes **Lung Hypoplasia**; affects ventilation strategies. |

> **Mnemonic for VACTERL Association:**
> *   **V** - Vertebral defects
> *   **A** - Anorectal malformations
> *   **C** - Cardiac defects
> *   **T** - Tracheoesophageal fistula
> *   **E** - Esophageal atresia
> *   **R** - Renal anomalies
> *   **L** - Limb abnormalities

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
