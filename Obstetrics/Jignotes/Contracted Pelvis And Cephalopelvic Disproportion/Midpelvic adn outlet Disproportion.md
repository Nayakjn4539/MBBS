---
status: pending
tags: []
subject: Obstetrics
topic: Contracted Pelvis And Cephalopelvic Disproportion
up: 171
---

# Midpelvic adn outlet Disproportion

### Midpelvic Contraction and Outlet Disproportion

#### Definition and Anatomical Boundaries
*   **Midpelvis**: The area situated between the plane of greatest pelvic dimensions and the plane of least pelvic dimensions. It is bounded dorsally by the sacrum and laterally by the sacrospinous ligaments. The plane of least pelvic dimension is considered the narrowest plane of the [[maternal pelvis]].
*   **Pelvic Outlet**: Consists of the anatomical outlet and the obstetric outlet. It is formed anteriorly by the lower border of the symphysis pubis, posteriorly by the tip of the coccyx, and laterally by the ischial tuberosities.

> [!warning] Diagram Alert
> sagittal and inferior views of the maternal pelvis showing the midpelvic plane, pelvic outlet, ischial spines, and ischial tuberosities

#### Normal Measurements vs. Contracted Dimensions

| Pelvic Level | Parameter | Normal Measurement | Criteria for Contraction / Disproportion |
| :--- | :--- | :--- | :--- |
| **Midpelvis** | Transverse diameter / Interischial spinous diameter | 10.5 cm | Suspicion of contraction if < 10 cm; definite contraction if < 8 cm. |
| **Midpelvis** | Anteroposterior diameter | 11.5 cm | Generally diminished if the sacrum is straightened or anteriorly displaced. |
| **Midpelvis** | Posterior sagittal diameter | 5 cm | - |
| **Midpelvis** | Sum of Interspinous diameter + Posterior sagittal diameter | 15.5 cm (10.5 + 5) | Contraction likely if the sum falls to ≤ 13.5 cm. |
| **Pelvic Outlet**| Anteroposterior diameter | 13 cm | Severely diminished in structural deformities like a Kyphotic pelvis. |
| **Pelvic Outlet**| Transverse diameter / Bituberous diameter | 11 cm | A narrow subpubic angle restricts the transverse capacity, leading to pelvic funneling. |

*Mnemonic to remember Midpelvic Contraction Criteria:*
**10 - 8 - 13.5 Rule**
*   Under **10** cm: Suspect contraction.
*   Under **8** cm: Definite contraction.
*   Sum under **13.5** cm: Combined diameter contraction.

#### Clinical Assessment
*   **Ischial Spines**: Sweeping the fingers vaginally evaluates the spines. They are normally smooth and everted. In a contracted midpelvis, they are prominent and significantly encroach upon the cavity, diminishing available space.
*   **Ilio-pectineal lines**: Evaluated for "beaking" which suggests a narrow fore-pelvis, highly characteristic of an android pelvis.
*   **Sacrum**: Normally curved. In conditions resulting in a Kyphotic pelvis, the sacrum becomes narrow, straight, and tilted forward in its lower portion, resulting in extreme pelvic funneling.
*   **Symphysis Pubis**: The posterior surface should form a smooth rounded curve; angulations indicate diminished AP diameters.

#### Impact on Labor and Delivery
*   **Deep Transverse Arrest**: A major complication of midpelvic contraction. The fetal head descends but fails to undergo internal rotation, arresting at the level of the ischial spines with the sagittal suture remaining in the transverse diameter. This is frequently observed in an android pelvis or anthropoid pelvis.
*   **Fetal Head Moulding**: As the fetal head encounters disproportion, significant moulding occurs. Extreme moulding and pronounced caput formation can severely mislead the clinician regarding the true station of the head.

#### Management of Midpelvic Contraction and Outlet Disproportion
The approach heavily depends on the severity of the contraction and the progression of labor dynamics.

*   **Elective Cesarean Section**:
    *   Strictly indicated when there is contraction of *both* the transverse diameter and the anteroposterior diameter of the midpelvic plane.
    *   Preferred if minor contractions are complicated by additional risk factors (e.g., malpresentation, fetal distress).
    *   Mandatory if deep transverse arrest occurs and the vertex remains above the +2 station, or if attempts at vaginal delivery fail.
    *   Also the primary safe mode of delivery in extreme skeletal deformities like a Kyphotic pelvis or Robert's pelvis.
*   **[[Trial of Labor]] / Vaginal Delivery**:
    *   Allowed in otherwise uncomplicated cases with only minor contraction, utilizing watchful expectancy.
    *   Depends critically on the "give" of the maternal pelvis and safe moulding of the fetal head to allow passage.
    *   **[[Partograph]]**: Essential to continuously map labor progress to detect dysfunctional labor early.
    *   **[[Oxytocin]]**: May be cautiously utilized to augment labor if uterine contractions are deemed inadequate, provided severe disproportion has been ruled out.
*   **Instrumental Vaginal Delivery**:
    *   In the presence of an adequate station and complete cervical dilation, delivery may be carefully accomplished via obstetric forceps or ventouse.
    *   **Deep Episiotomy**: Crucial when delivering the fetal head through a narrow pubic arch to prevent extensive perineal injuries.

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
