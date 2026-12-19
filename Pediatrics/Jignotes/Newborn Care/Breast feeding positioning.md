---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 121
---

# Breast feeding positioning

### Breastfeeding Positioning and Attachment

Proper positioning and attachment (latching) are the most critical factors for successful breastfeeding and the prevention of mechanical difficulties such as sore nipples, cracked nipples, and [[Breast feeding problems#Breast Engorgement|breast engorgement]]. 

#### Position of the Mother
*   The mother can assume any position of comfort, whether sitting up or lying down.
*   Her back must be well-supported.
*   She should bring the baby to the breast, rather than leaning over to bring the breast to the baby.

> [!warning] Diagram Alert
> different postures of a mother during breastfeeding sitting and lying down

#### Position of the Baby
Proper positioning ensures the baby can comfortably reach and draw milk from the lactiferous sinuses.
*   **Alignment**: The baby’s head and body must be in a straight line without any twist or excessive flexion/extension in the [[Examination of Spine#Cervical Spine|cervical spine]].
*   **Proximity**: The baby’s body must be held close to the mother, with the baby's abdomen touching the mother's abdomen (chest-to-chest).
*   **Support**: The baby’s entire body must be well-supported, rather than supporting only the head and neck.
*   **Orientation**: The baby’s nose should be positioned directly opposite the nipple.

*Mnemonic for Good Positioning:* **SCAT**
*   **S**upported (whole body)
*   **C**lose (to the mother)
*   **A**ligned (head and body in a straight line)
*   **T**urned (abdomen to abdomen)

#### Attachment (Latching)
Attachment refers to how the baby takes the nipple and the areola into their mouth.

**Steps for proper attachment:**
1.  The mother touches the baby’s upper lip or cheek with her nipple to stimulate the rooting reflex.
2.  Wait until the baby's mouth opens completely wide.
3.  The baby is brought quickly to the breast, aiming the lower lip well below the nipple so that the lower jaw covers a major portion of the lower areola.

**Signs of Good Attachment:**
*Mnemonic:* **CALM**
*   **C**hin: The baby’s chin is touching the breast.
*   **A**reola: More of the areola is visible *above* the baby's mouth than below it.
*   **L**ip: The baby's lower lip is everted (turned outward).
*   **M**outh: The baby's mouth is wide open, taking in the nipple and most of the areola.

#### Signs of Effective Suckling
Effective suckling ensures adequate milk transfer from the mammary glands to the baby and stimulates the prolactin reflex and oxytocin reflex in the mother.
*   The baby takes slow, deep sucks and pauses intermittently to swallow (**suck, suck, suck, swallow pattern**).
*   Visible or audible swallowing (gulping sounds) can be noted.
*   The baby's cheeks are full and rounded, not hollow or retracting inward.
*   At the end of the feed, the baby appears relaxed, satisfied, and spontaneously releases the breast.

#### Consequences of Poor Positioning and Attachment
*   **Maternal Complications**: Painful sore nipples, cracked nipples, breast engorgement, blocked lactiferous ducts, mastitis, and breast abscess. 
*   **Neonatal Complications**: 
    *   Inadequate milk intake leading to poor weight gain or [[failure to thrive]].
    *   Frustration and vigorous, ineffective sucking.
    *   Higher risk of [[neonatal jaundice]], specifically breastfeeding jaundice (due to decreased milk intake and exaggerated [[enterohepatic circulation]]).

#### Evaluation of Adequacy of Feeds
A well-positioned and effectively suckling baby will exhibit signs of adequate intake:
*   Passes urine 6 to 8 times in a 24-hour period.
*   Sleeps well for 2 to 3 hours after feeds.
*   Satisfactory and consistent weight gain after the initial physiological weight loss.
*   Transition of stools from dark meconium to yellow-green transitional stools by the end of the first week of life.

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
