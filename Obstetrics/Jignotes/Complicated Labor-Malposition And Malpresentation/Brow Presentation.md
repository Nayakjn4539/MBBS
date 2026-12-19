---
status: pending
tags: []
subject: Obstetrics
topic: Complicated Labor-Malposition And Malpresentation
up: 185
---

# Brow Presentation

**Definition and Anatomy**
*   **Presentation:** A type of cephalic presentation where the fetal head is in a state of partial extension or deflexion. It represents an intermediate position between full flexion (seen in a vertex presentation) and complete extension (seen in a [[face presentation]]).
*   **Presenting Part:** The brow, which is the anatomical area situated between the anterior fontanelle and the supraorbital ridges. 
*   **Denominator:** The frontal eminence acts as the denominator for assessing the fetal position.
*   **Engaging Diameter:** The mentovertical diameter.
*   **Measurement:** This engaging diameter measures approximately **14 cm**, making it the longest anteroposterior diameter of the [[fetal skull]]. 

> [!warning] Diagram Alert
> sagittal section of the fetal head engaged in the maternal pelvis demonstrating partial extension with the mentovertical diameter presenting

**Etiology and Risk Factors**
Factors that prevent normal flexion or promote abnormal deflexion of the fetal head can lead to a brow presentation. These predispositions are frequently shared with other types of malpresentations:
*   **Fetal Factors:** Small fetal size, prematurity, or a multifetal pregnancy.
*   **Maternal/Uterine Factors:** High maternal parity, lax abdominal musculature, and [[polyhydramnios]] (excessive amnionic fluid) which provide undue mobility to the fetus in utero.

**Diagnosis**
The diagnosis of a brow presentation is most typically confirmed during the intrapartum period once the cervix has begun to dilate.
*   **Abdominal Examination:** The fetal head remains persistently high and unengaged above the pelvic brim.
*   **Vaginal Examination:** The definitive diagnosis is established via internal examination. The examining clinician will palpate the anterior fontanelle on one side and the supraorbital ridges on the opposite side of the presenting part.
*   **Differential Diagnosis:** It must be carefully distinguished from a face presentation. In a face presentation, the mentum (chin) and the mouth (with its hard alveolar margins) are distinctly palpable, which are not felt in a pure brow presentation.

**Mechanism of Labor**
*   Because the engaging mentovertical diameter is 14 cm, the presenting part is significantly larger than any available diameter of the normal maternal pelvis.
*   Consequently, true engagement, progressive descent, and a normal mechanism of labor cannot occur for an average-sized term fetus.
*   Spontaneous vaginal delivery is mechanically impossible unless the fetus is exceptionally small or the head spontaneously flexes into a vertex presentation or fully extends into a face presentation as labor progresses. 

**Complications**
If the diagnosis is missed or improperly managed, a persistent brow presentation invariably leads to severe maternal and fetal consequences:
*   **[[Obstructed labor]]** due to absolute cephalopelvic disproportion.
*   **[[Prolonged labor]]** with subsequent maternal exhaustion and dehydration.
*   Risk of **cord prolapse** secondary to the poor application of the irregularly shaped presenting part against the lower uterine segment.
*   Maternal birth canal trauma and fetal asphyxia if vaginal delivery is mistakenly attempted or forced.

**Management**
The clinical approach to a persistent brow presentation in active labor is straightforward and definitive:
*   **Delivery Mode:** The required management is **always** delivery by [[cesarean section]].
*   **Contraindicated Interventions:** The application of obstetric forceps or a vacuum extractor is strictly contraindicated in a brow presentation. Any attempt to forcefully extract a brow presentation vaginally will lead to catastrophic maternal and fetal trauma because the diameter cannot safely negotiate the maternal pelvis.

**Mnemonic to Remember Brow Presentation**
***B-R-O-W***
*   **B**iggest diameter presents (mentovertical diameter of 14 cm).
*   **R**idges are palpated vaginally (supraorbital ridges).
*   **O**bstructed labor is a major risk (spontaneous vaginal delivery is mechanically impossible).
*   **W**ay out is abdominal (Always requires a cesarean section).

### **Summary Table: Clinical Profile of Brow Presentation**

| **Parameter** | **Details** |
|---|---|
| **Fetal Attitude** | Partial extension (deflexion) of the fetal head |
| **Denominator** | Frontal eminence |
| **Presenting Part** | Brow (area between anterior fontanelle and supraorbital ridges) |
| **Engaging Diameter** | Mentovertical diameter |
| **Diameter Length** | 14 cm |
| **Vaginal Delivery** | Impossible for a term fetus |
| **Definitive Management** | Cesarean section |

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
