---
status: pending
tags: []
subject: Obstetrics
topic: Operative Obstetrics
up: 278
---

# Cleidotomy

**Definition**
Cleidotomy is an obstetric destructive operation that involves the surgical division or deliberate fracturing of one or both of the fetal clavicles. The primary goal of this procedure is to significantly reduce the bisacromial diameter (the distance between the fetal shoulders) to facilitate vaginal delivery through the maternal pelvis.

**Indications**
*   **Severe [[Shoulder Dystocia]]**: Utilized as a maneuver of last resort when standard interventions (e.g., McRoberts maneuver, Woods corkscrew maneuver, or delivery of the posterior shoulder) fail to relieve the impaction.
*   **[[Anencephaly]]**: Frequently associated with broad shoulders relative to the head, making shoulder dystocia highly likely. 
*   **Dead Fetus**: Often preferred when the fetus is already deceased and the shoulders are tightly impacted, avoiding the maternal risks of an emergency [[cesarean section]] or cesarean hysterectomy.
*   **Alive Fetus (Extenuating Circumstances)**: A deliberate fracture of the neonate clavicle (rather than sharp surgical division) can occasionally be used as a life-saving measure to resolve shoulder dystocia and prevent fetal asphyxia.

**Mechanism of Action**
By dividing or fracturing the clavicle, the rigid shoulder girdle collapses inward. This dramatically reduces the transverse bisacromial diameter, relieving the mechanical obstruction at the maternal symphysis pubis and allowing the fetal trunk to pass through the birth canal.

> [!warning] Diagram Alert
> flowchart demonstrating the stepwise management of shoulder dystocia progressing to cleidotomy as a last resort

**Comparison with Other Destructive Operations**
*In operative obstetrics, destructive procedures are rare today but remain historically and clinically significant for managing a dead or anomalous fetus in [[obstructed labor]]. They are grouped based on the targeted fetal structure:*

| **Terminology** | **Procedure** | **Primary Indication** |
| :--- | :--- | :--- |
| **[[Craniotomy]]** | Removal of intracranial contents by making an opening in the [[fetal skull]] | Obstructed labor with [[cephalopelvic disproportion]] or [[Hydrocephalus]] |
| **Cleidotomy** | Dividing the clavicle(s) | Shoulder dystocia with or without anencephaly |
| **Decapitation** | Separating the fetal head from the trunk | Transverse lie (neglected) |
| **Spondylotomy** | Dividing the fetal trunk (spine) | Transverse lie (neglected) |
| **[[Evisceration]]** | Removal of thoracic or abdominal contents | Fetal macrosomia |

**Maternal and Fetal Complications**
*   **Maternal Risks**:
    *   Traumatic injuries to the birth canal including [[Cervical and Vaginal Tears#Cervical Tears|cervical tears]] and vaginal lacerations.
    *   Injury to adjacent organs such as the [[uterus]], cervix, [[vagina]], [[bladder]], and rectum, potentially leading to a vesicovaginal fistula or [[rectovaginal fistula]].
    *   [[Uterine rupture]] and severe [[postpartum hemorrhage]].
    *   Hemorrhagic shock or [[neurogenic shock]].
    *   [[Puerperal sepsis]].
*   **Fetal Risks (if performed as a deliberate fracture on an alive fetus)**:
    *   Damage to underlying structures, notably the subclavian vessels or lungs.
    *   Brachial plexopathy (e.g., Erb's palsy).

**Mnemonic for Destructive Operations**
*To remember the types of destructive operations and their targets:*
**C-C-D-E-S**
*   **C**raniotomy (Head)
*   **C**leidotomy (Collarbone)
*   **D**ecapitation (Neck)
*   **E**visceration (Abdomen/Thorax)
*   **S**pondylotomy (Spine)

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
