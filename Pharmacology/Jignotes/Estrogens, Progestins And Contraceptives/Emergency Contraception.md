---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 317
---

# Emergency Contraception

Emergency contraception (often referred to as the "morning-after pill" or postcoital contraception) is utilized to prevent pregnancy following unprotected intercourse. It should be exclusively reserved for unexpected or accidental exposures, such as condom rupture or sexual assault (rape). It is not recommended for regular use because these regimens have a higher failure rate and produce more adverse side effects compared to regular low-dose combined oral contraceptive pills.

> [!warning] Diagram Alert
> timeline comparing administration windows and efficacy of levonorgestrel, mifepristone, and ulipristal acetate

#### Mechanisms of Action
The primary goals of emergency contraceptive pills are to prevent fertilization and implantation. Depending on the exact timing of the menstrual cycle and the agent used, they act via:
*   **Inhibition of [[ovulation]]**
*   **Altered cervical secretion** (reducing sperm penetration)
*   **Anti-implantation effect** (rendering the endometrium hostile to the [[blastocyst]])

#### Pharmacological Agents and Regimens

**1. Levonorgestrel (LNG)**
*   **Class:** Progestin
*   **Status:** Considered the [[Drugs for Threadworm#Drug of Choice|drug of choice]] for emergency contraception.
*   **Dosing:** A single dose of $1.5\text{ mg}$ taken orally, or divided into two doses taken 12 hours apart. 
*   **Time Window:** Must be administered within 3 days (72 hours) of unprotected intercourse for maximum efficacy.

**2. Ulipristal acetate**
*   **Class:** Selective progesterone receptor modulator (SPRM).
*   **Dosing:** A single tablet of $30\text{ mg}$ (or $30\text{ mcg}$ depending on specific formulation standards, though $30\text{ mg}$ is widely utilized as the standard emergency dose).
*   **Time Window:** Effective up to 5 days (120 hours) after unprotected intercourse. 

**3. [[Corticosteroid Antagonists#Mifepristone|Mifepristone]] (RU 486)**
*   **Class:** Progesterone antagonist / Antiprogestin.
*   **Dosing:** A single oral dose of $600\text{ mg}$ is noted for emergency postcoital use. 
*   **Time Window:** Taken within 72 hours of unprotected intercourse.

**4. Combined Oral Contraceptive Pills (Yuzpe Regimen)**
*   **Class:** [[Estrogen]] and Progestin combination.
*   **Dosing:** 2 pills taken immediately, followed by another 2 pills 12 hours later.

#### Summary of Emergency Contraceptives

| Drug Name | Pharmacological Class | Standard Dosing | Maximum Efficacy Window |
| :--- | :--- | :--- | :--- |
| **Levonorgestrel** | Progestin | $1.5\text{ mg}$ single dose | 3 days (72 hours) |
| **Ulipristal acetate** | Selective progesterone receptor modulator | $30\text{ mg}$ single dose | 5 days (120 hours) |
| **Mifepristone** | Progesterone antagonist | $600\text{ mg}$ single dose | 3 days (72 hours) |
| **Combined Pills** | Estrogen + Progestin | 2 pills STAT + 2 pills at 12 hrs | ASAP after exposure |

> **Mnemonic for Emergency Contraceptive Time Windows:**
> Think **LUM**bering against time:
> *   **L**evonorgestrel = **3 days**
> *   **U**lipristal = **5 days** (The "U" is shaped like the bottom of a '5')
> *   **M**ifepristone = **3 days**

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
