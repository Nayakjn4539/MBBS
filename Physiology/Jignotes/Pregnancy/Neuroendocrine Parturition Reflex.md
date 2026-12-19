---
status: pending
tags: []
subject: Physiology
topic: Pregnancy
up: 1073
---

# Neuroendocrine Parturition Reflex
*(Also known as the Ferguson Reflex)*

The parturition reflex is a vital **positive feedback mechanism** that initiates and sustains labor (childbirth). It integrates both neural signals (stretch receptors) and endocrine signals (hormone release) to ensure the forceful expulsion of the [[Human Chorionic Gonadotropin|fetus]].

#### Preparatory Hormonal Changes (Before Labor)
Before the reflex can efficiently trigger labor, the maternal body undergoes significant hormonal shifts:
*   **Shift in Hormone Ratio:** After 7 months of pregnancy, there is a distinct increase in the ratio of [[Estrogen]] to [[Progesterone]].
*   **Estrogen Effects:** 
    *   Increases the concentration of oxytocin receptors on the [[uterus]] (myometrium), making the muscle highly sensitive to oxytocin.
    *   Promotes the synthesis of [[Prostaglandins]] by the placenta.
*   **Progesterone Effects:** Throughout most of the pregnancy, it keeps the uterine smooth muscle relaxed. The relative drop in its influence allows for increased uterine excitability.

*Mnemonic:* **E**strogen **E**xcites (prepares the uterus for labor), **P**rogesterone **P**rotects (prevents premature contractions).

#### Mechanism of the Parturition Reflex
The reflex operates via a continuous **positive feedback loop** that intensifies until the fetus is delivered. 

1. **Stimulus:** The fetal head pushes downwards, causing physical **distension** and **dilatation** of the cervix.
2. **Afferent Pathway:** Stretch receptors in the cervix are activated, sending neural impulses up to the maternal Adrenal Gland.
3. **Endocrine Release:** The hypothalamus signals the posterior pituitary gland (of both the mother and the fetus) to secrete the hormone [[Oxytocin]] into the bloodstream.
4. **Effector Action:** Oxytocin binds to the newly abundant oxytocin receptors on the uterus, stimulating powerful uterine contractions.
5. **Amplification via Local Hormones:** Oxytocin and the mechanical stretch stimulate the placenta to produce and release Prostaglandins.
6. **Enhanced Contractions:** Prostaglandins act locally to stimulate even more vigorous uterine contractions.
7. **Positive Feedback:** The stronger contractions push the fetus deeper into the cervix, causing further cervical dilatation. This sends stronger neural signals to the hypothalamus to release exponentially more Oxytocin.

> [!warning] Diagram Alert
> flowchart showing the positive feedback loop of the neuroendocrine parturition reflex starting from cervical stretch to oxytocin release and uterine contraction

#### Components of the Reflex Arc
| Reflex Component | Anatomical/Physiological Entity |
| :--- | :--- |
| **Sensory Receptors** | Mechanoreceptors/Stretch receptors in the cervix and vaginal wall |
| **Afferent Pathway** | Sensory neural pathways traveling to the hypothalamus |
| **Integrating Center** | Hypothalamus (triggers the posterior pituitary gland) |
| **Efferent Signal** | Oxytocin (hormonal signal traveling via maternal blood) |
| **Effectors** | Uterine smooth muscle (myometrium) and placenta |
| **Final Response** | Vigorous uterine contractions resulting in fetal expulsion |

#### Dynamics of Uterine Contractions
*   **[[Differential Diagnosis of Pregnancy|Braxton Hicks contractions]]:** Weak, irregular, and typically painless uterine contractions that occur throughout pregnancy. They do not cause cervical dilatation.
*   **True Labor Contractions:** Triggered by the parturition reflex. These are strong contraction waves that move from the upper part of the uterus (fundus) down toward the cervix, forcefully pushing the fetus through the cervix and [[vagina]].
*   **Maternal Assistance:** Conscious "bearing down" by the mother increases intra-abdominal pressure, which adds significant physical force to help push the baby out.

#### Clinical Significance
*   **Labor Induction:** Synthetic Oxytocin (such as Pitocin) can be administered intravenously to induce or augment labor if the natural parturition reflex is insufficient or delayed.
*   **Postpartum Hemorrhage Prevention:** Following delivery, the continued release of Oxytocin maintains sustained uterine contractions to compress blood vessels and prevent excessive bleeding.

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
