---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 123
---

# Expressed Breast Milk

### Expressed Breast Milk (EBM)

Expressed breast milk (EBM) is the milk extracted from the breasts of a lactating mother to be stored and fed to the infant later. It is an essential component of neonatal care to ensure that neonates who cannot suckle directly still receive the nutritional and immunological benefits of [[Human Milk Composition|human milk]]. 

#### Indications for Expressing Breast Milk
Expressing milk is crucial in various clinical and physiological scenarios to ensure the neonate receives maternal milk and to maintain the mother's [[Physiology of Lactation|lactation]]:
*   **Neonatal Factors:**
    *   Prematurity or low birth weight (LBW) where the infant lacks the coordinated suck-swallow-breathe reflex.
    *   Sick neonates admitted to the neonatal intensive care unit (NICU).
    *   Neonates with structural anomalies like cleft lip or cleft palate.
*   **Maternal Factors:**
    *   Working mothers who are separated from their infants for long durations.
    *   Maternal illness where direct feeding is not possible.
    *   Relief of [[Breast feeding problems#Breast Engorgement|breast engorgement]] to prevent mastitis or breast abscess.
    *   Treatment of retracted or inverted nipples where initial latching is difficult.

#### Technique of Manual Breast Milk Expression
Mothers should be actively supported and taught the correct technique for hand expression, ideally starting as soon as possible after delivery.
1.  **Preparation**: The mother should wash her hands thoroughly and sit comfortably. Being at the baby's bedside or looking at the baby's picture stimulates the oxytocin reflex (let-down reflex).
2.  **Breast Massage**: Gently massage the breasts toward the nipples to stimulate milk flow.
3.  **Hand Placement**: Form a "C" shape using the thumb and index finger. Place the thumb on the top of the breast and the index finger on the undersurface, opposite each other, approximately 4 cm away from the tip of the nipple (just outside the areola).
4.  **Compress and Release**: 
    *   First, pull the grip gently back towards the chest wall.
    *   Then, compress the breast tissue between the thumb and finger and release.
    *   Repeat the compress-and-release cycle several times until milk begins to drip. 
5.  **Re-positioning**: If milk flow stops, reposition the thumb and finger closer to or around different quadrants of the areola to empty all lactiferous sinuses.
6.  **Duration**: Express one breast until the milk just drips, then switch to the other breast. Alternate between breasts 5 to 6 times for at least 20–30 minutes to ensure adequate emptying.
7.  **Frequency**: Mothers should express milk 6 to 8 times in 24 hours (including night hours) to maintain optimum lactation.

*Precautions during expression:* The mother must avoid squeezing the nipple itself, rubbing the skin, or sliding her fingers over the skin, as this can cause tissue damage and sore nipples.

> [!warning] Diagram Alert
> steps of manual breast milk expression showing proper hand placement around the areola and the compress and release technique

#### Storage Guidelines for Expressed Breast Milk
Proper storage is vital to prevent bacterial contamination while preserving the macronutrients and immunological properties (like secretory IgA and [[macrophages]]) of the milk. 

*Mnemonic for maximum EBM storage times:* **"6 - 24 - 6"** (6 hours room, 24 hours fridge, 6 months freezer)

| Storage Environment | Temperature Range | Maximum Storage Duration |
| :--- | :--- | :--- |
| **Room Temperature** | 25°C to 37°C | 6 to 8 hours |
| **Domestic Refrigerator** (Main compartment) | 2°C to 8°C | 24 hours |
| **Freezer** | -20°C | 3 to 6 months |

#### Administration of Expressed Breast Milk
Depending on the neonate's gestation and clinical stability, EBM is administered via alternative feeding methods to avoid nipple confusion and prevent the risk of aspiration associated with feeding bottles.
*   **Orogastric tube or Nasogastric tube (Gavage)**: Used for neonates < 32 weeks of gestation or those who are sick, lethargic, or have severe [[Respiratory distress syndrome|respiratory distress]]. 
*   **Paladai or Spoon Feeding**: Used as a bridge to direct breastfeeding for infants between 32 to 34 weeks of gestation who have developed swallowing but lack the energy for full suckling. 

#### Fortification of Expressed Breast Milk
For very low birth weight (VLBW) infants (< 1500 g), EBM alone may not provide sufficient protein, calcium, phosphorus, and micronutrients for rapid catch-up growth. 
*   **Human milk fortifier (HMF)** is added exclusively to EBM to increase the caloric and nutrient density without increasing the volume.
*   Fortification should continue until the infant reaches term gestation (40 weeks).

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
