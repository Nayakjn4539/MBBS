---
status: pending
tags: []
subject: Obstetrics
topic: Contracted Pelvis And Cephalopelvic Disproportion
up: 166
---

# Diagnosis of Contracted Pelvis

### Diagnosis of [[Contracted Pelvis]] and [[Cephalopelvic Disproportion]]

#### General Physical Examination
*   **Stature**: A maternal height below 150 cm, and particularly below 145 cm, is a significant high-risk factor that should raise immediate clinical suspicion for a contracted pelvis.
*   **Gait and Posture**: Observe for any gait abnormalities or limps.
*   **Skeletal Deformities**: Assess for spinal deformities like kyphosis or [[Marfan Syndrome|scoliosis]], and other orthopedic problems that could alter the geometry and load-bearing dynamics of the bony pelvis.
*   **Weight**: Check for obesity (high body mass index), which can complicate pelvic evaluation, alter labor mechanics, and increase the risk of disproportion.

#### Abdominal Examination
*   **Purpose**: Used primarily as a screening procedure for cephalopelvic disproportion.
*   **Findings**: Helps detect whether the presenting part (usually the fetal head) is engaged or remains a high floating head above the pelvic brim.
*   **Limitations**: It may be difficult to elicit accurate findings due to a deflexed fetal head, a thick abdominal wall, or an irritable [[uterus]].

#### Clinical Pelvimetry (Internal Examination)
Clinical pelvimetry is the manual bimanual assessment of the [[maternal pelvis]] to evaluate its dimensions, shape, and capacity.

**Timing and Prerequisites**
1.  **Timing**: The assessment is typically performed at any time beyond the 37th week of pregnancy, but is ideally done at the onset of labor, as the physiologic softening of the tissues during this time allows for a more effective evaluation.
2.  **Preparation**: The [[urinary bladder]] and bowel must be empty (a mild laxative may be given the previous night).
3.  **Position**: The patient is placed in the dorsal position.
4.  **Asepsis**: Strict aseptic precautions must be maintained throughout the procedure.

**Technique**
The index and middle fingers of the examining hand are gently introduced into the [[vagina]] to systematically assess the bony landmarks of the true pelvis.

> [!warning] Diagram Alert
> sagittal cross-section of the female pelvis showing the examining fingers measuring the diagonal conjugate from the lower border of the symphysis pubis to the sacral promontory

*Mnemonic to remember the landmarks for pelvic evaluation:* **SPINES**
*   **S**acral promontory
*   **P**ubis (posterior surface)
*   **I**schial spines
*   **N**otch (sacrosciatic)
*   **E**valuation of sidewalls
*   **S**ymphysis to promontory distance (Diagonal conjugate)

| Pelvic Landmark | Normal Finding | Abnormal Finding (Suggestive of Contracted Pelvis) |
| :--- | :--- | :--- |
| **Sacral promontory** | Difficult to feel, or felt with great difficulty. | Easily palpable, indicating a shortened anteroposterior diameter. |
| **Sacral curve** | Smooth, well-hollowed anterior curvature. | Flat or straight, narrowing the pelvic cavity. |
| **Ischial spines** | Smooth and everted, difficult to palpate. | Prominent spines that encroach into the pelvic cavity, diminishing midpelvic space. |
| **Iliopectineal lines** | Smooth contour. | "Beaking" suggestive of a narrow forepelvis (a classic android pelvis feature). |
| **Pelvic sidewalls** | Not easily palpable by sweeping fingers; generally parallel. | Convergent walls. |
| **Posterior surface of symphysis pubis** | Smooth rounded curve. | Presence of angulation. |

**Measurements Assessed**
*   **Diagonal conjugate**: Measured by reaching the sacral promontory with the fingertips while the edge of the examining hand rests against the lower border of the symphysis pubis. 
*   **True conjugate** (*obstetric conjugate*): Cannot be measured directly. It is estimated by subtracting 1.5 to 2 cm from the measured diagonal conjugate.
*   **Posterior sagittal diameter**: Measured directly as the distance from the tip of the coccyx to the midpoint of the line joining the two ischial tuberosities.

#### Testing for Cephalopelvic Disproportion (CPD)
When the fetal head remains nonengaged in late pregnancy or early labor, specific maneuvers are performed during the internal examination to test the relationship between the head and the pelvis. 

**Degrees of Disproportion:**
*   **Moderate Disproportion**: The fetal head can be pushed down slightly, but there is slight overlapping of the parietal bone felt on the under surface of the examiner's fingers. This overlapping is usually by about 0.5 cm (or 1/4 inch), which correlates with the thickness of the symphysis pubis.
*   **Severe Disproportion**: The fetal head cannot be pushed down into the pelvis. Instead, the parietal bone overhangs the symphysis pubis, physically displacing the examiner's fingers.

#### Radiological Assessment and Imaging
While clinical examination is the clinical standard, imaging can provide highly precise measurements in uncertain or complicated scenarios.
*   **CT pelvimetry**: Can be used to assess the pelvic capacity. It is sometimes utilized before attempting a vaginal breech delivery. The fetal radiation dose approaches 1.5 rad but can be reduced with low-exposure techniques.
*   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (MRI)**: Can accurately evaluate the pelvic capacity and provide detailed cross-sectional images without exposing the fetus to ionizing radiation.
*   **Straight X-ray abdomen**: Can occasionally provide complementary information regarding pelvic architecture, though it has largely been replaced by safer or more accurate modalities.

#### Intrapartum Monitoring for Disproportion
*   **[[Partograph]]**: Essential for graphically mapping the progress of labor events against time. It allows for the early diagnosis of dysfunctional labor secondary to unrecognized cephalopelvic disproportion. During labor, mapping helps monitor for adequate uterine contractions and progressive descent of the head to ensure it passes safely through the contracted zone.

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
