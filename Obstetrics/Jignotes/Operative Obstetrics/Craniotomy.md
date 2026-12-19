---
status: pending
tags: []
subject: Obstetrics
topic: Operative Obstetrics
up: 277
---

# Craniotomy

### Definition
Craniotomy is a destructive obstetric operation that involves the surgical perforation of the fetal skull and the evacuation of the intracranial contents (brain matter) to achieve decompression and diminish the bulk of the fetal head. This facilitates the vaginal extraction of the collapsed skull, primarily in cases of a dead fetus where normal vaginal delivery is obstructed.

### Indications
The procedure is rarely performed in modern obstetrics but remains an option under specific emergency conditions:
*   [[Obstructed labor]] with [[cephalopelvic disproportion]] (CPD) where the fetus is already dead.
*   Severe fetal [[hydrocephalus]] associated with obstructed labor (applicable for the forecoming vertex or the aftercoming head in a breech presentation) if the fetus is dead.

### Prerequisites for Craniotomy
Before proceeding with craniotomy, specific anatomical and clinical conditions must be strictly met to ensure maternal safety:

> **Mnemonic to remember prerequisites: C-D-E-F**
> *   **C**ervix: Must be fully or almost completely dilated (at least 7 cm).
> *   **D**ead fetus: The fetus must be confirmed dead. 
> *   **E**mpty bladder: The [[urinary bladder]] must be emptied via catheterization to prevent injury.
> *   **F**ixed/Favorable station: The vertex must be at or below the level of the ischial spines.
*   The true conjugate of the maternal pelvis must be greater than 5 cm to allow for the extraction of the crushed skull.
*   The patient should be experiencing active uterine contractions.
*   The operation must be performed by an experienced obstetrician in a fully equipped operating theatre; if the operator is not conversant with destructive operations, a [[cesarean section]] is the safer alternative.

### Instruments Used
| Instrument | Description & Clinical Use |
| :--- | :--- |
| **Simpson perforator / Oldham's perforator** | A long straight instrument with two triangular blades, long shanks, handles, and two locks. It features a shoulder guard to prevent the blades from thrusting too deeply into the skull. Used to pierce the fetal skull and create a cruciate incision. |
| **Mayo's scissors** | A sharp-pointed alternative to the standard perforator for opening the skull. |
| **Cranioclast** | Used to grip the crushed fetal skull securely for downward extraction. |
| **Giant volsella** | Two large volsella can be used to grasp the incised skull and scalp margins to exert traction. |

### Sites of Perforation
The site of surgical entry depends entirely on the fetal presentation:
*   **Vertex Presentation:** Perforation is made on the parietal bone on either side of the sagittal suture. 
    *   *Crucial Detail:* The suture line itself is intentionally avoided to prevent the complete collapse of the cranial bones, which would paradoxically seal the opening and prevent the escape of the brain matter. 
    *   *Note:* If a massive caput succedaneum obscures the suture lines, perforation should simply be performed through the most dependent part.
*   **Face Presentation:** The instrument is passed through the fetal orbit or the hard palate.
*   **Brow Presentation:** Perforation is made directly through the frontal bone.

### Step-by-Step Surgical Procedure
> [!warning] Diagram Alert
> flowchart showing the step-by-step procedure of obstetric craniotomy including perforation, cruciate incision, brain evacuation, and fetal extraction

1.  **Preparation and Positioning:** The patient is placed in the lithotomy position, the bladder is catheterized, and strict surgical asepsis is maintained.
2.  **Locating the Perforation Site:** The operator introduces the index and middle fingers of the left hand into the vagina, placing the fingertips precisely on the proposed site of perforation.
3.  **Groove Creation:** Scratch marks are made on the fetal skull to produce a groove. This fixes the blade, preventing it from slipping and injuring maternal soft tissues.
4.  **Insertion of the Perforator:** The Oldham's perforator (or Simpson's), with blades closed, is slid along the palmar aspect of the inserted fingers. This technique carefully protects the anterior vaginal wall and the adjacent urinary bladder until the tip reaches the target site.
5.  **Perforation:** An assistant simultaneously steadies the fetal head per abdomen (in the manner of the first pelvic grip). The surgeon gives a firm thrust at a right angle to the skull surface and uses rotating movements to pierce the bone.
6.  **Cruciate Incision:** 
    *   Once the instrument penetrates up to the shoulder guard, the blades are unlocked and separated by compressing the handles to create a 2.5 cm opening.
    *   The blades are closed, rotated 90 degrees, and separated again to form a cruciate (cross-shaped) incision.
7.  **Evacuation:** The brain matter is vigorously churned and manually evacuated using the fingers or the instrument. The objective is to achieve maximum collapse of the cranial vault.
8.  **Withdrawal of Perforator:** The instrument is securely closed and withdrawn under the continuous protection of the vaginal fingers.
9.  **Extraction of the Fetus:** The collapsed fetal head is grasped using a cranioclast or two giant volsella applied to the incised scalp and skull margins, and the fetus is extracted with steady traction.
10. **Post-Extraction Exploration:** A mandatory and thorough exploration of the uterovaginal canal must be conducted to rule out [[uterine rupture]] or any other lower genital tract lacerations.

### Complications
Destructive operations carry significant maternal morbidity and must be executed with extreme caution. Potential complications include:
*   **Maternal Trauma:** Extensive lacerations and injuries to the birth canal.
*   **Visceral Injury:** Accidental damage to adjacent structures (uterus, cervix, vagina, bladder, rectum), which can lead to the formation of a vesicovaginal fistula (VVF), [[rectovaginal fistula]] (RVF), or urethrovaginal fistula (UVF).
*   **Uterine Rupture:** The forceful manipulation can lead to [[rupture of the uterus]].
*   **Hemorrhage & Shock:** Severe [[postpartum hemorrhage]] (PPH) leading to hemorrhagic shock or [[neurogenic shock]].
*   **Infection:** High risk of [[puerperal sepsis]] due to prolonged obstructed labor and invasive instrumentation.
*   **Mortality:** In severe, mismanaged cases, the cascade of trauma, hemorrhage, and sepsis can result in maternal death.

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
