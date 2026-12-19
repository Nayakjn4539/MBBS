---
status: pending
tags: []
subject: Obstetrics
topic: Normal Puerperium
up: 93
---

# Management of Normal Puerperium

### Core Principles of Management
The primary objectives in the management of normal puerperium include:
*   To restore the general health of the mother.
*   To prevent puerperal infection.
*   To ensure proper care of the breasts and actively promote breastfeeding.
*   To motivate and educate the mother regarding [[Human Immunodeficiency Virus#Contraception|contraception]].

### Immediate Postpartum Attention
Care immediately following delivery is a continuation of the [[Stages of Labor#Fourth Stage of Labor|fourth stage of labor]].
*   **Observation**: The patient must be closely observed for any signs of [[postpartum hemorrhage]] and hemodynamic instability.
*   **Nourishment**: The mother may be given a drink of her choice or something to eat if she is hungry.
*   **Psychological Support**: Emotional support is absolutely essential. While the initial feeling is usually happiness and relief, support becomes critical if the mother experiences postpartum blues, or stress due to a newborn's prematurity, neonatal illness, or congenital malformation.

### Clinical Monitoring and Charting
A dedicated progress chart must be maintained to record important clinical events during the puerperium.
> [!warning] Diagram Alert
> A composite progress chart documenting temperature, pulse, respiration, uterine height, and lochia character during the puerperium

*   **Vital Signs**: Record pulse, respiratory rate, and temperature every 6 hours (or at least twice daily) to screen for [[puerperal pyrexia]] and [[tachycardia]].
*   **Uterine Involution**: Measure the height of the uterine fundus above the symphysis pubis once daily at a fixed time. 
    *   *Pre-requisite*: Ensure prior evacuation of the [[urinary bladder]] and preferably the bowel before measurement.
*   **[[Lochia]]**: Note the character, color, amount, and odor of the lochial discharge.
*   **Elimination**: Keep a strict record of urination and bowel movements.

### Prevention of Infection (Postpartum Prophylaxis)
*   **Aseptic Precautions**: Maintain strict hygiene for at least one week following delivery until the open wounds in the [[uterus]], [[perineum]], and [[vagina]] are fully healed.
*   **Perineal Care**: Use sterilized sanitary pads and ensure routine cleaning of the perineum with soap and water.
*   **Isolation protocols**: Restrict the number of visitors. Any infected mothers and babies should be nursed in an isolated room to prevent nosocomial spread.

### Diet and Ambulation
*   **Nutrition**: Advise a normal, well-balanced diet. An extra 500 kcal per day is recommended to meet the metabolic demands of [[Physiology of Lactation|lactation]].
*   **Early Ambulation**: The mother should be ambulated early. Gentle movements in bed are allowed early on to prevent [[venous thromboembolism]] and promote recovery.
*   **Discharge**: In uncomplicated cases, the patient can be safely discharged after 48 hours of a normal vaginal delivery.

### Postpartum Exercises
Early initiation of [[Management of Normal Puerperium#Postpartum Exercises|postpartum exercises]] is highly beneficial. 
*   **Objectives**:
    *   To improve the tone of the abdominal muscles and perineal muscles, which are significantly stretched during pregnancy and labor.
    *   To educate the mother on the correct posture to assume when getting up from the bed.
    *   To teach correct principles of lifting and working positions during day-to-day activities to prevent backache and pelvic organ prolapse.

### Postnatal Care and Follow-up Visits
[[Postnatal care]] involves systematic examination of both the mother and the baby.
*   **First Postnatal Examination**: Conducted at the time of hospital discharge, accompanied by appropriate home-care advice.
*   **Second Routine Postnatal Visit**: Scheduled at the end of the 6th week postpartum.

**Clinical Evaluation at the 6-Week Follow-up**:
*   **General Examination**: Check [[blood pressure]] to rule out postpartum hypertension and assess for pallor to rule out [[Definition and Classification of Anemia|anemia]].
*   **Breast Examination**: Inspect for [[Breast feeding problems#Breast Engorgement|breast engorgement]], cracked nipples, or signs of breast abscess.
*   **Abdominal & Pelvic Examination**: Assess complete uterine involution and inspect the perineum to exclude episiotomy breakdown or infected vaginal lacerations. 
*   **Investigations**: Perform an oral glucose tolerance test (OGTT) if the mother had a history of gestational diabetes mellitus.

**Mandatory Advice during Follow-up**:
*   Counseling on suitable contraception methods.
*   Continuation of postnatal exercises and strategies for weight reduction.
*   Guidance on maternal and neonatal [[Influenza#Immunization|immunization]].
*   Advice regarding the safe resumption of sexual activity.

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
