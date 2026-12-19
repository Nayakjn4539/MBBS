---
status: pending
tags: []
subject: Obstetrics
topic: Contracted Pelvis And Cephalopelvic Disproportion
up: 168
---

# Diagnosis of Cephalopelvic Disproportion

### Diagnosis of Cephalopelvic Disproportion (CPD)

The diagnosis of [[cephalopelvic disproportion]] (CPD) involves a comprehensive evaluation of both the maternal pelvis (the passage) and the fetal presenting part (the passenger) to determine if safe vaginal delivery is possible. 

#### 1. Clinical Pelvic Assessment (Internal Pelvimetry)
Clinical evaluation of the bony pelvis is essential to identify a [[contracted pelvis]] and is best performed under aseptic conditions.
*   **Preparation:** The patient is placed in the dorsal position, and it is ensured that the [[urinary bladder]] and bowel are completely empty.
*   **Procedure:** Two fingers (index and middle) are introduced into the vagina to follow the anterior sacral curvature.
*   **Key Parameters Assessed:**
    *   **Sacral promontory:** In a normal pelvis, it is difficult to feel. If reached, the point at which the bone recedes from the fingers marks the promontory.
    *   **Diagonal conjugate:** Measured from the lower border of the symphysis pubis to the sacral promontory. The true conjugate (or obstetric conjugate) is estimated by subtracting 1.5 to 2 cm from the diagonal conjugate.
    *   **Ischial spines:** Normally smooth and everted. Prominent spines encroach into the pelvic cavity, diminishing the available space in the mid-pelvis.
    *   **Ilio-pectineal lines:** Palpated for any beaking, which is highly suggestive of a narrow fore-pelvis (android feature).
    *   **Pelvic sidewalls:** Sweeping fingers assess for convergence; normally they are not easily palpable unless convergent.
    *   **Posterior surface of the symphysis pubis:** Normally forms a smooth, rounded curve. Any angulation should be noted.

> **Mnemonic:** To remember the key structures evaluated in clinical pelvimetry, use **SIPPI**:
> *   **S**acral promontory (measuring the diagonal conjugate)
> *   **I**schial spines (checking for prominence)
> *   **P**elvic sidewalls (checking for convergence)
> *   **P**osterior surface of the symphysis pubis
> *   **I**lio-pectineal lines (checking for beaking)

> [!warning] Diagram Alert
> sagittal cross-section of the female pelvis demonstrating the measurement of the diagonal conjugate using two examining fingers and its relationship to the true obstetric conjugate

#### 2. Assessment of Fetal-Pelvic Disproportion 
The relationship of the fetal head to the maternal pelvis must be evaluated to confirm if engagement is possible or if structural disparity exists.

**Abdominal Method (Screening Procedure)**
This clinical test estimates the degree of disproportion but can be difficult to elicit if there is a deflexed head, thick abdominal wall, irritable uterus, or a high floating head. The fetal head is pushed down manually toward the pelvic inlet:
*   **Moderate Disproportion:** The head can be pushed down a little, but there is slight overlapping of the parietal bone on the under-surface of the examining fingers. This overlap is typically by 0.5 cm or 1/4 inch, which corresponds to the thickness of the symphysis pubis.
*   **Severe Disproportion:** The head cannot be pushed down into the pelvis at all. The parietal bone overhangs the symphysis pubis, directly displacing the examiner's fingers.

**Bimanual Evaluation Methods**
*   Specific techniques, such as the **Munro-Kerr-Muller method**, are utilized for the clinical bimanual assessment of CPD.

#### 3. Radiological Assessment
When clinical findings are ambiguous, imaging modalities can provide quantitative measurements of the pelvic capacity:
*   **X-ray pelvimetry:** Historically utilized in cases of suspected cephalopelvic disproportion to assess brim contraction and pelvic dimensions.
*   **Advanced Imaging:** Both [[Computed Tomographyscan|computed tomography]] (CT) and [[magnetic resonance imaging]] (MRI) can be used to accurately assess pelvic capacity and provide detailed morphometric data of the pelvis and fetal head.

#### 4. Intrapartum Signs of CPD (During Labor)
The dynamic process of labor can unmask disproportion that was not fully apparent antenatally.
*   **Extreme moulding:** While slight moulding is a beneficial and inevitable process that allows the head to pass through the birth canal, extreme moulding is a hallmark sign of disproportion.
    *   *Grade-1:* Bones touching but not overlapping.
    *   *Grade-2:* Bones overlapping but easily separated.
    *   *Grade-3:* Fixed overlapping of the skull bones.
*   **Misleading Station of the head:** Severe brim contraction can lead to supermoulding and massive caput succedaneum formation. This can mislead the examiner regarding the actual station of the head in the pelvis, making a high, unengaged head falsely appear as if it is descending. Abdominal palpation remains essential to confirm true engagement before any instrumental delivery.
*   **Arrest of labor:** A mapped [[partograph]] may show dysfunctional labor, secondary arrest of dilation, or deep transverse arrest resulting from the pelvic contraction. 
*   **Management Implications:** Uncomplicated minor contractions may undergo a [[trial of labor]] with watchful expectancy and [[oxytocin]] augmentation if uterine contractions are inadequate. Moderate to severe CPD warrants an elective cesarean section.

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
