---
status: pending
tags: []
subject: Obstetrics
topic: Contracted Pelvis And Cephalopelvic Disproportion
up: 165
---

# Contracted Pelvis

### Definition and Diagnosis of Contracted Pelvis

A contracted pelvis is defined as an alteration in the size and/or shape of the [[maternal pelvis]] of sufficient degree to alter the normal mechanism of labor in an average-size fetus, potentially leading to [[cephalopelvic disproportion]]. 

*   The pelvic inlet is considered contracted if the obstetric conjugate measures less than 10 cm.
*   The obstetric conjugate cannot be measured directly clinically but is estimated by subtracting 1.5 cm from the measured diagonal conjugate.

### Types of Maternal Pelvis (Caldwell-Moloy Classification)

Understanding the normal and variant shapes of the true pelvis is essential for diagnosing the mechanism of arrest in labor.

> [!warning] Diagram Alert
> shapes of the four major types of maternal pelvis and their corresponding pelvic inlets

| Pelvis Type | Incidence | Shape of Inlet | Clinical Significance & Characteristics |
| :--- | :--- | :--- | :--- |
| **Gynecoid pelvis** | 50% | Round / Circular | Normal female pelvis; most favorable for normal vaginal delivery. |
| **Anthropoid pelvis** | 25% | Oval (AP > Transverse) | Associated with face-to-pubis delivery and occipitoposterior position. |
| **Android pelvis** | 20% | Heart-shaped (Wedge) | Male-type pelvis. Prominent ischial spines and convergent sidewalls. High risk for deep transverse arrest and [[Cephalopelvic Disproportion#Dystocia Dystrophia Syndrome\|dystocia dystrophia syndrome]]. Associated with the [[Pelvic Planes and Diameters#Waste Space of Morris\|waste space of Morris]]. |
| **Platypelloid pelvis** | 5% | Flat / Kidney-shaped | Transverse diameter is wide, but AP is short. Prone to asynclitic engagement of the fetal head. |

### Specific Asymmetrically and Transversely Contracted Pelves

Severe bony deformities can result in uniquely contracted pelves that typically necessitate delivery by [[cesarean section]].

*   **Naegele's pelvis**: An asymmetrically contracted pelvis caused by congenital osteitis of the sacroiliac joint. 
    *   *Pathology*: One ala of the sacrum is entirely absent.
    *   *Consequence*: Contraction of one of the oblique diameters.
    *   *Mnemonic*: **NALA** – **N**aegele's pelvis has one **ALA** missing.
*   **Robert's pelvis**: A transversely contracted pelvis, which is an extremely rare abnormality.
    *   *Pathology*: Alae of *both* sides are absent, and the sacrum is fused directly with the innominate bones.
*   **Scoliotic pelvis**: Caused by scoliosis in the lumbar region.
    *   *Pathology*: The acetabulum is pushed inwards on the weight-bearing side. 
    *   *Consequence*: Asymmetrical oblique contraction.
*   **Osteomalacic pelvis**: A crushed, triradiate pelvic deformity resulting from severe calcium and vitamin D deficiency (osteomalacia).

### Cephalopelvic Disproportion (CPD)

Cephalopelvic disproportion refers to the disparity between the dimensions of the fetal head and the maternal pelvis, precluding safe vaginal delivery. It can be absolute (severe) or relative (moderate).

#### Clinical Assessment of Disproportion
Clinical assessment is performed abdominally or vaginally to evaluate the station and fit of the fetal head relative to the symphysis pubis.
1.  **Moderate Disproportion**: The fetal head can be pushed down slightly into the pelvis, but there is slight overlapping of the parietal bone (about 0.5 cm) over the anterior surface of the symphysis pubis.
2.  **Severe Disproportion**: The head cannot be pushed down at all. The parietal bone significantly overhangs the symphysis pubis, displacing the examiner's fingers.

#### Maternal and Fetal Complications
*   **Maternal Hazards**: Prolonged labor, [[uterine rupture]] (especially with a previous scar or hyperstimulation), [[postpartum hemorrhage]], maternal exhaustion, and pelvic organ injury (e.g., vesicovaginal fistula from prolonged tissue compression).
*   **Fetal Hazards**: Fetal distress (nonreassuring fetal status), severe caput succedaneum, extreme molding of the skull bones (Grade 3 fixed overlapping), intracranial hemorrhage, cord prolapse, and perinatal asphyxia.

### Management Protocols

The management of a contracted pelvis and cephalopelvic disproportion depends highly on the severity of the contraction and the maternal-fetal status.

#### 1. Elective Cesarean Section
Reserved for clear contraindications to vaginal birth to prevent obstructed labor.
*   **Indications**: 
    *   Severe pelvic contraction (e.g., Robert's pelvis, Naegele's pelvis, or obstetric conjugate < 10 cm).
    *   Contraction of both the transverse and anteroposterior diameters of the midpelvic plane.
    *   Presence of complicating factors such as [[preeclampsia]], [[placenta previa]], or previous classical cesarean delivery.

#### 2. Trial of Labor
Considered in uncomplicated cases presenting with minor or borderline pelvic contraction.
*   **Protocol**: Allowed under strict supervision and watchful expectancy.
*   **Monitoring**: Labor progress must be meticulously mapped using a [[partograph]] to enable early detection of dysfunctional labor or secondary arrest.
*   **Assistance**: Normal molding and pelvic "give" may allow passage. Delivery can ultimately be assisted using an obstetric forceps or vacuum extractor (ventouse) accompanied by a deep [[episiotomy]] to overcome narrow pubic arch resistance.
*   *Note*: [[Oxytocin]] can be used to augment labor only if uterine contractions are inadequate and major CPD is ruled out.

#### 3. Destructive Operations
Historically or in extremely rare specific modern instances (e.g., dead fetus with severe hydrocephalus).
*   **[[Craniotomy]] / Cephalocentesis**: Perforation of the fetal skull to decompress the head, allowing negotiation through a contracted pelvis or arrested brim.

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
