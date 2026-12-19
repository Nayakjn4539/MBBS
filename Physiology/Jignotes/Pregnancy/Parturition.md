---
status: pending
tags: []
subject: Physiology
topic: Pregnancy
up: 1072
---

# Parturition

### Definition and Overview
Parturition (commonly known as Labor) is the physiological process of delivering the Fetus, [[Placenta Functions|Placenta]], and Fetal membranes at term through the Vaginal route. 

*   **Normal Duration of Pregnancy:** 40 weeks from the last menstrual period (LMP) or 38 weeks from the day of [[Ovulation]].
*   **[[Abortion]]:** The expulsion of the Fetus and Placenta from the [[Uterus]] before 28 weeks of gestation.
*   **Premature delivery:** Delivery of an infant before 37 weeks of gestation.

### Stages of Labor
The process of Parturition is clinically divided into three distinct stages. The duration of these stages varies depending on whether the mother is a Primigravida (first pregnancy) or a Multipara (has had previous pregnancies).

| Stage | Description | Duration in Primigravida | Duration in Multipara |
| :--- | :--- | :--- | :--- |
| **Stage 1** | **Dilatation of cervix**: Begins with the onset of regular Uterine contractions and ends with complete cervical dilation. | ~16 hours | ~8 hours |
| **Stage 2** | **Expulsion of fetus**: Begins with full cervical dilation and ends with the delivery of the baby. Strong Contraction waves push the baby through the [[Vagina]]. | ~2 hours | ~15 minutes |
| **Stage 3** | **Expulsion of placenta**: Begins immediately after the birth of the baby and involves the delivery of the Placenta, Fetal membranes, and [[The Umbilical Cord\|Umbilical cord]]. | Within 15 minutes | Within 15 minutes |

### Hormonal Regulation of Parturition
Throughout most of the pregnancy, the Uterine smooth muscle (Myometrium) remains relaxed due to the inhibitory effects of [[Progesterone]]. As term approaches, a shift in the hormonal milieu triggers the onset of Labor.

*   **[[Estrogen]] to Progesterone Ratio:** After the 7th month of pregnancy, there is a progressive increase in the ratio of Estrogen to Progesterone. Estrogen increases Uterine excitability and stimulates the synthesis of Oxytocin receptors and [[Prostaglandins]].
*   **[[Oxytocin]]:** Secreted by the maternal Posterior pituitary (and partially by the fetus), it powerfully stimulates the Uterus to contract. Uterine distension and rising Estrogen levels significantly upregulate Oxytocin receptors in the Myometrium near term.
*   **Prostaglandins:** Oxytocin stimulates the Placenta and fetal membranes to produce Prostaglandins. These lipid mediators induce the formation of [[Gap junctions]] in the Myometrium, causing the Uterus to behave as a Functional syncytium capable of highly coordinated, vigorous Uterine contractions.
*   **[[Relaxin]]:** Produced by the Placenta and the [[Ovaries]], this hormone facilitates the softening and dilatation of the Cervix and relaxes the Pelvic ligaments to accommodate fetal passage.
*   **Other Hormones:** Fetal [[Cortisol]] and maternal [[Catecholamines]] also assist in triggering and facilitating Uterine contractions.

**Mnemonic to remember the key hormones driving labor:**
**E**xpect **O**xytocin to **P**roduce **R**esults
*   **E**strogen
*   **O**xytocin
*   **P**rostaglandins
*   **R**elaxin

### Mechanism of Parturition
The transition from a quiescent Uterus to active Labor involves specific mechanical and neuroendocrine changes.

#### 1. Mechanical Changes
*   **[[Differential Diagnosis of Pregnancy|Braxton Hicks contractions]]:** Weak, periodic, and irregular Uterine contractions that occur throughout pregnancy but do not cause cervical dilation.
*   **Active Labor Contractions:** During actual delivery, strong Contraction waves originate from the upper part of the Uterus and sweep downward toward the Cervix. This coordinated movement forces the Fetus through the Cervical canal and Vagina.
*   **Maternal "Bearing Down":** As the reflex strengthens, the mother voluntarily contracts her abdominal muscles, significantly increasing Abdominal pressure and adding mechanical force to push the baby out.

#### 2. The Neuroendocrine Reflex (Parturition Reflex)
The progression of Labor relies on a powerful Positive feedback loop known as the Ferguson reflex.

1.  The descent of the Fetus stretches the Cervix.
2.  [[Mechanoreceptors]] in the Cervix are stimulated.
3.  Afferent nerve impulses travel to the maternal Hypothalamus.
4.  The Hypothalamus triggers the Posterior pituitary to secrete more Oxytocin into the bloodstream.
5.  Oxytocin reaches the Uterus, stimulating the Myometrium to contract more forcefully and releasing Prostaglandins.
6.  Stronger Uterine contractions push the Fetus further down, causing even more cervical stretch, thus continuing the cycle until the Fetus is expelled.

> [!warning] Diagram Alert
> flowchart showing the neuroendocrine parturition reflex positive feedback loop starting from cervical stretch leading to oxytocin release and terminating with increased uterine contractions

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
