---
status: pending
tags: []
subject: Physiology
topic: Contraception
up: 1090
---

# Emergency Contraception

### Emergency Contraception (Post-Conceptional Intervention)

Emergency contraception is a post-conceptional method of [[family planning]] utilized after unprotected coitus to prevent an unintended pregnancy. 

#### 1. Post coital pill
The most common pharmacological method for emergency post-coital contraception is the administration of specific oral contraceptive pills.

*   **Composition:** Can involve the use of a standard Combined pill (containing synthetic [[estrogen]] and [[progesterone]]) or specific agents like **RU 486** (also known as [[Corticosteroid Antagonists#Mifepristone|Mifepristone]]).
*   **Dosage and Timing:** A double dose of the Combined pill (2 pills) must be administered within **72 hours** (3 days) of unprotected coitus.

| Intervention Type | Composition | Timing | Mechanism of Action |
| :--- | :--- | :--- | :--- |
| **Post coital pill** | Combined pill / RU 486 | Within 72 hours of coitus | 1. Prevents [[implantation]] of the fertilized egg <br> 2. Can be used to induce early [[abortion]] |

#### 2. Mechanism of Action
*   **Altered Endometrium:** Emergency contraceptive pills make the endometrium hyperproliferative or unreceptive, which directly prevents the blastocyst implantation.
*   **Anti-gestational effect:** If fertilization has already occurred, agents like RU 486 block hormonal support, causing the shedding of the endometrium and effectively preventing the pregnancy from progressing.

#### 3. Related Non-Surgical Abortion ([[Physiology/Jignotes/Contraception/Medical Termination of Pregnancy]])
If emergency contraception is not taken within the 72-hour window and implantation occurs, a non-surgical (medical) abortion can be induced. This utilizes a combination of specific drugs to empty the [[uterus]]:
*   **Mifepristone (RU 486):** Acts as a highly effective **Progesterone antagonist**, withdrawing the hormonal support required to maintain the pregnancy.
*   **[[Misoprostol]]:** Acts as a **Prostaglandin E (PGE)** analog.
*   **Combined Effect:** The combination of these two medications causes intense **uterine contraction**, which leads to the expulsion of the embryo and results in a complete abortion.

#### 4. Intrauterine Contraceptive Devices (IUCDs) as Post-Coital Interventions
While generally used for long-term contraception, the insertion of an **[[Family Planning Methods|IUCD]]** (such as a Copper IUCD) can also act as an emergency contraceptive if inserted shortly after unprotected sex. 
*   **Mechanism:** It acts as a foreign body inside the uterus, causing local cellular and biochemical inflammatory reactions in the endometrium that decrease sperm motility and viability, and strongly prevent blastocyst implantation.

> [!warning] Diagram Alert
> flowchart showing the 72-hour timeline of emergency contraception administration post-coitus and its mechanism of action on the endometrium to prevent implantation

#### Mnemonic
To remember the drugs used for post-conceptional intervention / non-surgical abortion:
**"M & M prevents the Mom"**
*   **M** – **Mifepristone** (Blocks Progesterone)
*   **M** – **Misoprostol** (Prostaglandin E - causes contraction)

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
