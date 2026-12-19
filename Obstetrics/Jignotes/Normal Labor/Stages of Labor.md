---
status: pending
tags: []
subject: Obstetrics
topic: Normal Labor
up: 79
---

# Stages of Labor

### Normal Labor (Eutocia)
Labor is defined as the series of events taking place in the genital organs in an effort to expel the viable products of conception ([[Human Chorionic Gonadotropin|fetus]], placenta, and fetal membranes) out of the womb through the [[vagina]] into the outer world. 

Normal Labor or **Eutocia** is diagnosed when it fulfills the following strict criteria:
*   **Spontaneous in onset** and occurs at term.
*   **Vertex presentation** of the fetus.
*   **Without undue prolongation**.
*   **Natural termination** with minimal aids.
*   **Without complications** affecting the health of the mother or the baby.

Any deviation from these criteria falls under the category of Abnormal Labor or Dystocia.

The process of labor is anatomically and physiologically divided into four distinct stages.

---

### First Stage of Labor
The [[Clinical Course of Labor#First Stage of Labor|First Stage of Labor]] begins with the onset of regular, true labor pains and ends with the full cervical dilatation (approximately 10 cm). 

*   **Duration:** The average duration is about 12 hours in primigravidae and 6 hours in multiparae.
*   **Primary Functions:** This stage is chiefly concerned with the dilatation and effacement of the uterine cervix. 

This stage is functionally divided into two phases:

| Phase | Description | Key Characteristics |
| :--- | :--- | :--- |
| **Latent Phase** | The early period of labor where the cervix undergoes major connective tissue changes. | Starts from the perception of true labor pains and lasts until the cervix is 3 to 5 cm dilated. |
| **Active Phase** | The period associated with the most rapid rate of cervical opening. | Progresses from 3-5 cm up to 10 cm (full dilatation). The normal progression rate is generally at least 1 cm/hour. |

#### Key Physiological Changes
*   **Cervical Dilatation:** The progressive opening of the cervical os (both internal and external), measured in centimeters, ultimately reaching 10 cm. 
*   **Cervical Effacement:** The process by which the muscular fibers of the cervix are pulled upwards and merge with the lower uterine segment. It is clinically described as the shortening of the endocervical canal and expressed as a percentage (e.g., 50%, 100% when paper-thin). In a primigravida, effacement usually precedes dilatation; in a multigravida, they occur simultaneously.

> [!warning] Diagram Alert
> line graph showing the friedman curve illustrating the latent phase and the steep active phase of cervical dilatation over time

---

### Second Stage of Labor
The [[Clinical Course of Labor#Second Stage of Labor|Second Stage of Labor]] is the stage of fetal expulsion, beginning at full cervical dilatation and ending with the complete delivery of the fetus. 

*   **Clinical Presentation:** As the fetal head descends, it stretches the [[perineum]]. During each uterine contraction, the vulval opening becomes circular. 
*   **Crowning:** This occurs when the maximum diameter of the fetal head (the biparietal diameter) stretches the vulval outlet, preventing the head from receding even after the uterine contraction passes off. 

#### Mechanism of Normal Labor
During the Second Stage of Labor, the fetal head and trunk execute a series of positional changes to adapt to the [[maternal pelvis]]. In the common occipitoolateral position or oblique occipitoanterior position, the principal movements occur in the following sequence:

1.  **Engagement**
2.  **Descent**
3.  **Flexion**
4.  **Internal Rotation**
5.  **Crowning**
6.  **Extension** (Birth of the head)
7.  **Restitution**
8.  **External Rotation**
9.  **Expulsion of the trunk**

*Mnemonic to remember the Mechanism of Labor:*
**E**very **D**arn **F**ool **I**n **E**gypt **E**ats **R**aw **E**ggs 
(*Engagement, Descent, Flexion, Internal rotation, Extension, External rotation/Restitution, Expulsion*)

> [!warning] Diagram Alert
> sequence of illustrations depicting the cardinal movements of the fetal head through the maternal pelvis

---

### Third Stage of Labor
The [[Clinical Course of Labor#Third Stage of Labor|Third Stage of Labor]] begins immediately after the expulsion of the fetus and ends with the delivery of the placenta and the fetal membranes. 

*   **Duration:** The average duration is approximately 15 minutes.
*   **Blood Loss:** Normal physiological blood loss during this stage ranges from 100 to 250 mL.

#### Placental Separation
Separation is initiated by a marked reduction in the uterine surface area of the placental site following the birth of the baby. The inelastic placenta shears off its attachment through the deep spongy decidual layer. There are two classic mechanisms of separation:
1.  **Schultze mechanism (Central):** The placenta separates from the center first, forming a retroplacental clot, and the fetal surface appears first at the vulva.
2.  **Mathews-Duncan mechanism (Marginal):** The placenta separates from the periphery, causing immediate vaginal bleeding, and the maternal surface appears first.

#### Hemostasis
Bleeding at the placental site is rapidly controlled by:
*   Effective myometrial contraction and retraction, which compresses the traversing blood vessels. This mechanical occlusion is aptly termed the **"living ligature"**.
*   Subsequent local [[thrombosis]] within the torn vessels.

---

### Fourth Stage of Labor
The [[Stages of Labor#Fourth Stage of Labor|Fourth Stage of Labor]] is defined as the immediate post-delivery observation period, lasting for at least 1 hour after the expulsion of the afterbirth.

*   **Purpose:** Because the likelihood of significant [[postpartum hemorrhage]] is greatest immediately after delivery, the mother requires continuous supervision to ensure normal physiological adaptation and proper uterine involution.
*   **Monitoring Parameters:** The medical team must closely monitor the maternal pulse, [[blood pressure]], the contractile behavior of the [[uterus]] (ensuring it is hard and well-contracted), and any signs of abnormal vaginal bleeding. Once stability is confirmed, the patient is transferred to the postpartum ward.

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
