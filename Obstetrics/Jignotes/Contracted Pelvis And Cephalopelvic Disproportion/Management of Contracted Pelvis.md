---
status: pending
tags: []
subject: Obstetrics
topic: Contracted Pelvis And Cephalopelvic Disproportion
up: 169
---

# Management of Contracted Pelvis

### Assessment and Diagnostic Criteria
The management of a [[contracted pelvis]] depends primarily on the degree of contraction, the size of the fetal head, and the presentation. A pelvic inlet is considered contracted if the obstetric conjugate is less than 10 cm. Before formulating a management plan, precise clinical assessment of the pelvis and estimation of the fetal weight and presentation are required to rule out major [[cephalopelvic disproportion]] (CPD).

### Broad Management Strategies

The primary modes of managing a contracted pelvis are broadly divided into planning an elective Cesarean section or allowing a monitored vaginal delivery (often termed a [[trial of labor]]). 

#### 1. Elective Cesarean Section
Elective Cesarean section is the definitive and safest mode of delivery for moderate to severe degrees of pelvic contraction.

*   **Absolute Indications:**
    *   Contraction of *both* the transverse and anteroposterior diameters of the midpelvic plane.
    *   Gross anatomical distortions, such as Robert's pelvis (transversely contracted pelvis where both ala of the sacrum are absent).
    *   Naegele's pelvis or severe scoliotic pelvis causing oblique asymmetry and contraction of oblique diameters.
*   **Relative Indications:** 
    *   Minor pelvic contraction associated with other complicating obstetric factors (e.g., malpresentation, [[placenta previa]], [[preeclampsia]], or fetal distress).
    *   When the fetal head is arrested at the brim or cavity and signs of severe cephalopelvic disproportion are evident.

#### 2. Vaginal Delivery and Watchful Expectancy 
In otherwise uncomplicated cases with only a minor contraction, a supervised vaginal delivery is allowed.

*   **Mechanism of Passage:** The delivery relies on the physiologic moulding of the [[fetal skull]] bones, the adaptation of the head to the pelvic shape, and the natural "give" of the pelvic joints during labor. 
*   **Monitoring:** The progress of labor must be meticulously mapped using a [[partograph]] to ensure early diagnosis of dysfunctional labor secondary to disproportion.
*   **Augmentation:** Judicious use of an oxytocin infusion may be employed to augment labor and establish adequate uterine contractions to overcome minor resistance.
*   **Operative Vaginal Assistance:** The delivery of the head is often facilitated by an instrumental delivery (using obstetric forceps or ventouse). 
*   **Perineal Care:** A deep [[episiotomy]] is strongly recommended during the expulsion phase to prevent severe perineal injuries, which are highly likely if the patient has a narrow pubic arch.

> [!warning] Diagram Alert
> flowchart depicting the management of contracted pelvis based on severity of contraction and fetal status

### Instrumental Delivery in Contracted Pelvis

While obstetric forceps and [[vacuum extraction]] can assist in cases of minor contraction, there are strict prerequisites.

*   **Contraindications:** Operative vaginal delivery is strictly contraindicated in the presence of major cephalopelvic disproportion.
*   **Station of Head:** Forceps or vacuum should never be applied to a high, unengaged head. The presenting part must be engaged, and the station must be properly determined (usually +2 or below). 
*   **Moulding and Caput:** Excessive moulding and caput succedaneum can give a false impression of head descent, misleading the clinician about the actual station of the head in the pelvis. Careful abdominal palpation is essential to confirm engagement before attempting instrumental delivery.

**Mnemonic for Forceps Prerequisites: FORCEPS**
*   **F**avorable head position and station
*   **O**pen Os (cervix fully dilated)
*   **R**uptured membranes
*   **C**ontractions present & Consent taken
*   **E**ngaged head & Empty bladder
*   **P**elvis must *not* be contracted (No major CPD)
*   **S**killed operator

### Destructive Operations (Historical / Fetal Demise)

In modern obstetrics, [[Cesarean section]] is the preferred method for dealing with a contracted pelvis even in cases of fetal demise to protect maternal morbidity. However, in extreme situations (such as neglected obstructed labor with a dead fetus) or in underdeveloped settings, destructive procedures are outlined:

*   **Craniotomy:** Involves the perforation of the fetal skull (using an instrument like Oldham's perforator) to decompress the head. 
*   **Pelvic Requirement:** A strict condition for performing a [[craniotomy]] is that the true conjugate of the maternal pelvis must be greater than 5 cm. If the true conjugate is < 5 cm, the pelvis is too severely contracted even for the extraction of a crushed skull, mandating abdominal delivery.
*   **After-coming Head:** If the after-coming head of a [[breech presentation]] is arrested at the brim due to a contracted pelvis, perforation of the head can be performed through the dependent part (e.g., through the orbit, hard palate, or behind the ear).

### Complications Associated with Contracted Pelvis

| Maternal Complications | Fetal Complications |
| :--- | :--- |
| [[Prolonged labor]] and exhaustion | Excessive moulding and caput formation |
| [[Uterine rupture]] | Fetal hypoxia and asphyxia neonatorum |
| [[Perineal tears]] (due to narrow pubic arch) | Intracranial hemorrhage (due to extreme moulding) |
| [[Postpartum hemorrhage]] | Birth injuries (e.g., brachial plexus injury, skull fractures) |
| Vesicovaginal fistula (from prolonged compression) | Increased perinatal mortality |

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
