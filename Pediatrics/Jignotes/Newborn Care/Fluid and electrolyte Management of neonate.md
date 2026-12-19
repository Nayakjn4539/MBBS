---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 126
---

# Fluid and electrolyte Management of neonate

### **Adaptation of Body Fluids in Extrauterine Life**
The adaptation of fluid and electrolyte balance in a neonate transitioning to extrauterine life consists of three distinct phases:
1. **Diuretic Phase (First 48–72 hours):** Characterized by an efflux of fluid from the intracellular to the extracellular compartment. This leads to physiological weight loss. 
2. **Second Phase:** Characterized by reduced insensible water loss along with a fall in urine volume (1–2 mL/kg/h) and low sodium excretion. Fluid requirements actively increase during this phase.
3. **Third Phase:** Characterized by continuous weight gain with a positive net balance for [[sodium]] and water.

### **Indications for Intravenous (IV) Fluids**
Not all neonates require intravenous fluids. Enteral feeding is the preferred route if the baby is stable. intravenous fluids are strictly indicated in:
*   premature infants at less than 28 weeks of gestation.
*   Sick babies irrespective of weight or gestation (e.g., [[Respiratory distress syndrome|respiratory distress]], [[perinatal asphyxia]], feed intolerance, hemodynamic instability, [[shock]]).
*   gastrointestinal malformations precluding oral feeds (e.g., tracheoesophageal fistula, duodenal atresia).
*   Any other illness or surgical condition precluding oral feeds.

### **Daily Fluid Requirements**
The fluid requirement depends primarily on the birth weight and the postnatal age (day of life). Preterm babies have higher insensible water loss due to thin, immature skin, and therefore have higher fluid requirements. 

| Birth Weight | Day 1 | Day 2 | Day 3 | Day 4 | Day 5 | Day 6 | Day 7 and later |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **< 1500 g** | 80 mL/kg | 95 mL/kg | 110 mL/kg | 120 mL/kg | 130 mL/kg | 140 mL/kg | 150 mL/kg |
| **$\ge$ 1500 g** | 60 mL/kg | 75 mL/kg | 90 mL/kg | 105 mL/kg | 120 mL/kg | 135 mL/kg | 150 mL/kg |

*Note: For neonates < 1500 g, fluid is gradually increased by 10-15 mL/kg/day. For those $\ge$ 1500 g, it is increased by 15-20 mL/kg/day up to a maximum of 150 mL/kg/day.*

### **Choice of Intravenous Fluid**
*   **First 48 hours:** intravenous fluids should be electrolyte-free to account for the physiological diuretic phase. Use 10% dextrose (or 5% dextrose in extremely low birth weight babies < 1000 g) to maintain a glucose infusion rate of 4–6 mg/kg/min.
*   **After 48 hours:** Once adequate urine output is established, electrolytes must be added. The fluid is shifted to isoelectric solutions such as Isolyte P, 0.45% DNS, or DNS, depending heavily upon the monitored serum sodium and serum potassium levels.

### **Factors Affecting Insensible Water Loss (IWL)**
Adjustments to fluid volume must be made dynamically based on factors altering the IWL:
*   **Factors increasing IWL (require more fluids):** radiant warmer, [[phototherapy]], fever, tachypnea, and congenital abdominal wall defects.
*   **Factors decreasing IWL (require less fluids):** Use of incubator, high humidity, plastic heat shields, and appropriate clothing (frocks, caps, and socks).

> [!warning] Diagram Alert
> Flowchart illustrating the daily progression of fluid choice and volume in a sick preterm neonate from Day 1 to Day 7

### **Monitoring of Fluid and Electrolyte Status**
Monitoring should be done every 12 to 24 hours to avoid dehydration or fluid overload:
*   **[[Obesity|body weight]]:** The most accurate method of assessing fluid balance. Term neonates physiologically lose 1–3% of their birth weight daily (cumulative 7–10% in the first week). Preterm neonates lose 2–3% daily (cumulative 10–15% in the first week). Failure to lose weight may indicate excessive fluid administration, while excessive loss indicates fluid deficit.
*   **urine output:** A well-hydrated neonate passes urine at a rate of 1 to 3 mL/kg/hr.
*   **[[Deviated Nasal Septum#Clinical Examination|clinical examination]]:** 
    *   *Signs of dehydration:* Sunken anterior fontanelle, dry mucous membranes, poor skin turgor, [[tachycardia]], and delayed capillary refill time.
    *   *Signs of overhydration:* Undue weight gain, edema, and puffy eyelids.
*   **serum electrolytes:** Monitor daily, particularly checking for [[hyponatremia]] or [[hypernatremia]], and adjust the concentration of sodium and [[potassium]] in the IV fluids accordingly.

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
