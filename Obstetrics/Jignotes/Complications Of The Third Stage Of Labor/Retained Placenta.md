---
status: pending
tags: []
subject: Obstetrics
topic: Complications Of The Third Stage Of Labor
up: 202
---

# Retained Placenta

### Definition and Overview
A Retained placenta is defined as a placenta that fails to be expelled outside the uterine cavity within 30 minutes following the delivery of the baby. Under normal circumstances, the mean time for placental expulsion is approximately 8 to 9 minutes. Delaying the delivery of the placenta beyond this window is dangerous, as the risk of [[postpartum hemorrhage]] (PPH) doubles after 10 minutes, and further delays can lead to intractable vaginal bleeding. 

The incidence of a retained placenta is slightly increased (1–2%) when using the [[active management of third stage of labor]]. It is also recognized as the most common cause of secondary postpartum hemorrhage.

### Pathophysiology and Classification
A retained placenta is broadly classified into two categories based on the nature of its attachment to the uterine wall:

1. **Simple Adherent Placenta**: The placenta remains inside the uterine cavity, but its anatomical attachments are normal. This condition is effectively managed by manual removal.
2. **Morbidly Adherent Placenta**: The placental attachment is distinctly abnormal. The chorionic villi are directly attached to the uterine muscle due to a deficiency or absence of the decidua basalis, exposing the myometrium to trophoblastic invasion. 

| Classification Type | Depth of Invasion |
| :--- | :--- |
| **Placenta Accreta** | The placenta is abnormally adherent directly to the myometrium. |
| **Placenta Increta** | The placenta deeply invades the myometrium. |
| **Placenta Percreta** | The placenta penetrates through the myometrium to or beyond the uterine serosa. |

### Etiology and Risk Factors
The most common causes and predisposing factors for a retained placenta and abnormal adherence include:
*   Previous cesarean section (the most significant risk factor for morbidly adherent placenta).
*   [[Placenta previa]].
*   Mismanagement of the third stage of labor, such as premature attempts to express the placenta before it has separated.
*   Administration of ergometrine or other [[oxytocics]] leading to an hour-glass contraction.

### Clinical Presentation and Complications
If left untreated or improperly managed, a retained placenta can lead to severe maternal morbidity. 
*   **Hemorrhage**: Intractable bleeding causing volume depletion.
*   **Hemorrhagic shock**: Secondary to massive blood loss.
*   **[[Puerperal sepsis]]**: Particularly if the placenta is retained for hours or days, common in unassisted outside deliveries.
*   **[[Inversion of uterus]]**: A rare but life-threatening complication.

### Management Protocol
Prompt intervention is required. Even in the absence of active bleeding, the clinician should not wait longer than 30 minutes before intervening. If active bleeding is present, intervention is immediate. 

#### General Measures
*   Empty the [[urinary bladder]] using a simple rubber catheter. 
*   Establish large-bore intravenous access and cross-match whole blood for potential transfusion.

#### Manual Removal of Placenta (MRP)
Manual removal of placenta is the definitive treatment for a simple adherent placenta. 
*   **Anesthesia**: The procedure should be performed under general anesthesia (using [[halothane]] for adequate uterine relaxation) or regional anesthesia.
*   **Position**: The patient is placed in the lithotomy position.

> [!warning] Diagram Alert
> proper hand positioning for the manual removal of the placenta showing the external hand grasping the uterine fundus and the internal hand sweeping the placenta from the uterine wall

*   **Steps of Surgery**:
    1. Hold the umbilical cord taut with the left hand to guide the right hand.
    2. Under aseptic precautions, insert the right hand with fingers kept close together (forming the accoucheur's hand) into the uterine cavity tracing along the cord.
    3. Place the left hand externally on the uterine fundus to steady the [[uterus]] and provide counter-traction.
    4. Reach the placental margin and gently insinuate the fingers between the placenta and the uterine wall.
    5. Use a side-to-side slicing movement with the back of the hand against the uterine wall to establish a plane of cleavage and separate the placenta.
    6. Once completely detached, grasp the entire placenta and extract it gently.
    7. Administer intravenous methergine (0.2 mg) while gradually removing the internal hand. Simultaneously massage the uterus with the external hand to ensure it remains hard and contracted.
    8. Explore the uterovaginal canal and inspect the expelled placenta and fetal membranes to exclude injuries or retained fragments.

#### Management of Unforeseen Complications During MRP
*   **Hour-glass contraction**: The placenta becomes trapped by a localized contraction ring of circular muscles (often at the junction of the upper and lower uterine segments). 
    *   *Treatment*: Deepen the plane of anesthesia (using halothane) to relax the contraction ring. Introduce a cone-shaped hand and separate the placenta from above downwards to minimize bleeding.
*   **Morbidly adherent placenta**: Diagnosed when no cleavage plane can be established between the placenta and the uterine wall. 
    *   *Partial Accreta*: Remove as much placental tissue as possible, administer oxytocics, and use intrauterine plugging or oversewing of bleeding areas.
    *   *Total Accreta*: In parous women, a [[hysterectomy]] is the definitive treatment. If the woman strongly desires future fertility, a conservative approach involves cutting the umbilical cord as close to the base as possible, leaving the placenta in situ to autolyze over time, and administering appropriate broad-spectrum antibiotics. Adjunctive [[methotrexate]] therapy or [[uterine artery embolization]] may be considered.

#### Management of Complicated Retained Placenta
*   **With Shock (No Hemorrhage)**: Aggressively treat the [[hypovolemic shock]] first. Once hemodynamically stable, proceed with manual removal of placenta.
*   **With Hemorrhage**: Follow standard postpartum hemorrhage protocols. Resuscitate with IV fluids/blood and proceed immediately to manual removal.
*   **With Sepsis**: Usually seen in delayed presentations (e.g., home deliveries). Obtain intrauterine swabs for culture and sensitivity, initiate broad-spectrum antibiotics, provide [[Cross Matching and Principles of Blood Transfusion|blood transfusion]], and perform manual removal by a senior obstetrician as soon as the patient's general condition allows.

### Complications of Manual Removal
Despite strict adherence to surgical technique, the procedure carries risks:
*   [[Uterine perforation]] or [[uterine rupture]]
*   Incomplete removal of placental fragments
*   Exacerbation of hemorrhage and hypovolemic shock
*   Puerperal infection introduced during intrauterine manipulation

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
