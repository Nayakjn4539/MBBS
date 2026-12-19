---
status: pending
tags: []
subject: Obstetrics
topic: Complicated Labor-Malposition And Malpresentation
up: 180
---

# diagnosis of Breech Presentation

### Definition and Incidence
A [[Breech presentation]] is a type of malpresentation where the podalic pole of the fetus (buttocks or lower limbs) occupies the lower segment of the uterine cavity and presents at the pelvic brim. It is the most common malpresentation, occurring in approximately 3% of all pregnancies at term. 

The denominator for a Breech presentation is the Sacrum. 

### Types of Breech Presentation
Depending on the attitude of the fetal lower limbs, a Breech presentation can be classified into three main varieties:

| Type of Breech | Incidence | Attitude of Lower Limbs | Presenting Part |
| :--- | :--- | :--- | :--- |
| **Frank breech** (Incomplete) | ~70% | Flexed hips and extended knees | Buttocks |
| **Complete breech** | ~20% | Flexed hips and flexed knees | Buttocks |
| **Footling breech** (Incomplete) | Rare | Extended hips and extended knees | One or both feet |

> [!warning] Diagram Alert
> different types of breech presentations including frank complete and footling configurations

### Clinical Diagnosis

#### 1. Abdominal Examination (Leopold maneuvers)
The diagnosis can typically be made by systematic abdominal palpation using the four Leopold maneuvers:
*   **Fundal grip (First grip):** A hard, globular, and freely ballotable mass (the fetal head) is palpable at the upper pole of the uterine cavity.
*   **Lateral grip (Second grip):** The smooth, curved, firm back is felt on one side, while small, irregular, knob-like parts (fetal limbs) are felt on the contralateral side.
*   **Pawlik's grip (Third grip) & Deep pelvic grip (Fourth grip):** A broad, soft, and irregular mass (the fetal buttocks) is palpated at the lower uterine pole, overlying the pelvic inlet. 

#### 2. Auscultation
Because the fetal head is located in the upper uterus, the Fetal heart sounds (FHS) are best auscultated higher up on the maternal abdomen, usually above the level of the umbilicus, depending on the position of the fetal back.

### Vaginal Examination
In early labor, the presenting part may be high. Once labor progresses and the cervix dilates, the presenting parts can be distinctly palpated. 
*   **Key Palpatory Findings:** The soft fetal buttocks, the hard Sacrum, the Ischial tuberosities, and sometimes the feet or anus can be felt. 
*   **Meconium Staining:** The examining finger may be stained with thick Meconium due to pressure exerted on the fetal abdomen during descent.

**Differential Diagnosis on Vaginal Examination:**
A Breech presentation is most commonly confused with a face presentation. They can be distinguished by the following anatomical landmarks:
*   **In Breech presentation:** The anus and the two Ischial tuberosities lie in a straight line. There is no sucking reflex, and Meconium is frequently present on the examining finger.
*   **In Face presentation:** The mouth and the two malar eminences form a triangle (not in a line). The mouth may exhibit a sucking effect, hard alveolar margins are palpable, and there is an absence of Meconium staining.

### Radiological Diagnosis

#### 1. [[Ultrasonography]] (USG)
USG is the most informative modality and the gold standard for confirming the diagnosis, especially in a primigravida with an engaged Frank breech, a tense abdominal wall, or an irritable uterus. 

*Mnemonic to remember the utility of USG in breech diagnosis:* **C-PAW-AA**
*   **C**onfirms clinical diagnosis and the exact type of breech (complete vs. incomplete).
*   **P**lacental localization (to rule out placenta previa).
*   **A**mniotic fluid assessment (estimation of liquor volume, crucial if External cephalic version is planned).
*   **W**eight and Gestational Age (assesses biparietal diameter and approximate fetal weight to rule out macrosomia).
*   **A**ttitude of the fetal head (distinguishes between a flexed head and a hyperextended head, which is vital for mode of delivery decisions).
*   **A**nomalies (detects any fetal congenital abnormality or congenital anomalies of the uterus).

#### 2. CT and MRI
Computed Tomography (CT) and Magnetic Resonance Imaging (MRI) can be utilized to accurately assess the maternal pelvic capacity and rule out feto-pelvic disproportion, particularly if a vaginal breech delivery is being considered.

### Positions
Since the Sacrum is the denominator, there are four standard positions:
1.  **Left sacro-anterior (LSA):** The most common position.
2.  **Right sacro-anterior (RSA)**.
3.  **Right sacro-posterior (RSP)**.
4.  **Left sacro-posterior (LSP)**.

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
