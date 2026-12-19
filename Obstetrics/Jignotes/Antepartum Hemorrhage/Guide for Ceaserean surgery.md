---
status: pending
tags: []
subject: Obstetrics
topic: Antepartum Hemorrhage
up: 135
---

# Guide for Ceaserean surgery

### Preoperative Prerequisites and Preparation

The management of Antepartum Hemorrhage (APH), particularly due to [[placenta previa]] or severe placental abruption, frequently necessitates an emergency [[Cesarean section]]. Meticulous preparation is critical for maternal and fetal survival.

*   **Surgical Expertise:** The operation must be performed by a senior obstetrician assisted by an experienced senior anesthetist. 
*   **Blood Availability:** Cross-matched whole blood or packed red blood cells (1-2 units minimum) must be readily available before initiating the surgery.
*   **Hemodynamic Stabilization:** If the patient presents in a shock state but active bleeding has ceased, the surgical intervention should be deferred until the maternal blood volume and general condition improve through restorative measures.

**Mnemonic for Preoperative Checklist in APH:**
**B-L-O-O-D**
**B**lood cross-matched and ready
**L**arge-bore IV access established
**O**bstetrician (Senior) present
**O**xygenation and fluid resuscitation ongoing
**D**ecision for anesthesia made jointly with the anesthetist

### Anesthesia Considerations

*   **Choice of Anesthesia:** The decision rests primarily with the anesthetist based on maternal hemodynamic stability.
*   **Avoidance of Regional Anesthesia:** Regional anesthesia (spinal or epidural) is generally avoided in the presence of significant hemorrhage (e.g., severe [[abruptio placentae]]) to prevent profound and persistent maternal [[Postural Hypotension|hypotension]]. 
*   **General Anesthesia:** Often preferred in severe, active bleeding with hypovolemia to maintain airway and cardiovascular control.

### Choice of Abdominal and Uterine Incision

#### Abdominal Incision
*   A low transverse abdominal incision is generally avoided. 
*   An infraumbilical longitudinal incision is preferred. It saves time during an emergency and facilitates the extension into a classical operation if required based on intraoperative findings.

#### Uterine Incision
The crucial decision between a lower segment approach and a classical cesarean section is made by the operating surgeon. 

**Advantages of Lower Uterine Segment Cesarean Section (LSCS):**
*   It is a widely conversant technique.
*   Bleeding sinuses at the placental site can be directly visualized and managed.
*   The decision to conserve or remove the [[uterus]] can be easily made based on the condition of the lower segment.
*   Unexpected cases of placenta accreta can be tackled more effectively.

### Operative Technique: Guide to Lower Segment Approach

When performing a lower uterine segment cesarean section in the context of an anterior placenta previa, specific surgical strategies must be employed to minimize fetal and maternal blood loss.

*   **Tackling Engorged Vessels:** Highly engorged vessels on the anterior uterine wall are common. The surgeon should place two ligatures and cut between them while making the transverse incision. Some surgeons prefer to make a vertical incision to bypass these vessels entirely.
*   **Tackling the Anterior Placenta:** When the placenta lies directly underneath the uterine incision, the surgeon has two main approaches:
    1.  **Manual Separation:** The placenta is carefully separated manually to reach its lower margin, after which the amniotic membranes are ruptured to access the fetus.
    2.  **Transplacental Incision:** The placenta is cut promptly and directly to enter the amniotic sac and deliver the [[Human Chorionic Gonadotropin|fetus]].

> [!warning] Diagram Alert
> flowchart showing the stepwise surgical approach to anterior placenta previa during lower segment cesarean section

#### Immediate Fetal Care Post-Extraction
*   **Cord Clamping:** Regardless of the method used to bypass the placenta, the umbilical cord must be clamped *immediately* and quickly. Fetal exsanguination begins the exact moment the placenta is separated or incised. 
*   **Neonatal Assessment:** The newborn's blood hemoglobin level must be checked immediately, and arrangements for neonatal blood transfusion must be on standby.

### Intraoperative Precautions and Hemostasis

During the third stage of the cesarean delivery, strict precautions are necessary to limit bleeding and fetomaternal hemorrhage:

*   **Handling the Placenta:** Spontaneous separation of the placenta reduces blood loss by up to 30%. If required, manual removal of placenta should be done with extreme gentleness. Routine manual removal should be withheld in Rh-negative women to minimize the risk of alloimmunization.
*   **Preventing Blood Spillage:** Steps must be taken to prevent blood spillage into the peritoneal cavity.
*   **Uterotonic Agents:** Prophylactic ergometrine with the delivery of the anterior shoulder should preferably be withheld, as it may cause intense contractions that facilitate further fetoplacental bleed into the maternal circulation. Use a steady oxytocin infusion instead.

### Management of Uncontrolled Hemorrhage & Complications

In cases of atonic uterus or morbidly adherent placenta (e.g., placenta accreta), stepwise management is critical to arrest bleeding.

| Surgical Step | Description and Action |
| :--- | :--- |
| **Step I: Medical Management** | Uterine massage, IV methergin (0.2 mg), and [[oxytocin]] drip (10 units in 500 mL normal saline). Insert a Foley catheter to monitor urine output. |
| **Step II: Compression Sutures** | If the uterus remains flabby, apply surgical tamponade using B-Lynch compression suture or multiple square sutures. |
| **Step III: Arterial Embolization** | Utilize angiographic arterial embolization with gelfoam under fluoroscopy to occlude bleeding vessels (success rate >90%). |
| **Step IV: Conservative Surgery (Placenta Accreta)** | For partial accreta, remove placental tissue, oversew bleeding areas, and use intrauterine plugging. If total accreta and the patient desires fertility, incise the uterus above the placental attachment, clamp and cut the cord close to its base, and leave the placenta in situ to autolyze (requires broad-spectrum antibiotics). |
| **Step V: Obstetric Hysterectomy** | If bleeding continues despite all measures, or in parous women with total placenta accreta, an early decision for cesarean hysterectomy (subtotal or total) must be made involving a second consultant. |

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
