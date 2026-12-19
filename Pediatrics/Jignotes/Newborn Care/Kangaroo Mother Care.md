---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 125
---

# Kangaroo Mother Care

### Definition and Origin
Kangaroo Mother Care (KMC) is a standardized, protocol-based intervention recognized as an effective way to meet a newborn's needs for warmth, nutrition, and protection following birth. It involves placing the newborn infant in close, continuous skin-to-skin contact with the mother or another caregiver. It was originally conceptualized by Drs. Edgar Rey and Hector Martinez in Bogotá, Colombia, in 1978 as an alternative to conventional incubator care.

### Core Components of KMC
KMC consists of three fundamental pillars:
1. **Kangaroo Position**: Continuous, prolonged skin-to-skin contact between the baby and the caregiver.
2. **Kangaroo Feeding**: Promotion of exclusive breastfeeding. 
3. **Kangaroo Discharge**: Early discharge from the neonatal intensive care unit (NICU) with regular follow-up.

### Eligibility Criteria
| Parameter | Description |
| :--- | :--- |
| **Infant Eligibility** | Stable low birth weight babies (LBW) weighing <2,500 g, typically initiated below 2,000 g. <br> The infant must be hemodynamically stable. <br> Can be initiated even if the baby is on intravenous fluids, orogastric tube feeding, or receiving [[oxygen therapy]]/continuous positive airway pressure (CPAP). |
| **Caregiver Eligibility** | All mothers regardless of age, parity, or education, provided they are free from significant illness and maintain good hygiene. <br> Can also be performed by the father (Kangaroo Father Care) or other family members (Kangaroo Parental Care). |

### Procedure and Positioning
Proper positioning is critical to maintain airway patency and maximize thermal exchange. 
*   **Preparation**: The baby is undressed except for a cap, socks, and a diaper. The caregiver wears a front-open gown, blouse, or culturally acceptable clothing.
*   **Placement**: The newborn is placed in a prone and upright position between the mother's breasts.
*   **Head Position**: The baby's head is slightly extended and turned to one side. This keeps the infant airway open and allows for eye-to-eye contact between mother and child.
*   **Limb Position**: The hips should be flexed and abducted in a **frog position**, with the arms flexed.
*   **Abdominal Placement**: The baby's abdomen rests at the level of the mother's epigastrium. The mother's rhythmic breathing provides tactile stimulation, which helps prevent apnea of prematurity.
*   **Support**: The baby's bottom is supported and secured with a sling or binder. 

> [!warning] Diagram Alert
> Illustration showing the correct upright frog-leg positioning of an infant on the mother's chest, secured with a binder, during Kangaroo Mother Care

### Phases and Duration
1. **Initiation**: Starts in the hospital once the baby is hemodynamically stable. The minimum duration for a single KMC sitting should be **2-3 hours** to minimize handling stress. 
2. **Maintenance**: The duration of skin-to-skin contact is gradually increased. Ideally, it should be practiced for up to 24 hours a day, interrupted only for diaper changes. 
3. **Continuation/Discontinuation**: Continued at home after early discharge. KMC is stopped when the infant clearly shows discomfort, wriggles out constantly, or successfully attains a weight of 2,500 g and a gestational age of 37 weeks.

### Benefits of KMC
KMC provides profound physiological and psychological benefits, remembered easily by the mnemonic **WARM CARE**:

*   **W** - **Weight gain** is increased due to reduced energy expenditure.
*   **A** - **Apnea** and oxygen requirements are significantly reduced. 
*   **R** - **Reduced NICU stay** allowing for earlier hospital discharge.
*   **M** - **Mother-infant bonding** is strongly promoted.
*   **C** - **Cheap** and easily available across all healthcare setups.
*   **A** - **Anti-infective**, showing a measurable reduction in [[nosocomial infections]].
*   **R** - **Regulation of temperature** ([[thermoregulation]]) is optimized, preventing neonatal hypothermia.
*   **E** - **Exclusive breastfeeding** is facilitated via enhanced oxytocin secretion. 

### Recent Advances
**Mother-Neonatal Intensive Care Unit (M-NICU)**: A novel setup where the mother's bed is placed adjacent to the newborn's radiant warmer. This permits the mother to act as an active caregiver and provide *immediate KMC* right after birth. Large multicentric studies have demonstrated that immediate KMC in an M-NICU setting reduces mortality by 25% in moderately sick low birth weight infants weighing 1.0 to 1.79 kg.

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
