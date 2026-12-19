---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 120
---
# Breast feeding Techniques

### Breastfeeding Positioning

The correct position of both the mother and the baby is the fundamental step for successful breastfeeding. Improper positioning can lead to poor attachment, sore nipples, and inadequate milk transfer.

**Mother’s Position**
*   The mother can assume any position of comfort—she can sit up or lie down.
*   Her back should be well-supported.
*   She should bring the baby to the breast rather than leaning over her baby.

**Baby’s Position**
*   The baby's whole body should be well-supported, not just the neck and shoulders. 
*   The baby's head and body must be in a straight line without any twist in the neck.
*   The baby's body should be turned towards the mother, ensuring the baby's abdomen is touching the mother's abdomen (chest-to-chest).
*   The baby's nose should be directly at the level of the nipple.

---

### Latching (Attachment)

Proper latching ensures that the baby compresses the lactiferous sinuses located beneath the areola, rather than just sucking on the nipple, which prevents nipple trauma and ensures efficient milk flow.

**Steps for Effective Latching**
1.  The mother gently touches the baby's cheek, upper lip, or the side of the mouth with her nipple.
2.  This stimulates the rooting reflex, prompting the baby to turn its head and open its mouth widely.
3.  Once the mouth is wide open, the mother quickly moves the baby onto the breast. The baby's lower lip should be aimed well below the nipple so that the nipple and the major part of the areola are taken into the baby's mouth.

**Signs of Good Attachment**
A simple way to remember the signs of good attachment is using the mnemonic **CALM**:
*   **C**hin: The baby's chin touches the breast.
*   **A**reola: More of the upper areola is visible above the baby's mouth than below it.
*   **L**ip: The baby's lower lip is everted (turned outward).
*   **M**outh: The baby's mouth is wide open.

*Note: If attachment is incorrect, the mother may experience pain, and the baby will exhibit rapid, shallow sucks with indrawing of the cheeks, often leaving the baby unsatisfied.*

> [!warning] Diagram Alert
> illustrations showing correct versus incorrect positioning and attachment of the baby on the mother's breast

---

### Effective Suckling

Once attached properly, the baby must suckle effectively to extract milk. The normal suck-swallow-breathe cycle lasts for about one second and requires intact coordination.

**Signs of Effective Suckling**
*   The baby suckles with slow, deep sucks and pauses in between to swallow.
*   Movements of the throat cartilage and muscles are visible, and gulping sounds of swallowing can be heard.
*   The baby's cheeks are full and do not appear hollow or retract during suckling.
*   The baby releases the breast spontaneously when satisfied, appearing relaxed and sleepy.

---

### Assessment of Feeding Adequacy

Mothers often worry about "not having enough milk." A clinician can reassure the mother by evaluating the following signs of a good feed:
*   **Urine Output:** The baby voids urine 6 to 8 times or more in a 24-hour period.
*   **Sleep Pattern:** The child is playful, satisfied, and sleeps well for 2-3 hours after feeds.
*   **Weight Gain:** The baby gains weight regularly (20–40 g/day) after the initial physiological weight loss in the first week.
*   **Stool Transition:** The stool transitions from black meconium to yellow-green stools by the end of the first week.

---

### Alternate Feeding Methods

If the baby is preterm, low birth weight, or unable to suckle effectively, or if the mother is temporarily separated from the baby, expressing milk and using alternative feeding devices is recommended.

**Expression of Breast Milk**
1.  The mother washes her hands thoroughly and sits comfortably.
2.  She gently massages the breast toward the nipple to stimulate the oxytocin reflex (milk ejection reflex).
3.  She places her thumb on top and the first finger on the underside of the breast, opposite each other and at least 4 cm away from the tip of the nipple.
4.  She rhythmically compresses and releases the breast tissue between her fingers, moving all the way around the areola to empty all segments. *Avoid squeezing the nipple directly or rubbing the skin.*

**Storage of [[Expressed Breast Milk]] (EBM)**
*   **Room temperature:** 6 to 8 hours
*   **Refrigerator (2 to 8°C):** 24 hours
*   **Freezer (-20°C):** 3 to 6 months

**Feeding Devices**
*   Expressed breast milk should be fed to the baby using a cup and spoon or a paladai. 
*   **Avoid Bottle Feeding:** Sucking on an artificial teat involves a passive process that differs from the active suckling required at the breast. This can lead to nipple confusion, making the baby reject the breast. Feeding bottles also highly increase the risk of contamination and diarrheal infections.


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
