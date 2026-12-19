---
status: pending
tags: []
subject: Obstetrics
topic: Contracted Pelvis And Cephalopelvic Disproportion
up: 167
---

# Cephalopelvic Disproportion

### Definition
Cephalopelvic disproportion (CPD) is defined as a significant mismatch between the size or shape of the fetal head (passenger) and the capacity of the [[maternal pelvis]] (passage), leading to an inability of the fetus to safely negotiate the birth canal. It is a major cause of [[obstructed labor]] and necessitates careful assessment to prevent maternal and fetal morbidity. 

### Anatomical Basis: The Normal vs. Contracted Pelvis
A [[contracted pelvis]] is defined by a reduction in one or more essential pelvic diameters, which compromises the functional capacity of the pelvic inlet, mid-cavity, or outlet. 

#### Critical Pelvic Diameters
*   **Obstetric conjugate**: The most critical anteroposterior diameter of the pelvic inlet. It normally measures **10 cm or more**. If it measures < 10 cm, the pelvic inlet is considered contracted. It is calculated clinically by subtracting 1.5 cm from the diagonal conjugate.
*   **True conjugate** (Anatomical conjugate): The distance from the midpoint of the sacral promontory to the inner margin of the upper border of the symphysis pubis (typically 11.5 cm). It has no direct obstetrical significance but helps define the anatomical dimensions.

#### Classification of Pelvis Types (Caldwell-Moloy)
The shape of the true pelvis heavily influences the mechanism of labor and the risk of CPD. 

| Pelvic Type | Shape of Inlet | Obstetrical Significance |
| :--- | :--- | :--- |
| **Gynecoid pelvis** | Round / Oval | Normal female pelvis; highly favorable for normal vaginal delivery. |
| **Android pelvis** | Heart-shaped (Wedge) | Male-type pelvis; predisposes to occipitoposterior position and deep transverse arrest. |
| **Anthropoid pelvis** | Anteroposterior Oval | Ape-like pelvis; favors direct occipitoposterior engagement and face-to-pubis delivery. |
| **Platypelloid pelvis** | Transverse Oval (Flat) | Flat pelvis; leads to asynclitic engagement (deflected head). |

#### Pathological Pelvic Deformities
These are major structural abnormalities leading to absolute CPD, often necessitating delivery via [[cesarean section]]:
*   **Naegele's pelvis**: An obliquely asymmetrical pelvis where one ala (wing) of the sacrum is entirely absent. 
    *   *Mnemonic*: **NALA** = **N**aegele's pelvis has **1 Ala** absent.
*   **Robert's pelvis**: A transversely contracted pelvis where both alae of the sacrum are absent, and the sacrum is fused directly with the innominate bones. 
*   **Osteomalacic pelvis**: A highly distorted, triradiate pelvic brim caused by severe calcium deficiency and bone softening.
*   **Scoliotic pelvis**: Asymmetrical pelvis caused by spinal deviation, resulting in unilateral contraction of the oblique diameters.

> [!warning] Diagram Alert
> Flowchart illustrating the Caldwell-Moloy classification of pelvic shapes alongside illustrations of pathological pelvic deformities like Naegele's and Robert's pelvis

### Clinical Assessment of Cephalopelvic Disproportion
Detection of CPD involves careful abdominal and vaginal evaluations, especially in late pregnancy or during the onset of labor.

#### 1. Abdominal Method
The clinician attempts to manually push the fetal head down into the pelvic inlet to assess engagement and override at the symphysis pubis:
*   **Moderate Disproportion**: The head can be pushed down slightly, but there is palpable overlapping of the parietal bone on the under-surface of the examiner's fingers (overlapping by about 0.5 cm, equivalent to the thickness of the symphysis pubis).
*   **Severe Disproportion**: The head cannot be pushed down into the brim. The parietal bone noticeably overhangs the anterior surface of the symphysis pubis, displacing the examiner's fingers.

#### 2. Vaginal Evaluation
*   **Munro-Kerr-Muller method**: A bimanual clinical assessment technique where the right hand evaluates the descent of the fetal head into the pelvis via the vagina, while the left hand applies downward pressure on the fetal occiput through the abdomen to gauge the degree of overriding at the symphysis pubis.
*   **Assessment of Ischial spines**: Prominent or encroaching ischial spines diminish the available space in the mid-pelvis, potentially causing mid-cavity arrest.
*   **Assessment of the Pubic Arch**: A narrow pubic arch creates the **[[Pelvic Planes and Diameters#Waste Space of Morris|waste space of Morris]]**, forcing the fetal head backward and increasing the risk of severe [[perineal tears]].

### Dystocia Dystrophia Syndrome
A specific clinical entity heavily associated with CPD, characterized by the following features:
*   Maternal phenotype: Stocky build, bull neck, broad shoulders, short thighs, and obesity with male-pattern hair distribution.
*   Pelvic architecture: Predominantly an **android pelvis**.
*   Obstetric history: Often features subfertility, [[dysmenorrhea]], or irregular menses. Associated with a high incidence of [[preeclampsia]] and post-term pregnancy.
*   Labor complications: High tendency for [[uterine inertia]], occipitoposterior position, and deep transverse arrest, frequently leading to obstructed labor.

### Clinical Management Strategies

#### 1. Elective Cesarean Section
Immediate surgical intervention without attempting labor is indicated in:
*   **Severe Disproportion**: Clear clinical evidence that the fetal head cannot enter the pelvic brim.
*   **Absolute Pelvic Contraction**: Documented severe deformities (e.g., Robert's pelvis, Naegele's pelvis, Osteomalacic pelvis).
*   **Mid-pelvic Contraction**: Simultaneous contraction of both the transverse and anteroposterior diameters of the mid-pelvic plane.
*   **Associated Complications**: Presence of a relative disproportion coupled with other high-risk factors like [[placenta previa]], previous classical cesarean delivery, or preeclampsia.

#### 2. Trial of Labor 
Appropriate for cases of **minor pelvic contraction** or **borderline CPD** where the fetus and mother are otherwise healthy.
*   **Watchful Expectancy**: Labor is allowed to proceed under strict supervision. The natural forces of labor allow for fetal skull moulding and maternal pelvic "give," which may permit successful passage.
*   **Continuous Monitoring**: Labor progress must be meticulously mapped using a **[[partograph]]** to allow for early detection of secondary arrest or dysfunctional labor. 
*   **Uterine Augmentation**: Careful administration of [[oxytocin]] may be utilized if uterine contractions are inadequate, but this requires continuous electronic fetal monitoring.
*   **Operative Vaginal Delivery**: If the head successfully negotiates the contracted inlet and mid-cavity but arrests at the outlet, delivery may be assisted using an **obstetric forceps** or **[[vacuum extraction]]**. A deep [[episiotomy]] must be performed to prevent extensive perineal trauma, particularly in patients with a narrow pubic arch.
*   **Failure of Trial**: If there is no progressive cervical dilatation or descent of the head despite adequate contractions, or if signs of fetal distress or maternal exhaustion emerge, the trial must be abandoned in favor of an emergency cesarean section.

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
