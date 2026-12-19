---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 322
---

# Describe briefly the essential newborn care

### **Essential Newborn Care (ENC)**

The primary goal of essential newborn care is to reduce perinatal and neonatal mortality by assisting the newborn in the process of adaptation to an alien extrauterine environment. The most crucial period in a child's life is the first week, wherein the risk of death is greatest during the first 24–48 hours. 

To easily remember the core components of Essential Newborn Care, use the funny and highly relevant mnemonic: **"B-R-E-A-T-H-E"**

#### **B – Breastfeeding & Bonding**
*   **Early Initiation:** Breastfeeding must be initiated within **1 hour** of a normal vaginal delivery, and within 4 hours for a Caesarean section. 
*   **Colostrum:** The "first milk" or "immune milk" secreted in the first 3–6 days is rich in immunoglobulins (especially IgA), protein, and anti-infective factors. It must **never** be discarded.
*   **Rooming-in:** Keeping the baby's crib by the mother’s bed promotes emotional bonding and facilitates "on-demand" breastfeeding. No pre-lacteal feeds (like honey or sugar water) should be given.

#### **R – Resuscitation & Respiratory Maintenance**
*   **Clearing the Airway:** Establishing cardio-respiratory function is the absolute first priority. 
*   Secretions and mucus should be gently suctioned from the mouth first, then the nose. 
*   If natural breathing fails to establish within a minute, active resuscitation (bag and mask ventilation, intubation) must be initiated immediately.

> [!warning] Diagram Alert
> Flowchart demonstrating the steps of Neonatal Resuscitation: Assessment -> Warm & Clear airway -> Stimulate -> Bag & Mask Ventilation -> Chest Compressions

#### **E – Eye Care**
*   Before the eyes open, the lid margins should be cleaned using sterile wet swabs, wiping from the **inner canthus to the outer canthus** (using a separate swab for each eye).
*   **Prophylaxis:** Instil a drop of freshly prepared **1% Silver Nitrate** solution or apply a single application of **1% Tetracycline** eye ointment.
*   *<u>Clinical Relevance</u>:* This is paramount to prevent ***Ophthalmia Neonatorum*** (neonatal conjunctivitis), primarily caused by *Neisseria gonorrhoeae* or *Chlamydia trachomatis* contracted during passage through the birth canal, which can rapidly lead to irreversible blindness.

#### **A – APGAR Score & Anthropometry**
*   **APGAR Scoring:** Evaluated at **1 minute** and **5 minutes** after birth to assess the physical condition and need for resuscitation.

| **Sign** | **Score 0** | **Score 1** | **Score 2** |
| :--- | :--- | :--- | :--- |
| **Heart Rate** | Absent | Slow (< 100 bpm) | Over 100 bpm |
| **Respiratory Effort** | Absent | Slow, irregular | Good, crying |
| **Muscle Tone** | Flaccid | Some flexion of extremities | Active movements |
| **Reflex Response** | No response | Grimace | Cry |
| **Colour** | Blue, pale | Body pink, extremities blue | Completely pink |

*   *<u>Score Interpretation</u>:* **0–3** (Severe depression), **4–6** (Mild/Moderate depression), **7–10** (Normal/No depression).
*   **Anthropometry:** Measure birth weight within the first hour using a Salter's spring scale. The average birth weight in India is 2.8 – 3.0 kg. 

#### **T – Temperature Maintenance (The "Warm Chain")**
*   A newborn has poor thermal control and is highly prone to hypothermia, which is a major contributor to neonatal mortality. Normal body temperature is **36.5°C to 37.5°C**.
*   **Immediate Drying:** Dry the baby quickly with a clean cloth to prevent evaporative heat loss (which accounts for up to 75% of heat loss from the head). 
*   **Skin-to-Skin Contact:** Also known as *Kangaroo Mother Care (KMC)*, it acts as a natural incubator.
*   **Delayed Bathing:** Avoid bathing for the first 24 hours (preferably wait for a week or until the umbilical cord falls off) to preserve the protective vernix caseosa and maintain temperature.

#### **H – Hygiene & Handling (Cord Care)**
*   **Delayed Cord Clamping:** The cord should be cut only after it stops pulsating. This transfers approximately 10–15 ml of extra blood to the neonate, preventing infancy anaemia.
*   **The "5 Cleans" of Delivery:** Essential to prevent Neonatal Tetanus (*8th Day Disease*) and sepsis:
    1.  *Clean Hands* (of the birth attendant)
    2.  *Clean Delivery Surface*
    3.  *Clean Cord Cut* (sterile blade)
    4.  *Clean Cord Tie*
    5.  *Clean Cord Stump*
*   *<u>Clinical Relevance</u>:* Keep the cord dry. **Strictly avoid applying anything** (like cow dung, ash, or local remedies) on the cord stump, as it dries and separates by aseptic necrosis in 5–8 days.

#### **E – Essential Vaccines & Vitamin K**
*   **Vitamin K:** Administer 1 mg of Vitamin K intramuscularly immediately at birth to prevent *Haemorrhagic Disease of the Newborn*.
*   **Birth Immunizations (Zero Doses):** Administer before hospital discharge:
    *   **BCG:** 0.05 ml Intradermal (Left upper arm).
    *   **OPV (Zero Dose):** 2 drops Oral.
    *   **Hepatitis B (Birth Dose):** 0.5 ml Intramuscular (Anterolateral aspect of mid-thigh). Must be given within 24 hours to prevent vertical (perinatal) transmission. 

### **Identification of "At-Risk" Infants**
Continuous vigilance is required to identify neonates needing referral to Newborn Stabilization Units (NBSU) or Special Newborn Care Units (SNCU). High-risk criteria include:
*   **Low Birth Weight (LBW):** < 2.5 kg.
*   Prematurity (< 37 weeks gestation).
*   Failure to establish spontaneous breathing (birth asphyxia).
*   Presence of central cyanosis, hypothermia (< 35.4°C), or convulsions.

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
