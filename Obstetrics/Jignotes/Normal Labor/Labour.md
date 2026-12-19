---
status: pending
tags: []
subject: Obstetrics
topic: Normal Labor
up: 77
---

# Labour

### Normal Labor (Eutocia)

Labor is defined as the series of events that take place in the genital organs in an effort to expel the viable products of conception (the [[Human Chorionic Gonadotropin|fetus]], placenta, and fetal membranes) out of the womb through the [[vagina]] into the outer world. 

Normal labor, clinically termed as Eutocia, is a physiological process that must strictly fulfill the following five criteria:
1. **Spontaneous in onset** and occurs at term.
2. With a **vertex presentation**.
3. Proceeds **without undue prolongation**.
4. Culminates in a **natural termination** with minimal aids.
5. Concludes **without having any complications** affecting the health of the mother and/or the baby.

Any deviation from the above definition of normal labor is classified as abnormal labor or Dystocia.

> **Mnemonic for Criteria of Normal Labor: S-V-T-N-C**
> **S**even **V**ery **T**iny **N**ewborns **C**ry
> * **S**pontaneous onset
> * **V**ertex presentation
> * **T**ime (Without undue prolongation)
> * **N**atural termination
> * **C**omplications absent

---

### Causes of Onset of Labor (Physiology of Parturition)

The exact physiology of labor and the mechanisms initiating it are complex and not fully understood in humans, as preparations for labor begin several weeks before the actual onset. The onset is controlled by intricate endocrine signals and paracrine signals emanating from both the mother and the fetus. The major factors contributing to the onset include:

*   **Uterine Stretch Theory:** Mechanical stretching of the cervix and uterine overdistension (e.g., from the growing fetus and [[amniotic fluid]]) stimulate myometrial contractility. This stretch promotes the formation of myometrial gap junctions and increases contraction-associated proteins.
*   **Role of [[Prostaglandins]]:** Prostaglandins (specifically PGE2 and PGF2a) are crucial in the initiation of labor. Their synthesis in the decidua and fetal membranes increases near term, leading to myometrial contraction and cervical ripening (softening and effacement of the cervix).
*   **Role of [[Oxytocin]]:** While maternal serum oxytocin levels may not rise significantly prior to labor, there is a massive upregulation of oxytocin receptors in the myometrium and decidua near term. This dramatically increases the sensitivity of the [[uterus]] to oxytocin, facilitating forceful uterine contractions.
*   **Fetal Hypothalamic-Pituitary-Adrenal Axis:** Signals from the mature fetus also play a role. The fetal [[Adrenal Gland\|hypothalamus]] secretes [[corticotropin-releasing hormone]] (CRH), which stimulates the fetal pituitary to release [[Adrenocorticotropic Hormone|ACTH]], ultimately increasing fetal [[cortisol]] and DHEA-S levels. These hormonal shifts promote placental production of [[estrogen]] over [[progesterone]], triggering the parturition cascade.
*   **Progesterone Withdrawal:** While a systemic drop in progesterone is seen in some animals, humans undergo a "functional" progesterone withdrawal at the level of the myometrial receptors, altering the estrogen-to-progesterone ratio to favor uterine excitability.

> [!warning] Diagram Alert
> Parturition Cascade showing the interaction between fetal endocrine signals, maternal oxytocin, prostaglandin synthesis, and uterine stretch leading to labor onset

---

### Diagnosis of Labor: True Labor Pains vs. False Labor Pains

Accurate diagnosis of labor is critical, especially to differentiate the latent phase of true labor from false labor to avoid unnecessary obstetric interventions. False labor pains are usually caused by stretching of the cervix and irritation of surrounding ganglia as the lower uterine segment forms. 

Table: Differentiating True Labor from False Labor
| Feature | True Labor Pains | False Labor Pains |
| :--- | :--- | :--- |
| **Uterine Contractions** | Regular and rhythmic | Irregular and inconsistent |
| **Intervals** | Progressively decreases | Remains long and constant |
| **Intensity & Duration** | Progressively increases | Remains steady or decreases |
| **Radiation of Pain** | Starts in the lower back and radiates to the abdomen | Dull pain, usually confined to the lower abdomen and groin |
| **Cervical Dilatation & Cervical Effacement** | Progressive | Absent |
| **Show (blood-tinged mucus plug)** | Present | Absent |
| **Effect of [[Sedation]] or Enema** | Not relieved | Discomfort is usually relieved |
| **Formation of Bag of Membranes** | Often present | Absent |

---

### Stages of Labor

Normal labor is a continuous process conventionally divided into four clinical stages:

#### 1. [[Clinical Course of Labor#First Stage of Labor|First Stage of Labor]]
*   **Definition:** Starts from the onset of [[True Labor Pain versus False Labor Pain#True Labor Pain|true labor pain]] and ends with full cervical dilatation (10 cm).
*   **Duration:** Average duration is about 12 hours in primigravidae and 6 hours in multiparae.
*   **Phases:** 
    *   **Latent Phase:** From the perception of true labor pains until the cervix is 3 to 5 cm dilated.
    *   **Active Phase:** Characterized by rapid cervical dilatation progressing to 10 cm. The expected rate of dilatation is at least 1 cm per hour in the active phase.
*   **Physiological Objectives:** Chiefly concerned with the dilatation and cervical effacement to allow the passage of the fetus.

#### 2. [[Clinical Course of Labor#Second Stage of Labor|Second Stage of Labor]]
*   **Definition:** The stage of expulsion of the fetus. It extends from full cervical dilatation to the complete delivery of the fetus.
*   **Mechanism:** Involves classical fetal movements (Engagement, Descent, Flexion, Internal rotation, Crowning, Extension, Restitution, External rotation, and Expulsion) facilitating passage through the [[maternal pelvis]].
*   **Monitoring:** The fetal heart rate should be checked every 15 minutes, or more frequently when the laboring woman is actively pushing. 

#### 3. [[Clinical Course of Labor#Third Stage of Labor|Third Stage of Labor]]
*   **Definition:** The stage of placental expulsion. It encompasses the separation and expulsion of the placenta and the fetal membranes.
*   **Duration:** Normally lasts about 8-9 minutes, but intervals extending beyond 10 minutes double the risk of [[postpartum hemorrhage]].
*   **Clinical Signs:** Characterized by uterine contraction, leading to bleeding amounting to 100-250 mL. It is managed actively using the [[Active Management of Third Stage of Labor]] (AMTSL) to prevent postpartum hemorrhage.

#### 4. [[Stages of Labor#Fourth Stage of Labor|Fourth Stage of Labor]]
*   **Definition:** The observation period strictly following the delivery of the placenta.
*   **Mechanism:** Bleeding from the placental site is arrested by sustained myometrial contraction and myometrial retraction, along with the formation of thrombi in the torn uterine vessels. 
*   **Clinical Focus:** This period typically lasts for 1-2 hours and requires vigilant monitoring of the mother's vital signs and uterine firmness to promptly identify any postpartum hemorrhage or complications.

> [!warning] Diagram Alert
> Graphical representation of the partograph showing cervical dilatation against time, highlighting the latent and active phases of the first stage of labor

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
