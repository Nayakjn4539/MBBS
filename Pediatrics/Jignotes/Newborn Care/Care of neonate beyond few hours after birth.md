---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 114
---

# Care of neonate beyond few hours after birth

### Care of the Neonate Beyond the Initial Hours

**Umbilical Cord Care**
*   The umbilical stump must be kept dry and devoid of any topical applications. 
*   The infant's nappy or diaper should be folded well below the stump to avoid contamination from urine and feces. 
*   The umbilical cord typically falls off on its own within 5 to 10 days in healthy term neonates.

> [!warning] Diagram Alert
> correct folding of diaper below the umbilical stump and safe supine sleeping position of a neonate

**Feeding and Nutrition**
*   Exclusive breastfeeding on demand must be actively advised and reinforced for all mothers. 
*   Prelacteal feeds such as honey, sugar, or jaggery must be strictly avoided, as well as the use of bottle feeding. 

**Sleep and Positioning**
*   All healthy term newborns must sleep in a supine position. 
*   The prone sleeping position is strictly avoided as robust evidence links it to [[sudden infant death syndrome]] (SIDS).

**Bathing, Skin Care, and Hygiene**
*   *Bathing Schedule:* Full bathing should be postponed until after the umbilical cord falls off; only sponging is recommended during the first week, and it should only be initiated after the first 24 hours of life. Later, a bath every 2 to 3 days is sufficient.
*   *Bathing Technique:* Bathing should be quick ("quick-in-quick-out" method) in a draught-free warm room using warm water to prevent [[hypothermia]]. The head must be washed and dried immediately due to its disproportionately large surface area.
*   *Cosmetics and Massage:* The use of cosmetics should be minimized; parents should use mild, non-perfumed soaps. Gentle oil massage is permitted, but irritant oils like mustard oil must be avoided. Talcum powder should not be used due to the risk of inhalation, and preparations containing boric acid must be avoided.

**Recognizing Normal Physiological Variations (Counseling for Parents)**
*   *Weight Loss*: Term neonates physiologically lose 7-10% of their birth weight in the first week due to the loss of [[extracellular fluid]], regaining it by 7-10 days. Preterm neonates lose 10-15% and typically regain it by 10-14 days.
*   *Regurgitation (Posseting)*: Regurgitating small amounts of curdled milk is a normal physiological phenomenon, provided the baby is gaining weight and passing urine 6 to 8 times daily.
*   *Bowel Movements*: Stools transition from black meconium to yellow-green by the end of the first week, often appearing loose (transitional stools). Frequent passage of small stools immediately after feeding (gastrocolic reflex) is entirely normal if the baby is hydrated and gaining weight.
*   *Urination*: The passage of pink-colored urine on the 2nd or 3rd day is due to urate crystals caused by mild dehydration; it resolves spontaneously with adequate breastfeeding. Crying *before* micturition is a normal response to the uncomfortable sensation of a full bladder, but crying *during* micturition may indicate a urinary tract infection.
*   *Skin Findings*: Minor skin manifestations like mild peeling (common in post-term neonates), erythema toxicum, [[milia]] (small white spots on the face and nose), salmon patches, and mongolian blue spots are benign and require only parental reassurance.

**Eye Care**
*   Eyes should be cleaned gently from the inner side to the outer side using sterile cotton swabs soaked in normal saline. 
*   The application of kajal or kohl in the eyes is a harmful practice and is strictly prohibited.

### Evaluation of Traditional Neonatal Practices

| Category | Typical Practices |
| :--- | :--- |
| **Harmful Practices** | Application of dung, mud, or ash on the umbilical cord; giving prelacteal feeds (honey, jaggery); discarding [[colostrum]]; application of kajal in eyes; branding of the baby. |
| **Innocuous Practices** | Using amulets; nose/ear piercing; circumcision; tying neem leaves on the door; placing a knife under the pillow; massaging the anterior fontanel. |
| **Questionable Benefit** | Oil massage; administering Janam ghutti or gripe water; use of traditional galactagogues; categorizing maternal diet into "hot" and "cold" foods. |

### Discharge Advice and Danger Signs

To easily remember the comprehensive discharge advice for a healthy neonate, use the mnemonic **WARM BABIES**:
*   **W**eight monitoring: Expect initial physiological weight loss, but ensure regaining by day 7-10.
*   **A**void harmful traditional practices: No kajal, no prelacteal feeds.
*   **R**ooming-in: Keep mother and baby together to promote bonding and prevent hypothermia.
*   **M**ilk only: Ensure exclusive breastfeeding.
*   **B**athing delayed: Sponge only until the umbilical cord falls off.
*   **A**irway safe: Always use the supine sleep position to prevent sudden infant death syndrome.
*   **B**ellybutton care: Keep the umbilical stump dry and exposed; fold diapers below it.
*   **I**mmunizations: Follow the scheduled vaccinations.
*   **E**ye care: Clean from inner to outer canthus with normal saline.
*   **S**igns of danger: Educate parents to return immediately if red flags appear.

**Neonatal Danger Signs**
Parents must be counseled to return to the healthcare facility immediately if the newborn exhibits any of the following danger signs:
*   Inability to feed or drinking poorly.
*   Lethargy (movement only when stimulated) or unconsciousness.
*   Fast breathing (respiratory rate > 60 breaths/min) or difficult breathing.
*   Severe chest indrawing.
*   Fever (temperature > 37.5°C) or feeling cold to touch/hypothermia (temperature < 35.5°C).
*   [[Seizures|Convulsions]].
*   Yellow soles indicating severe [[Hereditary Hyperbillirubinemia|hyperbilirubinemia]].
*   Diarrhea with blood in the stool.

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
