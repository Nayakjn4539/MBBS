---
status: pending
tags: []
subject: Obstetrics
topic: The Term Newborn Infant
up: 218
---

# Physical features of the Newborn

### Physical Features and Anthropometry of the Term Newborn Infant

#### 1. Anthropometric Measurements
*   **Birth Weight**: The average weight of a term fetus varies geographically, but in India, it generally ranges from **2.5 to 3.5 kg**. Based on the combination of weight, fronto-occipital circumference (FOC), and length, the newborn is classified into one of three categories:
    *   **Average for gestational age (AGA)**
    *   **Small for gestational age (SGA)**
    *   **Large for gestational age (LGA)**
*   **Length and Head Circumference**: Both the overall length and the fronto-occipital circumference must be carefully measured and systematically documented for every infant during the initial examination.

#### 2. Temperature Regulation
A newborn must be maintained in a **neutral thermal condition**, which is defined as the external temperature range where the infant's metabolic rate and oxygen consumption are kept at an absolute minimum.
*   **Normal [[Skin temperature]]**: 36.0–36.5°C (96.8–97.7°F).
*   **Normal [[Core temperature]]** (Rectal): 36.5–37.5°C (97.7–99.5°F).
*   **Axillary temperature**: Typically 0.5–1.0°C lower than the core temperature.

#### 3. Integumentary System and Skin Color
Assessing the skin color is critical, as it serves as the single most important parameter of the newborn's cardiorespiratory function. 
*   **Pink**: Represents a normal, well-oxygenated infant transitioning well to extrauterine life.
*   **Pallor**: Pale skin may be a direct indicator of neonatal anemia, birth asphyxia, or fetal shock.
*   **Cyanosis**: 
    *   *Central cyanosis*: Bluish discoloration of the skin, including the tongue and lips. It is caused by low oxygen saturation and strongly suggests underlying [[congenital heart disease]] or lung disease.
    *   *Peripheral cyanosis*: Bluish skin on the extremities but with pink lips and tongue. This may be a normal transition phase or due to the maternal use of drugs like nitrates or nitrites.
*   **Vernix Caseosa**: A protective, cheesy white substance that normally covers the fetal skin. Its complete absence, along with excessively wrinkled and peeling skin, is a classic feature of a postmature baby.

> [!warning] Diagram Alert
> Flowchart illustrating the rapid assessment of newborn skin color and its clinical implications for cardiorespiratory resuscitation

### Systemic Examination of the Newborn

#### 1. [[Omega-3 Fatty Acid#Cardiovascular System|Cardiovascular System]]
*   **Palpation**: Check for normal cardiac position, and feel for any cardiac thrill or parasternal heave.
*   **Auscultation**: Listen closely for normal heart sounds, added sounds, or cardiac murmurs.
*   **Pulses**: Evaluate for a radial-femoral delay, which is a highly suggestive clinical sign of aortic coarctation.

#### 2. [[Examination of the Newborn#Respiratory System|Respiratory System]]
*   **Observation**: Note the respiratory rate, pattern, and depth of breathing.
*   **Signs of Distress**: Look for abnormal signs such as intercostal retraction, [[stridor]], or expiratory grunting.
*   **Auscultation**: Assess the lung fields for equality of breath sounds and any added pathological sounds.

#### 3. Gastrointestinal System and Abdomen
*   **Inspection**: Observe for abdominal distension or a **scaphoid abdomen**. A scaphoid (sunken) abdomen is a classic sign suggestive of a [[diaphragmatic hernia]].
*   **Umbilical stump**: Inspect for signs of early infection or an umbilical hernia.
*   **Palpation**: The liver and [[spleen]] are normally palpable in a healthy newborn. Gentle palpation should also be done to rule out any abnormal abdominal masses.

### Immediate Assessment: The [[Apgar Score]]
The physical condition and cardiorespiratory adaptation of the newborn are standardized using the Apgar scoring system, formulated by Dr. Virginia Apgar. It evaluates the status of oxygenation at 1 minute, 5 minutes, and 15 minutes if significantly depressed.

**Mnemonic to remember the Apgar parameters:** **APGAR**
*   **A** - Appearance (Color)
*   **P** - Pulse (Heart rate)
*   **G** - Grimace (Reflex irritability)
*   **A** - Activity (Muscle tone)
*   **R** - Respiratory effort

| Sign | 0 Points | 1 Point | 2 Points |
| :--- | :--- | :--- | :--- |
| **Heart rate** | Absent | Slow (below 100 bpm) | Over 100 bpm |
| **Respiratory effort** | Apneic | Slow, irregular | Good, crying |
| **[[Muscle tone]]** | Flaccid | Flexion of extremities | Active body movements |
| **Reflex irritability** | No response | Grimace | Cough or sneeze |
| **Color** | Blue, pale | Body pink, extremities blue | Completely pink |

*(Data derived from Apgar Scoring Table)*

**Interpretation of the Total Score (Out of 10):**
*   **7–10**: No depression. The infant is pink, breathing regularly, and has a heart rate > 100 bpm. Needs only routine care (drying, warmth, airway clearance).
*   **4–6**: Mild depression. The infant requires some assistance in breathing.
*   **0–3**: Severe depression. The infant is critically compromised and requires prompt, active neonatal resuscitation.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
