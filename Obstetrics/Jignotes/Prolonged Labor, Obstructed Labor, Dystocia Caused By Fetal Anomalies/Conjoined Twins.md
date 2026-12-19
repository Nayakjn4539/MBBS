---
status: pending
tags: []
subject: Obstetrics
topic: Prolonged Labor, Obstructed Labor, Dystocia Caused By Fetal Anomalies
up: 197
---

# Conjoined Twins

**Definition and Incidence**
*   Conjoined twins represent a rare and complex complication of a multifetal pregnancy where the bodies of the fetuses are physically connected.
*   They are exclusively a type of monochorionic monoamniotic twins, meaning they develop within a single amniotic sac and share a single chorion. 
*   The incidence is extremely low, occurring in approximately 1.3 per 100,000 births.
*   Perinatal survival is heavily dependent upon the specific type of joint and the extent of shared fetal organs. The presence of a major cardiovascular connection is associated with high [[perinatal mortality]].

**Classification of Conjoined Twins**
The nomenclature for conjoined twins is based on the anatomical site of fusion, usually ending with the suffix "-pagus", which is Greek for "fastened together".

| Classification | Anatomical Site of Fusion |
| :--- | :--- |
| **Thoracopagus** | Fused at the anterior thorax (chest). These twins often share a heart, which leads to high mortality rates. |
| **Omphalopagus** | Fused at the anterior abdomen, frequently sharing the liver and gastrointestinal tract. |
| **Thoracoomphalopagus** | Fused comprehensively across both the chest and the abdomen. |
| **Craniopagus** | Fused at the cranial vault (skull). |
| **Pygopagus** | Fused at the posterior sacrum or buttocks. |
| **Ischiopagus** | Fused at the lower pelvis or ischium. |
| **Cephalopagus** | Fused at the head and upper body, typically with completely separate lower bodies. |
| **Rachipagus** | Fused dorsally along the spine. |

*Mnemonic for common fusion sites: **T-O-P-I-C***
*   **T**horacopagus (Chest)
*   **O**mphalopagus (Abdomen)
*   **P**ygopagus (Buttocks)
*   **I**schiopagus (Pelvis)
*   **C**raniopagus (Cranium/Head)

> [!warning] Diagram Alert
> Illustrations displaying the various anatomical types of conjoined twins highlighting the specific points of fusion such as thoracopagus and omphalopagus

**Antenatal Diagnosis**
Early and accurate [[Hydrocephalus#Antenatal Diagnosis|antenatal diagnosis]] is crucial. It reduces maternal trauma and [[maternal morbidity]], improves fetal survival, helps plan the safest method of delivery, and allows time to organize a multidisciplinary pediatric surgical team for postnatal evaluation and potential separation.
*   **[[Ultrasonography]] (USG):** This is the primary diagnostic tool. It typically demonstrates two fetal heads with an apparent fusion at the thorax and/or abdomen within a single amniotic cavity. A targeted scan is essential to evaluate the structural connection and identify the involved organs.
*   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI):** Serves as an important adjunctive imaging modality to clearly delineate the extent of shared internal organs (e.g., shared liver, single heart). Fetal MRI is particularly superior in later pregnancy when the amnionic fluid volume naturally decreases and fetal crowding makes sonographic visualization difficult.

**Intrapartum Diagnosis and Dystocia**
Unfortunately, if prenatal care is lacking, conjoined twins are sometimes only diagnosed during labor when they present as a severe case of [[obstructed labor]]. 
*   The condition typically presents as a sudden obstruction during the **second stage of labor**.
*   Clinical signs during delivery include the failure of manual traction to deliver the first twin.
*   The clinician will notice an inability to move one twin without simultaneously moving the other.
*   A [[diagnosis of Breech Presentation#Vaginal Examination|vaginal examination]] may reveal a palpable bridge of tissue connecting the fetuses, firmly confirming the diagnosis.
*   Attempting a vaginal delivery with mature conjoined twins frequently leads to severe dystocia and carries a high risk of traumatic injury to the [[uterus]] or cervix.

**Management Strategies**

**1. Antenatal Counseling and Evaluation**
*   Management decisions are heavily individualized and depend on three major factors: the extent and site of the union, the surgical possibility of postnatal separation, and the size of the fetuses along with their prognosis for survival.
*   Parents must be extensively counseled regarding the poor prognosis if major cardiovascular connections are identified.

**2. Delivery Approach**
*   **[[Cesarean section]]:** This is the definitively preferred and safest method of delivery for viable conjoined twins. It significantly reduces maternal trauma and provides the neonates with the best possible condition for postnatal surgical evaluation. 
*   **Pregnancy termination:** If diagnosed early and the parents opt for medical termination, vaginal delivery is sometimes possible because the anatomical union between the small fetuses is most often pliable. However, even in early terminations, dystocia is common.
*   **[[Destructive operations]]:** Historically, in rare and extreme cases of neglected obstructed labor presenting with dead conjoined fetuses, destructive procedures (such as [[evisceration]]) were utilized to reduce the fetal bulk and facilitate extraction, though this is rarely practiced in modern obstetrics.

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
