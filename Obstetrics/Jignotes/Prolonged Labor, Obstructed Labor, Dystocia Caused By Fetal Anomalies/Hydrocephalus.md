---
status: pending
tags: []
subject: Obstetrics
topic: Prolonged Labor, Obstructed Labor, Dystocia Caused By Fetal Anomalies
up: 194
---

# Hydrocephalus

### Overview of Hydrocephalus in Labor
Hydrocephalus is a condition characterized by an abnormal accumulation of [[cerebrospinal fluid]] within the ventricular system of the brain, leading to an abnormally large fetal head. In the context of obstetrics, a significantly enlarged hydrocephalic head can lead to dystocia (obstructed labor) by preventing engagement and descent through the maternal pelvis. It can cause an arrest of labor in both a fore-coming head (vertex presentation) and an after-coming head ([[breech presentation]]). 

> [!warning] Diagram Alert
> Illustration showing the disproportion between a hydrocephalic fetal head and the maternal pelvic inlet

### Antenatal Diagnosis
Antenatal diagnosis is primarily established through imaging modalities. 
*   **[[Ultrasonography]]:** Hydrocephalus may be suspected when fetal biometric parameters such as head circumference (HC) or biparietal diameter (BPD) are significantly enlarged. 
*   **Ventriculomegaly:** The condition is specifically diagnosed when the width of the lateral ventricle measures >10 mm and the choroid plexus is seen dangling within the ventricular space.
*   **Clinical Features:** The fetus may also present with associated structural anomalies such as a cleft lip and classic facial signs like "setting sun eyes."

### Management Principles
The core principle in managing a severe case of hydrocephalus in labor is to decompress the fetal head to reduce its bulk, allowing it to negotiate the birth canal or to facilitate a safe cesarean delivery without extending the uterine incision. 

*   **Pre-procedure Preparation:** The maternal [[urinary bladder]] must be evacuated beforehand to prevent injury.
*   **Post-delivery Protocol:** A routine exploration of the uterus must be performed after the delivery of the decompressed head to rule out any uterine rupture or trauma.

### Methods of Decompression (Cephalocentesis)
Cephalocentesis involves the removal of excessive fluid to reduce the size of the fetal head. It can be performed via different routes depending on the clinical scenario and presentation. 

#### 1. Transvaginal Decompression
*   **In Vertex Presentation (Fore-coming head):** Once active labor is established and the cervix is 3–4 cm dilated, decompression of the ventricles is performed. This can be done using a sharp-pointed scissors or by tapping the ventricles with a wide-bore (17-gauge) long needle. 
*   **In Breech Presentation (After-coming head):** Labor is allowed to progress until the delivery of the fetal trunk and shoulders. If the head arrests, it can be decompressed by perforating the suboccipital region. The operator uses a needle or a sharp-pointed scissors, guided by two fingers of the left hand which are placed to protect the anterior vaginal wall.

#### 2. Transabdominal Decompression
*   Decompression can also be achieved through the abdominal route.
*   A large-bore needle is inserted through the maternal abdomen and into the fetal head under strict ultrasound guidance.
*   This approach is successful and applicable in both cephalic and breech presentations. 

### Mode of Delivery Considerations
The decision regarding the mode of delivery depends on the severity of the hydrocephalus, the presence of associated anomalies, and fetal viability.

| Clinical Scenario | Recommended Management |
| :--- | :--- |
| **Mild Hydrocephalus** | Vaginal delivery may be permitted without decompression if the biparietal diameter (BPD) is < 10 cm or if the head circumference (HC) is < 36 cm. |
| **Severe Hydrocephalus** | Modern obstetric guidelines (e.g., Williams Obstetrics) recommend that all hydrocephalic fetuses should be delivered abdominally via [[cesarean section]]. The use of cephalocentesis should generally be limited to fetuses with severe associated, lethal abnormalities. |
| **Fetal Death** | If the fetus is dead and the obstetrician is well-versed in the technique, a [[craniotomy]] can be performed. This is applicable for both the fore-coming head in vertex and the after-coming head in breech to allow for vaginal extraction. |
| **During Cesarean Delivery** | Decompression of the head may still be required during a cesarean section before incising the uterus to prevent the need for an overly large or classical uterine incision. |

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
