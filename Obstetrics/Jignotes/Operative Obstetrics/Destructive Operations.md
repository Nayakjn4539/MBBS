---
status: pending
tags: []
subject: Obstetrics
topic: Operative Obstetrics
up: 276
---

# Destructive Operations

Destructive operations are specialized obstetrical procedures designed to reduce the size and bulk of a dead or malformed fetus, facilitating its extraction through the maternal birth canal. Although highly prevalent in the past, these procedures are now exceedingly rare in modern obstetrics due to the safety and availability of cesarean delivery. They are generally reserved for cases of neglected obstructed labor with intrauterine fetal death, where a [[cesarean section]] carries unacceptable maternal risks. 

#### **Prerequisites for Destructive Operations**
Before initiating any destructive procedure, the obstetrician must ensure strict compliance with the following clinical conditions:
*   **Fetal Status:** The fetus must be dead (with the exception of lethal malformations like [[anencephaly]]).
*   **Cervical Dilatation:** The cervix must be almost completely dilated (at least 7 cm).
*   **Pelvic Adequacy:** The true conjugate of the maternal pelvis must be greater than 5 cm to permit the extraction of the crushed fetal parts.
*   **Uterine Activity:** The patient should be experiencing active uterine contractions.
*   **Bladder and Bowel:** The maternal [[urinary bladder]] and rectum must be completely emptied. A simple rubber catheter is typically used to drain the bladder prior to and following the operation to prevent visceral injury.

---

### **Types of Destructive Operations**

| Operation | Procedure Description | Major Indications |
| :--- | :--- | :--- |
| **[[Craniotomy]]** | Removal of intracranial contents by creating an opening in the [[fetal skull]] to decompress it | [[Hydrocephalus]], obstructed labor with [[cephalopelvic disproportion]] (CPD) in a dead fetus |
| **[[Cleidotomy]]** | Surgical division or fracturing of the fetal clavicle(s) to reduce shoulder girth | [[Shoulder dystocia]] (with or without anencephaly) |
| **Decapitation** | Surgical separation of the fetal head from the trunk | Neglected transverse lie with a dead fetus |
| **Spondylotomy** | Division of the fetal spinal column to collapse the trunk | Neglected transverse lie |
| **[[Evisceration]]** | Piecemeal removal of the fetal thoracic and abdominal contents to diminish torso bulk | Fetal macrosomia, dead fetus with extreme abdominal enlargement (e.g., fetal ascites) |

---

### **Specific Operative Techniques**

#### **1. Craniotomy**
This procedure targets the decompression of the fetal head. 

*   **Instruments utilized:** Oldham's perforator, Simpson's perforator, cranioclast, and giant vulsellum.
*   **Operative Steps:**
    1.  An assistant firmly steadies the fetal head per abdomen using the first pelvic grip.
    2.  The surgeon protects the anterior vaginal wall and adjacent urinary bladder by placing the palmar aspect of two fingers into the vagina.
    3.  The Oldham's perforator or Simpson's perforator is introduced carefully with its blades closed up to the proposed site of perforation.
    4.  Scratch marks are made on the fetal skull to create a groove; this helps fix the blade and prevents it from slipping and injuring maternal soft tissues.
    5.  The skull is perforated by applying a firm thrust at a right angle to the bone.
    6.  The instrument is pushed in up to the shoulder guards of the blade. The blades are then unlocked and separated by compressing the handles, achieving an opening of about 2.5 cm.
    7.  The blades are closed, rotated 90 degrees, and reopened to create a cruciate incision in the skull vault.
    8.  The instrument is used to churn and evacuate the brain matter, allowing the skull to maximally collapse.
    9.  The closed perforator is carefully removed under the protection of the surgeon's fingers.
    10. The collapsed fetus is extracted using a cranioclast or grasped via the incised scalp margins with two giant vulsellum forceps.

> [!warning] Diagram Alert
> line drawing showing the correct placement of the perforator instrument against the fetal skull, guided by the surgeons fingers protecting the maternal vaginal wall

#### **2. Decapitation**
Employed mainly for a neglected transverse lie where the fetal shoulder is impacted.

*   **Instruments utilized:** Blond Hiedler saw, Ramsbotham's decapitation hook, or embryotomy scissors.
*   **Operative Steps:**
    1.  The neck is accessed and severed. 
    2.  The fetal trunk is extracted first by applying traction on the prolapsed arm.
    3.  The aftercoming severed head is delivered using forceps, by grasping the severed neck with a giant vulsellum, or by hooking the index finger into the fetal mouth and applying traction.

#### **3. Evisceration and Spondylotomy**
*   **Evisceration:** Performed when the fetal abdomen or thorax is too large to pass through the pelvis. An opening is made in the most accessible site of the fetal cavity, and the internal organs are removed piecemeal to diminish the bulk, facilitating extraction.
*   **Spondylotomy:** If extraction remains difficult after evisceration, the fetal spine is transsected using embryotomy scissors.

---

### **Complications of Destructive Operations**

These procedures carry massive risks to the mother and must be performed with exceptional skill. 

> **Mnemonic: TISSUES** (To remember complications of destructive operations)
> *   **T**rauma to the birth canal
> *   **I**nfection ([[Puerperal sepsis]])
> *   **S**hock (hemorrhagic or neurogenic)
> *   **S**evere hemorrhage ([[Postpartum hemorrhage]])
> *   **U**terine rupture
> *   **E**xtra-organ injury (fistulas)
> *   **S**adly, Maternal death

*   **Birth Canal Trauma:** Direct incised or lacerated wounds to the vagina, cervix, or perineum.
*   **Adjacent Organ Injury:** Accidental perforation of the urinary bladder or rectum leading to vesicovaginal fistula (VVF), [[rectovaginal fistula]] (RVF), or urethrovaginal fistula (UVF).
*   **[[Uterine Rupture]]:** A highly critical complication. Traumatic rupture of the uterus occurs easily when manipulating sharp instruments or extracting bone fragments through an already thinned-out lower uterine segment.
*   **Postpartum Hemorrhage (PPH) & Shock:** Due to extensive tissue trauma and prolonged obstructed labor.
*   **Puerperal Sepsis:** The introduction of instruments into a necrotic, infected environment significantly raises the risk of severe sepsis.
*   **Maternal Death:** Resulting from the compounding effects of shock, hemorrhage, and sepsis.

---

### **Post-Operative Management**
Due to the high risk of visceral injury, meticulous post-operative care is absolutely mandatory. 
1.  **Routine Exploration:** The entire uterovaginal canal must be routinely explored manually immediately following the procedure to rule out any uterine rupture or traumatic tears.
2.  **Bladder Drainage:** A rubber catheter must be kept in place to continuously drain the bladder and monitor for hematuria (a sign of bladder injury).
3.  **Resuscitation:** Aggressive broad-spectrum antibiotics, fluid replacement, and blood transfusions must be initiated to combat potential puerperal sepsis and shock.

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
