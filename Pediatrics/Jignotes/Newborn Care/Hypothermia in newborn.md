---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 118
---

# Hypothermia in Newborn

[[Hypothermia]] in a newborn is defined as an axillary temperature less than 36.5°C. The normal axillary temperature in neonates ranges from 36.5°C to 37.5°C, while the normal rectal temperature is 36.5°C to 37.0°C. Maintaining a thermoneutral environment is crucial, as it permits the infant to maintain a normal core temperature with minimum oxygen consumption and caloric expenditure.

### Grading of Neonatal Hypothermia

| Grade | Temperature Range | Clinical Presentation |
| --- | --- | --- |
| **Mild hypothermia (Cold stress)** | 36.0°C – 36.4°C | Cold extremities, warm body |
| **Moderate hypothermia** | 32.0°C – 35.9°C | Cold body |
| **Severe hypothermia** | < 32.0°C | Lethargy, cold body |

### Mechanisms of Heat Loss
Newborns lose heat to their surroundings through four primary physical mechanisms:
*   **Evaporation:** Heat loss due to the vaporization of [[amniotic fluid]] or moisture from the skin. It is prevented by immediately drying the newborn at birth.
*   **Radiation:** Heat loss to cooler solid objects in the vicinity that are not in direct contact with the baby, such as cold walls or windows.
*   **Convection:** Heat loss to a draught of cold air flowing over the baby's body.
*   **Conduction:** Heat loss through direct physical contact with a cold surface (e.g., a cold weighing scale or unheated mattress).

### Why Newborns are Prone to Hypothermia
*   Large surface area to body weight ratio, especially the head, which contributes significantly to heat loss.
*   Limited heat generating mechanisms, including a reduced ability to shiver.
*   Reduced subcutaneous fat resulting in poor thermal insulation.
*   Vulnerability to environmental exposure and immature thermoregulatory center.

### Thermogenesis in Newborns
*   **Nonshivering thermogenesis:** This is the most important mechanism of heat production in newborns.
*   It occurs primarily in the [[brown fat]], which is highly vascular and possesses rich sympathetic innervation. 
*   Brown fat is laid down during the third trimester of pregnancy and is localized in the nape of the neck, axilla, interscapular region, groin, and around the kidneys and adrenals.
*   Cold stress stimulates the release of [[norepinephrine]], which uncouples beta-oxidation in brown fat, rapidly generating heat.
*   Preterm neonates and small for gestational age (SGA) babies have minimal brown fat stores, making them highly susceptible to severe hypothermia.
*   Other minor mechanisms include crying and increased limb movements.

### Clinical Features
*   **Mild (Cold Stress):** The baby may be uncomfortable, restless, and cry. Examination reveals acrocyanosis (bluish extremities), cold feet, and poor feeding, while the trunk remains warm.
*   **Moderate:** The baby becomes sluggish, inactive, and exhibits poor suckling and a weak cry. The entire body feels cold to the touch.
*   **Severe:** Presents with lethargy, coma, slow shallow irregular breathing, and bradycardia. The face and extremities may appear bright red, and the skin may develop sclerema (tight, hardened skin). Severe hypothermia is frequently complicated by [[Hypoglycemia in neonate|hypoglycemia]], [[metabolic acidosis]], generalized internal bleeding, [[shock]], and [[Respiratory distress syndrome\|respiratory distress]].

### Pathophysiological Consequences of Cold Stress

> [!warning] Diagram Alert
> Flowchart detailing the pathophysiological cascade of hypothermia, showing catecholamine release causing pulmonary/peripheral vasoconstriction and increased metabolic rate, leading to hypoglycemia, hypoxia, and metabolic acidosis

*   Hypothermia induces pulmonary and peripheral vasoconstriction, leading to an increased oxygen requirement, hypoxemia, and anaerobic metabolism, which culminates in metabolic acidosis.
*   The increased metabolic rate rapidly depletes glycogen stores, leading to severe hypoglycemia.
*   The uncoupling of beta-oxidation in brown fat releases free fatty acids, which displace bilirubin from albumin, increasing the risk of [[Hereditary Hyperbillirubinemia|hyperbilirubinemia]] and kernicterus.
*   Reduced surfactant production occurs, which precipitates or worsens respiratory distress.

### Prevention: The Warm Chain
The "warm chain" is a set of ten interlinked procedures designed to minimize heat loss in newborns:
1.  **Warm delivery room:** Ensure the room temperature is at least 25°C and free from air draughts.
2.  **Warm resuscitation:** Provide resuscitation under a pre-heated radiant warmer.
3.  **Immediate drying:** Dry the baby immediately and discard the wet linen.
4.  **Skin-to-skin contact:** Place the baby on the mother's bare abdomen/chest.
5.  **Breastfeeding:** Initiate early and exclusive breastfeeding.
6.  **Bathing and weighing postponed:** Delay bathing until the umbilical cord falls off or the baby attains a weight of 2.5 kg.
7.  **Appropriate clothing and bedding:** Dress the baby in multiple layers of warm, light clothes, including a cap and socks.
8.  **Mother and baby together:** Practice rooming-in to maintain warmth and promote feeding.
9.  **Warm transportation:** Ensure transport using [[Kangaroo Mother Care]] or a transport incubator (transportation is considered the weakest link in the warm chain).
10. **Training and awareness:** Educate healthcare providers and family members on thermal protection.

### Management

**Mild Hypothermia / Cold Stress**
*   Remove the neonate from the source of cold stress (e.g., wet clothes, cold environment).
*   Initiate Kangaroo Mother Care (skin-to-skin contact) with the mother.
*   Keep the room draught-free and ensure the baby is covered with warm clothing, including a cap and socks.
*   Encourage frequent breastfeeding to provide necessary caloric energy and prevent hypoglycemia.
*   Monitor temperature, capillary refill time (CRT), breathing, and blood sugar closely.

**Moderate to Severe Hypothermia**
*   This is a medical emergency. Remove any cold or wet clothing.
*   Place the baby in a preheated incubator or under a radiant warmer equipped with a servo-control skin probe.
*   **Rewarming:** Rapid rewarming is indicated up to 34°C, followed by slow rewarming (increase core temp by 0.5°C per hour) to prevent disequilibrium and hypotension.
*   Monitor core temperature, SpO2, heart rate, CRT, and blood sugar frequently.
*   **Fluids and Glucose:** Administer an intravenous dextrose infusion (10% D at 5 mL/kg) if the baby is hypoglycemic or severely hypothermic. 
*   **Cardiovascular support:** If the baby is in shock, administer a fluid bolus of 10 mL/kg of Normal Saline or Ringer's Lactate over 5–10 minutes.
*   Provide warm, humidified oxygen for hypoxia.
*   Administer [[Vitamin K]] (1 mg IM/IV) to prevent coagulation defects and bleeding.
*   **Infection control:** Severe hypothermia is strongly associated with [[neonatal sepsis]]. Draw blood cultures and commence empiric intravenous antibiotics immediately.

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
