---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 113
---

### Care of Neonate in the Initial Few Hours of Birth

The initial few hours following delivery are critical for the successful transition of the neonate to extrauterine life. The care provided during this period establishes the foundation for thermoregulation, nutrition, and maternal-infant bonding.

> [!warning] Diagram Alert
> Flowchart summarizing the sequential steps in the immediate and early postnatal care of a normal newborn, highlighting thermoregulation, cord care, feeding, and prophylactic interventions

#### 1. Immediate Postnatal Stabilization and Transition
*   **Early skin-to-skin contact**: Following vaginal delivery or cesarean section, the neonate should be placed immediately on the mother's abdomen for skin-to-skin contact for at least 1 hour. This practice prevents hypothermia, facilitates the breast crawl, and helps establish early exclusive breastfeeding. 
*   **[[Delayed cord clamping]]**: The umbilical cord should be clamped 2–3 cm away from the abdomen, delayed for at least 30 to 60 seconds in both term and preterm neonates. This allows additional blood transfer from the placenta, improving [[hemoglobin]] and iron stores, thereby reducing the risk of clinical [[Definition and Classification of Anemia|anemia]] at 2 to 6 months of age. *Note: If the neonate is asphyxiated, the cord is clamped immediately to initiate resuscitation.*
*   **Cleaning the baby**: The neonate should be dried gently with a clean, sterile cloth to wipe away blood and meconium. The white, greasy material called vernix caseosa should **not** be removed vigorously, as it protects the skin and aids in thermoregulation; it gets absorbed on its own over a few days.
*   **Identity band**: An identification band must be secured on the infant containing the mother’s name, hospital registration number, gender, and birth weight.

#### 2. Recording of Weight
*   The neonate's weight should be recorded after initial stabilization and the 1-hour skin-to-skin contact period. 
*   Use an electronic weighing scale with a 10 g sensitivity.
*   Ensure proper zeroing of the scale before placing the baby.
*   The neonate must be gently placed on a sterile pre-heated sheet or a single-use paper towel to prevent conductive heat loss.

#### 3. First Clinical Examination
A thorough head-to-toe [[Deviated Nasal Septum#Clinical Examination|clinical examination]] must be performed before the neonate is shifted out from the birthing room.
*   **Midline structures**: Examine the neonate for major congenital malformations such as cleft lip, [[neck masses]], chest abnormalities, omphalocele, meningocele, or cloacal abnormalities. 
*   **Anal opening**: Visually inspect and confirm that the anal opening is patent.
*   *Avoid redundant invasive checks*: Routine passage of catheters into the stomach, nostrils, or rectum to detect esophageal atresia, [[Nasopharyngeal disorders#Choanal Atresia|choanal atresia]], and [[Anorectal malformation in neonate|anorectal malformation]] is not recommended in an asymptomatic newborn.
*   **Birth injuries**: Carefully evaluate for any signs of trauma sustained during labor or delivery.
*   **Vitals**: Record the axillary temperature and other vital signs.

#### 4. Initiation of Breastfeeding
*   **Timing**: Breastfeeding should be initiated as early as possible—preferably within half an hour of a normal vaginal delivery, and within 4 hours following a [[cesarean section]]. 
*   **Support**: Proactive support should be provided to assist the mother in achieving correct positioning and latching. Extra help is usually required for primipara mothers, small neonates, and cases of multiple births.

#### 5. Administration of Vitamin K Prophylaxis
Neonates have a limited ability to synthesize [[Vitamin K|vitamin K]], putting them at risk for bleeding.
*   **Purpose**: A single dose is given intramuscularly to prevent hemorrhagic disease of the newborn (also known as vitamin K deficiency bleeding).
*   **Dosage Guidelines**:
    *   **1 mg** for neonates weighing > 1000 g (1 kg).
    *   **0.5 mg** for neonates weighing < 1000 g (1 kg).
*   **Site and Preparation**: Administered via intramuscular injection on the anterolateral aspect of thigh. Always use vitamin K1 (phytomenadione); avoid vitamin K3 as it can cause hemolysis in neonates with [[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD deficiency]].

#### 6. Rooming-in and Communication
*   **Rooming in**: A normal, healthy newborn should never be separated from the mother. Keeping the mother-baby dyad together in the same bed (co-bedding) facilitates early breastfeeding, promotes maternal-infant bonding, and improves the neonate's overall stability.
*   **Communication**: Effectively counsel the family regarding the baby's gender, birth weight, and general well-being. Educate them on the importance of exclusive breastfeeding and the need for continued observation for any danger signs.

> **Mnemonic for Care in the Initial Hours:**
> **W.E.B. V.C.R.**
> *   **W**eight recorded (after 1 hour)
> *   **E**xamination (head-to-toe, check midline/anus)
> *   **B**reastfeeding (initiate within 1 hour)
> *   **V**itamin K prophylaxis (IM)
> *   **C**ommunication with parents
> *   **R**ooming-in established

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
