---
status: pending
tags: []
subject: Obstetrics
topic: Abnormalities Of Placenta And Cord
up: 123
---

# Abnormalities of Umbilical Cord

### Normal Characteristics of the Umbilical Cord
Before understanding the abnormalities, it is essential to know the normal features of the umbilical cord:
*   **Length:** Normal length ranges from 40 to 70 cm. 
*   **Vessel Number:** Typically contains 3 vessels: two umbilical arteries (carrying deoxygenated blood from the fetus to the placenta) and one umbilical vein (carrying oxygenated blood from the placenta to the fetus). The right umbilical vein normally disappears early in embryonic development.
*   **Connective Tissue:** The vessels are surrounded and protected by a gelatinous substance called Wharton's jelly, which prevents compression.
*   **Valves/Folds:** Structural folds within the umbilical vessels are known as the Folds of Hoboken.

---

### Abnormalities of Cord Length

#### 1. Short Umbilical Cord
A cord is considered abnormally short when its length is **< 30 cm**. It can be either an absolute short cord or a "relative" short cord (when a normal-length cord becomes entangled around the fetal neck or body, functionally shortening it).
*   **Clinical Complications:**
    *   Delayed or arrested descent of the fetal presenting part during labor.
    *   Placental abruption (premature separation of the placenta) due to excessive traction as the fetus descends.
    *   [[Inversion of the Uterus#Uterine Inversion|Uterine inversion]] (rarely) during the third stage of labor.
    *   Umbilical cord rupture leading to severe fetal hemorrhage.
    *   Fetal distress and [[hypoxia]] from cord traction.

**Mnemonic to remember complications of a short cord:**
**"SHORT"**
*   **S**eparation of placenta ([[Abruptio placentae]])
*   **H**ypoxia (Fetal distress)
*   **O**bstructed/delayed descent in labor
*   **R**upture of the cord
*   **T**urning inside out (Uterine inversion)

#### 2. Long Umbilical Cord
A cord is considered abnormally long when its length exceeds **100 cm**.
*   **Clinical Complications:**
    *   Increased risk of forming a true knot.
    *   Susceptibility to cord entanglement around fetal parts, most notably forming a nuchal cord (cord around the neck).
    *   High risk of umbilical cord prolapse or cord presentation if the membranes rupture.

---

### Abnormalities of Cord Insertion

#### 1. Battledore Placenta (Marginal Cord Insertion)
*   The umbilical cord inserts directly at the margin/edge of the placental disc rather than the center.
*   **Clinical Significance:** It is generally a benign condition and does not typically affect fetal development. However, during the active management of the third stage of labor, excessive traction on the cord can lead to cord avulsion (tearing).

#### 2. Velamentous Cord Insertion
*   The umbilical cord inserts into the fetal membranes instead of the placental mass. 
*   The umbilical vessels branch out and travel unprotected (lacking Wharton's jelly) through the membranes to reach the placenta.
*   **Clinical Complications:**
    *   **[[Indeterminate Bleeding and Vasa Previa#Vasa Previa|Vasa Previa]]:** This is a critical condition where these unprotected fetal vessels run across the internal cervical os ahead of the fetal presenting part. If the membranes rupture (spontaneously or artificially via amniotomy), these vessels can tear, leading to massive, rapid, and often fatal fetal exsanguination.
    *   Increased risk of cord compression and fetal growth abnormalities.

---

### Abnormalities of Vessel Number

#### Single Umbilical Artery (SUA)
*   The most common vascular anomaly of the umbilical cord, where one umbilical artery (usually the right) either fails to develop or atrophies early in development, leaving a **2-vessel cord** (1 artery, 1 vein).
*   **Clinical Significance:**
    *   Often found as an isolated variant in normal fetuses, but carries a strong association with fetal congenital anomalies.
    *   Commonly linked with cardiovascular, gastrointestinal, and genitourinary defects (e.g., renal agenesis).
    *   Strongly associated with chromosomal aneuploidies, such as Trisomy 18 (Edwards syndrome).
    *   Management involves a detailed targeted fetal anatomy scan and fetal echocardiography.

---

### Structural and Mechanical Abnormalities

#### 1. True Knot of the Umbilical Cord
*   Occurs when the fetus loops through its own cord. It is heavily associated with a long umbilical cord, [[polyhydramnios]], and monoamniotic twin gestation.
*   **Clinical Significance:** If the knot pulls tight (often during fetal descent in labor), it occludes fetal circulation, leading to severe fetal asphyxia and intrauterine fetal demise (IUFD).

#### 2. False Knot
*   These are focal, knob-like protrusions on the surface of the cord.
*   They are merely formed by localized redundancies and kinking of the umbilical vessels or focal accumulations of Wharton's jelly.
*   **Clinical Significance:** None. They do not compromise cord blood flow and are entirely harmless.

#### 3. Umbilical Cord Stricture
*   A focal narrowing of the cord diameter, most commonly seen near the fetal insertion site.
*   Pathologically characterized by the localized absence of Wharton's jelly and extreme stenosis or obliteration of the blood vessels.
*   **Clinical Significance:** Highly lethal; it is a known cause of unexplained stillbirth.

#### 4. Umbilical Cord Hematoma
*   An acute collection of blood within the Wharton's jelly, usually stemming from the spontaneous or traumatic rupture of the umbilical vein.
*   **Clinical Significance:** If the hematoma is large enough, it can physically compress the remaining functioning vessels, precipitating acute fetal distress or fetal death. 

> [!warning] Diagram Alert
> Flowchart detailing the classification of Umbilical Cord Abnormalities into four major branches: Length Anomalies, Insertion Anomalies, Vessel Number Anomalies, and Structural Anomalies, with corresponding subtypes below each branch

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
