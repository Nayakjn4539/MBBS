---
status: pending
tags: []
subject: Obstetrics
topic: Fetal Skull And Maternal Pelvis
up: 60
---

# Maternal Pelvis

### Maternal Pelvis: Anatomy and Obstetric Significance

The maternal pelvis is the bony canal through which the fetus must navigate during vaginal delivery. A thorough understanding of its dimensions, shapes, and clinical landmarks is essential for predicting and managing the progress of labor and fetal engagement. 

#### Anatomy of the Pelvis
For obstetric purposes, the pelvis is divided into the false pelvis (above the pelvic brim) and the true pelvis (below the pelvic brim). The true pelvis is the canal through which the fetus passes and is further divided into three distinct segments:
1. **Pelvic inlet (Brim)**: The entrance to the true pelvis, bounded anteriorly by the symphysis pubis and posteriorly by the sacral promontory. 
2. **Pelvic cavity**: The curved, bony canal between the inlet and the outlet. It is bounded posteriorly by the hollow of the sacrum and anteriorly by the symphysis pubis.
3. **Pelvic outlet**: The lower boundary of the true pelvis, bounded by the ischial tuberosities laterally and the coccyx posteriorly.

> [!warning] Diagram Alert
> normal female bony pelvis showing inlet cavity and outlet

#### Important Pelvic Diameters
Accurate knowledge of the diameters of the true pelvis is crucial to assess for [[cephalopelvic disproportion]] (CPD). 

| Pelvic Plane | Anteroposterior (AP) Diameter | Transverse Diameter | Oblique Diameter |
| :--- | :--- | :--- | :--- |
| **Pelvic Inlet** | True conjugate (11 cm) <br> Obstetric conjugate (10 cm) <br> Diagonal conjugate (12 cm) | Anatomical (13 cm) <br> Obstetric (12 cm) | 12 cm |
| **Pelvic Cavity** | 12 cm | 12 cm | 12 cm |
| **Pelvic Outlet** | 11.5 cm | Bispinous diameter (10 cm) <br> Bituberous diameter (11 cm) | Not clinically significant |

*   **Diagonal conjugate**: The distance from the lower border of the symphysis pubis to the sacral promontory. It is the *only* AP diameter of the inlet that can be measured clinically during a [[diagnosis of Breech Presentation#Vaginal Examination|vaginal examination]].
*   **Obstetric conjugate**: The distance from the midpoint of the sacral promontory to the most prominent inner margin of the symphysis pubis. It is calculated by subtracting 1.5 cm from the diagonal conjugate. If the obstetric conjugate is < 10 cm, the pelvic inlet is considered contracted.
*   **Interspinous diameter (Bispinous diameter)**: Measuring approximately 10 cm, this is the narrowest transverse diameter of the true pelvis and is the most critical diameter during labor. 

#### Caldwell-Moloy Classification of Pelvis
Pelvic architecture dictates the mechanism of labor and the ability of the fetal head to engage and descend. The Caldwell-Moloy classification categorizes the pelvis into four morphological types.

*Mnemonic for Frequency: **GAAP** (Gynaecoid 50%, Anthropoid 25%, Android 20%, Platypelloid 5%)*

| Pelvic Type | Incidence | Pelvic Inlet Shape | Clinical Significance & Labor Characteristics |
| :--- | :--- | :--- | :--- |
| **Gynaecoid pelvis** | 50% | Circular or slightly elliptical | Most spacious; normal female type. Ideal for spontaneous vaginal delivery. |
| **Anthropoid pelvis** | 25% | Oval (AP > Transverse) | Associated with direct occipitoposterior position and face-to-pubis delivery. |
| **Android pelvis** | 20% | Heart-shaped | Male-type pelvis with a funnel-shaped cavity. High risk of deep transverse arrest, occipitoposterior position, and [[Cephalopelvic Disproportion#Dystocia Dystrophia Syndrome\|dystocia dystrophia syndrome]]. Prominent ischial spines. |
| **Platypelloid pelvis** | 5% | Flat or Kidney-shaped | Transverse diameter is significantly larger than AP. High risk of asynclitism (head engages transversely but struggles with internal rotation). |

> [!warning] Diagram Alert
> four morphological types of maternal pelvis based on caldwell-moloy classification

#### Foetal Engagement and the Maternal Pelvis
**Fetal engagement** is defined as the event when the widest transverse diameter of the presenting part (usually the biparietal diameter in a cephalic presentation) has passed through the pelvic inlet. 

*   **Abdominal Assessment (Rule of Fifths)**: Evaluated by the Pawlik grip and deep pelvic grip. If only 2/5 or less of the fetal head is palpable above the pelvic brim, engagement has occurred.
*   **Vaginal Assessment**: Engagement is clinically confirmed when the leading bony point of the [[fetal skull]] is at or below the level of the ischial spines (Station "0"). 
*   **Asynclitism**: In normal engagement, the sagittal suture is equidistant from the symphysis pubis and sacral promontory (synclitism). If the head tilts, it is called asynclitism, which frequently occurs in the platypelloid pelvis.

#### Internal Pelvimetry (Clinical Pelvic Assessment)
A thorough evaluation of the maternal pelvis is performed via a bimanual examination to assess the adequacy of the passage. The examination follows a systematic routine:
1.  **Sacral promontory**: Attempt to palpate it. In a normal gynaecoid pelvis, it cannot be reached. Reaching it easily suggests a contracted pelvic inlet.
2.  **Sacral curvature**: Sweep fingers down to assess if the sacrum is properly hollowed (side to side and top to bottom).
3.  **Sacrosciatic notch**: Usually admits two fingers; indicates adequate capacity of the posterior pelvis.
4.  **Ischial spines**: Check if they are blunt (favorable) or prominent/sharp (unfavorable, typical of an android pelvis and capable of causing [[transverse arrest]]).
5.  **Subpubic angle**: Should be roughly 90 degrees and easily admit two fingers.

#### Abnormalities of the Bony Pelvis
*   **Dystocia dystrophia syndrome**: Seen in women with a stocky build, obesity, and male hair distribution. Associated with the android pelvis, leading to uterine inertia, deep transverse arrest, and difficult labor. Features include a prominent [[Pelvic Planes and Diameters#Waste Space of Morris|waste space of Morris]].
*   **Naegele's pelvis**: An asymmetrically contracted pelvis characterized by the congenital absence of *one* sacral ala (Mnemonic: NALA = N[aegele] has ALA). Delivery is strictly by [[cesarean section]].
*   **Robert's pelvis**: A symmetrical transversely contracted pelvis with the absence of *both* sacral alae. Very rare; requires cesarean section.
*   **Scoliotic pelvis**: Curvature of the lumbar spine pushes the acetabulum inward on the weight-bearing side, leading to oblique asymmetry and contraction.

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
