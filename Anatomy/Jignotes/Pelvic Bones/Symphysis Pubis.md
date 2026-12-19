---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Bones
up: 677
---

# Symphysis Pubis

### Joint Classification and Formation
* The [[pubic symphysis]] is an articulation formed where the pubic parts of the two hip bones meet anteriorly in the median plane. 
* It is classified functionally and structurally as a secondary cartilaginous joint.

### Articular Surfaces and Structural Features
* **Symphyseal Surface:** The joint is formed by the medial (or symphyseal) surfaces of the body of the pubis on each side.
* **Shape & Texture:** The symphyseal surface is elongated and oval. When denuded of cartilage, the bony surface appears irregular, presenting with small ridges, furrows, or nodular elevations.
* **Intervening Structure:** The two articulating surfaces are firmly united by cartilage and an intervening interpubic disc.
* **Associated Ligaments:** The lower margin of the articulation is rounded off by the *arcuate pubic ligament*, which contributes to the formation of the pubic arch.

> [!warning] Diagram Alert
> sagittal section of the male and female pelvis showing the pubic symphysis and its relations

### Anatomical Position and Orientation
Proper anatomical orientation of the bony pelvis relies heavily on the position of the pubic symphysis:
* **Coronal Alignment:** In the standard anatomical (upright) position, the anterior superior iliac spine (ASIS) and the pubic symphysis lie in the exact same coronal plane. 
* **Horizontal Alignment:** The upper border of the pubic symphysis and the ischial spine are placed such that they lie in the same horizontal plane.

> **Mnemonic:** To remember the coronal alignment, use **ASIS**: **A**nterior **S**uperior **I**liac **S**pine and **S**ymphysis share the **S**ame Coronal Plane.

### Boundaries and Visceral Relations
The pubic symphysis serves as a critical boundary marker for the pelvis and has direct relations with important pelvic organs.

| Region / Structure | Relation to Pubic Symphysis |
| :--- | :--- |
| **Lesser (True) Pelvis** | Forms the anterior bony wall of the lesser pelvic cavity along with the bodies of the pubic bones. |
| **Pelvic Inlet** | The plane of the pelvic inlet (superior aperture) passes from the sacral promontory posteriorly to the upper margin of the pubic symphysis anteriorly. |
| **Pelvic Outlet** | The lower margin of the pubic symphysis and the ischiopubic rami form the anterior boundary of the pelvic outlet. |
| **Pelvic Viscera** | The [[urinary bladder]] is situated immediately behind the pubic symphysis. The peritoneum reflects over the superior surface of the bladder just behind the symphysis. |

### Surface Anatomy and Landmarks
* **Abdominal Planes:** The median vertical plane of the abdomen passes directly through the suprasternal notch and the pubic symphysis.
* **Midinguinal Point:** This important surgical landmark is located exactly midway between the anterior superior iliac spine and the pubic symphysis.
* **Perineal Landmark:** The pubic symphysis is easily palpable and serves as the anterior-most boundary marker for the perineum and the urogenital triangle.

### Biomechanics and Clinical/Forensic Importance
* **Weight Transmission & Stability:** The anterior arch of the bony pelvis acts as a compression strut against medial femoral thrust. The pubic symphysis, along with the sacroiliac and iliolumbar ligaments, strongly resists the tendency of the iliac bones to separate under the loading forces of body weight.
* **Pelvic Fractures:** Severe trauma to the pelvic ring can cause fractures or dislocations that disrupt the pubic symphysis, compromising the stability of the entire pelvis.
* **Forensic Age Estimation:** The ridges, furrows, and nodular elevations on the symphyseal surface vary considerably and predictably with age. Because of these age-related changes, the pubic symphysis is a site of immense forensic interest for determining the age of skeletal remains.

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
