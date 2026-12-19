---
status: pending
tags: []
subject: Obstetrics
topic: Fetal Skull And Maternal Pelvis
up: 61
---

# Pelvic Planes and Diameters

### Pelvic Planes and Pelvic Diameters

The [[maternal pelvis]] is structurally divided into the false pelvis (above the pelvic brim) and the true pelvis (below the pelvic brim). The true pelvis is the bony canal through which the fetus must pass during labor and is obstetrically significant. It is divided into three main planes: the pelvic inlet, the pelvic cavity, and the pelvic outlet.

### 1. Pelvic Inlet (Brim)
The pelvic inlet separates the false pelvis from the true pelvis. It is roughly circular or elliptical in females (gynecoid pelvis) and heart-shaped in males (android pelvis).

| Diameter | Description | Measurement (approx.) |
| --- | --- | --- |
| **Anatomical conjugate (True conjugate)** | Distance from the midpoint of the sacral promontory to the prominent upper margin of the symphysis pubis. | 11 cm |
| **Obstetric conjugate** | Distance from the midpoint of the sacral promontory to the most prominent posterior inner surface of the symphysis pubis. It is the **shortest anteroposterior diameter** of the inlet. | 10.0 - 10.5 cm |
| **Diagonal conjugate** | Distance from the lower margin of the symphysis pubis to the midpoint of the sacral promontory. This is the **only anteroposterior diameter that can be measured clinically** via a vaginal examination. | 12 cm |
| **Transverse diameter** | The greatest distance between the iliopectineal lines of either side. | 13 cm |
| **Oblique diameter** | Extends from the sacroiliac joint of one side to the opposite iliopectineal eminence. | 12 cm |

*Mnemonic to remember the sequence of AP diameters of the inlet (from superior-most to inferior-most at the pubic symphysis):* 
**TOD** -> **T**rue (11 cm), **O**bstetric (10.5 cm), **D**iagonal (12 cm). 
*(Note: An obstetric conjugate measuring less than 10 cm is considered a [[contracted pelvis]] and serves as a critical threshold for a [[trial of labor]]).*

### 2. Pelvic Cavity (Midpelvis)
The pelvic cavity is the most spacious part of the true pelvis, extending from the pelvic inlet down to the pelvic outlet. It is bounded anteriorly by the posterior surface of the symphysis pubis, posteriorly by the sacrum, and laterally by the fused ilium and ischium. The plane of greatest pelvic dimension passes through the middle of the posterior surface of the symphysis pubis and the junction between the 2nd and 3rd sacral vertebrae.

| Diameter | Description | Measurement (approx.) |
| --- | --- | --- |
| **Anteroposterior diameter** | From the middle of the posterior surface of the symphysis pubis to the junction of the 2nd and 3rd sacral vertebrae. | 12 cm |
| **Transverse diameter** | Distance across the widest part of the pelvic cavity. | 12 cm |

*Because the AP and transverse diameters are equal, the pelvic cavity is almost perfectly circular.*

### 3. Pelvic Outlet
The pelvic outlet represents the lower boundary of the true pelvis. It is clinically and anatomically divided into the **anatomical outlet** and the **obstetric outlet**. 

#### The Obstetric Outlet
This is the functional segment bounded above by the **plane of least pelvic dimension** (midpelvic plane) and below by the anatomical outlet. The plane of least pelvic dimension is crucial because it represents the narrowest section of the pelvic canal.

| Diameter | Description | Measurement (approx.) |
| --- | --- | --- |
| **Anteroposterior diameter** | From the lower border of the symphysis pubis to the tip of the sacrum (5th sacral vertebra). | 11.5 cm |
| **Transverse diameter (Interspinous diameter)** | Distance between the tips of the two ischial spines. | 10 cm |

*Clinical Pearl:* The **Interspinous diameter** is the **smallest diameter of the entire true pelvis**. It is the most important diameter during labor, as it dictates whether the fetal head can safely undergo internal rotation and descent.

#### The Anatomical Outlet
A lozenge-shaped area bounded anteriorly by the lower border of the symphysis pubis, laterally by the ischiopubic rami and ischial tuberosities, and posteriorly by the tip of the coccyx.

| Diameter | Description | Measurement (approx.) |
| --- | --- | --- |
| **Anteroposterior diameter** | From the lower border of the symphysis pubis to the tip of the coccyx. | 13 cm (with the coccyx pushed back during delivery) |
| **Bituberous diameter (Intertuberous diameter)** | Distance between the inner borders of the ischial tuberosities. | 11 cm |

---

### Important Obstetric Concepts Related to the Pelvis

#### Pelvic Axis
- **Anatomical axis (Curve of Carus)**: An imaginary curved line joining the center points of the anteroposterior diameters of the inlet, cavity, and outlet. 
- **Obstetric axis**: The actual J-shaped path followed by the fetal head during its descent and expulsion through the birth canal.

#### Waste Space of Morris
- **Definition**: It is the unutilized space directly under the symphysis pubis when the subpubic angle is abnormally narrow.
- **Clinical Significance**: Typically seen in an **android pelvis** (a male-type pelvis). The narrow pubic arch forces the descending fetal head backwards toward the posterior half of the pelvis, preventing it from utilizing the full anterior space. This significantly increases the risk of deep transverse arrest or outlet dystocia.

#### Dystocia Dystrophia Syndrome
- Primarily associated with an **android pelvis**.
- Characterized by maternal features such as a stocky build, obesity, male hair distribution, subfertility, and irregular menstrual periods. 
- During labor, there is a high incidence of [[uterine inertia]], occipitoposterior position, and deep transverse arrest due to the unfavorable pelvic shape.

> [!warning] Diagram Alert
> midsagittal section of the maternal pelvis showing the planes of the inlet, cavity, and outlet, along with the true, obstetric, and diagonal conjugates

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
