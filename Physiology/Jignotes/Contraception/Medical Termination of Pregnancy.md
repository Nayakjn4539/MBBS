---
status: pending
tags: []
subject: Physiology
topic: Contraception
up: 1094
---
# Medical Termination of Pregnancy

### Methods of Medical Termination of Pregnancy ([[National Family Welfare Program|MTP]])

Medical Termination of Pregnancy (MTP) refers to the intentional induction of [[abortion]] to end a pregnancy. The methods are broadly classified into non-surgical (medical) and surgical approaches.

#### 1. Non-surgical abortion (Medical Methods)
This approach utilizes pharmacological agents to safely terminate the pregnancy without the need for surgery.
*   **Drugs Used:**
    *   **[[Corticosteroid Antagonists#Mifepristone|Mifepristone]]:** A progesterone antagonist. It blocks the effects of [[progesterone]], the hormone essential for maintaining the endometrium and sustaining the pregnancy.
    *   **[[Misoprostol]]:** A prostaglandin E analogue (PGE).
*   **Mechanism of Action:** The administration of Mifepristone followed by Misoprostol induces intense uterine contraction, leading to the detachment and expulsion of the implanted embryo, effectively resulting in abortion.

#### 2. Surgical abortion Methods
Surgical intervention is utilized when medical methods are contraindicated, fail, or based on the gestational age of the pregnancy.
*   **[[Dilatation and curettage]] (D&C):** Involves dilating the cervix and mechanically scraping the lining of the uterine cavity.
*   **[[Medical Termination of Pregnancy (as a measure of population Control)#Suction Evacuation|Suction evacuation]]:** Also known as vacuum aspiration, this involves applying suction to safely empty the [[uterus]].

---

### Indications for MTP
The procedure is legally and medically indicated under specific circumstances to protect the health and rights of the woman. An MTP is indicated if:
*   **Maternal Risk:** The continuation of the pregnancy causes a severe risk to the mother's life or her physical/mental health.
*   **Fetal Anomalies:** There is a substantial risk or suspicion that the baby will be born mentally or physically challenged ([[Obstetric Specimens#Fetal Malformations|fetal malformations]]).
*   **Assault:** The pregnancy occurred in a case of [[rape]].
*   **Contraceptive failure:** The pregnancy is the result of the failure of any contraceptive method used by the couple.

---

### Gestational Timeframes and Regulations
The performance of MTP is strictly regulated by the gestational age of the fetus to ensure maternal safety:
*   **Within 12 weeks of pregnancy:** MTP is usually indicated and safely performed during this first-trimester window.
*   **Between 12 and 20 weeks of pregnancy:** Due to the higher risks of complications, the law requires that **2 doctors** must be present to evaluate and approve the procedure.

> [!warning] Diagram Alert
> Flowchart showing the pharmacological and surgical methods of MTP along with their respective legal timeframes and indications

> **Mnemonic for MTP Indications:** 
> Remember the word **FARM** to recall when an MTP is indicated:
> *   **F**ailure of contraceptives
> *   **A**bnormalities in the fetus (physically or mentally challenged)
> *   **R**ape
> *   **M**aternal health risk (risk to the mother's life)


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
