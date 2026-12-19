---
status: pending
tags: []
subject: Obstetrics
topic: The Term Newborn Infant
up: 225
---

# Examination of the Newborn

### Initial Assessment and Biometry
A routine examination of the neonate consists of proper history taking and the documentation of birth weight, infant length, and head circumference or fronto-occipital circumference (FOC). This assessment is followed by a systematic head-to-toe examination of all organs and body systems. 

Based on these biometry parameters, the newborn is classified into one of the following categories:

| **Classification** | **Description** |
|---|---|
| **AGA** | Average for gestational age. |
| **SGA** | Small for gestational age. |
| **LGA** | Large for gestational age. |

### Vital Signs and General Examination
**Temperature Management** 
The newborn must be maintained under a neutral thermal condition, which is defined as the external temperature range where the infant's metabolic rate and oxygen consumption are kept at an absolute minimum.
* Normal skin temperature: 36.0–36.5°C (96.8–97.7°F).
* Normal core (rectal) temperature: 36.5–37.5°C (97.7–99.5°F).
* Axillary temperature may be 0.5–1.0°C lower than the core temperature.

**Skin Color**
Observing skin color is the single most important parameter for assessing the cardiorespiratory function of the newborn.

| **Skin Color Finding** | **Description** | **Possible Causes** |
|---|---|---|
| **Pallor** | Pale or blanched skin | [[Definition and Classification of Anemia\|Anemia]], birth asphyxia, or [[shock]]. |
| **Central Cyanosis** | Bluish discoloration of the skin, including the tongue and lips | Low oxygen saturation due to [[congenital heart disease]] or lung disease. |
| **Peripheral Cyanosis** | Bluish skin with distinctly pink lips and tongue | Administration of drugs such as nitrates or nitrites. |

### Systematic Head-to-Toe Examination

#### Cardiovascular System
* **Palpation:** Assess the cardiac position and check the precordium for the presence of a thrill or heave.
* **Auscultation:** Listen for added sounds and carefully assess for cardiac murmurs.
* **Pulses:** Palpate the brachial pulses and femoral pulses. A radial-femoral pulse delay is highly suggestive of aortic coarctation.

#### Respiratory System
* Evaluate the respiratory rate, pattern, and depth.
* Look for signs of respiratory distress, such as intercostal retraction, stridor, or grunting.
* Auscultate the lung fields to detect any added respiratory sounds.

#### Abdomen and Gastrointestinal Tract
* **Inspection:** Look for abdominal distension or a scaphoid abdomen, which is highly suggestive of a [[diaphragmatic hernia]]. Check the umbilical stump for signs of infection or the presence of a hernia.
* **Palpation:** Gently palpate for organomegaly, masses, or herniae. Note that both the liver and spleen are normally palpable in a healthy newborn.
* **Anus and Rectum:** The anal opening must be checked to rule out an imperforate anus and to verify its normal anatomical position. The passage of meconium should normally occur within the first 48 hours of life.

#### Extremities, Spine, and Joints
* Examine the limbs and digits for anomalies such as syndactyly (fusion of digits) and polydactyly (extra digits).
* Inspect the palms for a simian crease, which may be indicative of [[Down syndrome]].
* Check the feet for structural deformities like talipes equinovarus (clubfoot).
* Assess the hips for [[hip dislocation]] using the Ortolani maneuver and Barlow maneuver.
> [!warning] Diagram Alert
> step-by-step demonstration of the Ortolani and Barlow maneuvers for screening developmental dysplasia of the hip

#### Nervous System
* Neurological development in the newborn is highly dependent on the infant's gestational age.
* Examine the newborn for any irritability, abnormal [[muscle tone]], and check for intact cranial and peripheral nerves.
* Look for signs of birth injuries like Erb's paralysis.
* Assess primary neonatal reflexes, such as the Moro reflex, which should be strongly present at birth.

### Newborn Screening
* **Newborn metabolic screening:** This is conducted shortly after birth to systematically screen infants for various treatable metabolic conditions.
* **Hearing screening:** Universal screening is crucial because hearing loss is one of the most common [[congenital anomalies]], occurring in approximately 2 to 4 infants per 1000 births.

### Mnemonic for Newborn Examination
To easily remember the systematic components of the newborn examination, use the mnemonic **VIGOROUS HEAD TO TOE**:
* **V**itals (Temperature, ensuring a neutral thermal condition).
* **I**nspection of Skin (Check for pallor, central, or peripheral cyanosis).
* **G**rowth parameters (Record birth weight, FOC, and length).
* **O**rgans of abdomen (Palpate liver, spleen; check umbilical stump).
* **R**espiratory effort (Look for grunting, retractions, and assess rate).
* **O**rthopedics (Ortolani/Barlow maneuvers, syndactyly, polydactyly).
* **U**rinary/Rectal (Rule out imperforate anus, check meconium passage).
* **S**ounds of the heart (Listen for murmurs, check for radial-femoral delay).
* **HEAD** (Examine for cranial and peripheral nerve injuries like Erb's palsy).
* **TO**ne & Reflexes (Assess Moro reflex, overall muscle tone, and irritability).
* **TOE**s and Fingers (Check for talipes equinovarus, simian crease).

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
