---
status: pending
tags: []
subject: Obstetrics
topic: The Term Newborn Infant
up: 219
---

# Immediate Care of the Newborn

#### Initial Assessment and Categorization
The transition from intrauterine life to extrauterine life is a complex physiological process. Following birth, the neonate must be rapidly assessed to determine the need for neonatal resuscitation. Infants are typically placed into three categories based on their initial clinical presentation:
*   **Category 1 (Routine Care):** A healthy term baby who cries within seconds, has good [[muscle tone]] and activity, a heart rate > 100 bpm, and rapidly turns pink. This baby only needs to be dried, wrapped in a warm towel, and handed over to the mother.
*   **Category 2 (Observation/Assistance):** The infant requires some assistance in breathing or tactile stimulation to fully transition.
*   **Category 3 (Active Resuscitation):** The infant is limp, pale, or apneic and requires prompt active resuscitation (e.g., positive-pressure ventilation, [[chest compressions]]).

#### The Apgar Score
The [[Apgar score]] is a highly standardized clinical tool used to assess the status of the newborn at 1 minute and 5 minutes after delivery. If the 5-minute score is depressed, it must be evaluated again at 15 and 20 minutes. It serves to identify infants requiring resuscitation and to gauge the effectiveness of resuscitative measures.

| Sign | 0 Points | 1 Point | 2 Points |
| :--- | :--- | :--- | :--- |
| **Heart rate** | Absent | < 100 bpm | ≥ 100 bpm |
| **Respiratory effort** | Absent, apneic | Slow, irregular | Good, vigorous cry |
| **Muscle tone** | Flaccid | Some flexion of extremities | Active body movements |
| **Reflex irritability** | No response | Grimace | Vigorous cry, cough, or sneeze |
| **Color** | Blue, pale | Body pink, extremities blue (acrocyanosis) | Completely pink |

*Score Interpretation:*
*   **7–10:** No depression (normal healthy newborn).
*   **4–6:** Mild to moderate depression.
*   **0–3:** Severe depression (indicates [[perinatal asphyxia]] or severe compromise).

#### Airway Clearance
*   **Routine Suctioning:** Modern practice guidelines strongly recommend *against* routine intrapartum suctioning of the [[oropharynx]] and [[nasopharynx]] with a bulb syringe or mucus sucker, provided the newborn is vigorous.
*   **Indicated Suctioning:** Suctioning is reserved strictly for neonates who have obvious obstruction to spontaneous breathing, or those who require positive-pressure ventilation.
*   **Meconium Management:** If meconium-stained amniotic fluid is present and the newborn is depressed (floppy, apneic, heart rate < 100 bpm), direct [[endotracheal intubation]] and tracheal suctioning below the glottis are required to prevent [[meconium aspiration syndrome]].

#### Thermoregulation
The newborn must be rapidly dried and kept in a neutral thermal environment to minimize oxygen consumption and lower the metabolic rate. 
*   **Drying:** Immediately dry the infant thoroughly with a warm towel to prevent evaporative heat loss.
*   **Warmth:** Place the baby under a radiant warmer or utilize immediate skin-to-skin contact with the mother.
*   **Normal Temperatures:** The normal [[skin temperature]] in the neonate is maintained at 36.0–36.5°C (96.8–97.7°F), while the normal core (rectal temperature) is 36.5–37.5°C (97.7–99.5°F).

#### Umbilical Cord Care and Clamping
*   **Timing of Clamping:**
    *   **Delayed Cord Clamping:** Delaying clamping for 1 to 3 minutes allows the transfer of approximately 80–100 mL of blood from the placenta to the neonate. This physiologically boosts fetal iron stores and reduces the risk of neonatal anemia. 
    *   **Early Cord Clamping:** The umbilical cord is clamped immediately after birth in specific high-risk scenarios:
        *   Preterm birth or intrauterine growth restriction (to prevent hypervolemia and cardiac overload).
        *   Rh isoimmunization (to prevent excessive transfer of maternal antibodies to the baby).
        *   Birth asphyxia (to allow prompt transfer to the resuscitation warmer).
        *   Maternal [[HIV  AIDS|HIV infection]] (to minimize vertical transmission risk).
        *   Infants of a diabetic mother (due to the inherent risk of [[polycythemia]]).
*   **Site and Method:** The cord is typically clamped 5–6 cm from the fetal abdomen using a sterile plastic cord clamp or ligatures, then cut between two clamps.
*   **Cord Stump Care:** The stump is kept exposed to air to promote drying and early detachment. Topical antiseptics like triple dye or neosporin powder may be applied to reduce bacterial colonization, though dry cord care is widely recommended.

#### Routine Medications and Prophylaxis
*   **Vitamin K Administration:** A single intramuscular injection of 0.5 to 1 mg of [[Vitamin K]] is administered within 6 hours of birth to prevent Vitamin K deficient bleeding (historically known as hemorrhagic disease of the newborn).
*   **Eye Care:** Prophylaxis against [[ophthalmia neonatorum]] (neonatal conjunctivitis caused by [[Neisseria gonorrhoeae]] or [[Chlamydia trachomatis]]). The eyes are gently cleaned with sterile cotton wool soaked in normal saline. Depending on local protocols, prophylactic agents such as povidone-iodine, erythromycin ointment, or tetracycline ointment may be applied.
*   **Vaccination:** The first dose of the [[Hepatitis B vaccine]] is routinely administered shortly after birth. In endemic regions, the [[BCG vaccine]] and [[Poliomyelitis|Oral Polio Vaccine]] are also administered before hospital discharge.

#### Breastfeeding and Maternal-Infant Bonding
*   **Early Initiation:** Breastfeeding should ideally begin within the first hour of delivery.
*   **Skin-to-Skin Contact:** Placing the naked baby directly on the mother's bare chest fosters bonding, stabilizes the infant's temperature, regulates the heart rate, and promotes successful early [[Physiology of Lactation|lactation]].
*   The first breast milk, [[colostrum]], is highly nutritious and rich in [[immunoglobulins]] (especially Secretory [[IgA]]), offering the newborn vital protection against early enteric infections.

#### General Physical Examination and Monitoring
*   **Anthropometry:** The infant’s weight, fronto-occipital circumference (FOC), and length are measured and recorded to classify the neonate as average for gestational age (AGA), small for gestational age (SGA), or large for gestational age (LGA).
*   **Skin Color Assessment:** Central [[Cyanosis in newborn|cyanosis]] (bluish skin, lips, and tongue indicating hypoxia) must be actively differentiated from peripheral cyanosis (acrocyanosis), which is a normal, transient vasomotor response in the first few hours of life.
*   **Elimination Tracking:** The infant is monitored for the passage of meconium and urine, which usually occurs within the first 24 to 48 hours, confirming gastrointestinal and renal patency. 

> [!warning] Diagram Alert
> Flowchart illustrating the sequential steps of immediate newborn care from airway management and Apgar scoring, to cord clamping, medication prophylaxis, and early initiation of breastfeeding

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
