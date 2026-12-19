---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 279
---

# Mention the natural family planning methods

### Natural Family Planning Methods

Natural family planning methods are fertility-regulating practices that rely on the physiological signs of the menstrual cycle to identify the fertile and infertile phases. Couples either avoid intercourse or use barrier methods during the fertile phase to prevent conception. 

**Mnemonic to remember the methods:** 
*<u>C</u>ats <u>A</u>lways <u>L</u>ike <u>B</u>eing <u>C</u>uddled <u>R</u>ight & <u>S</u>afe*
*   **C**oitus interruptus
*   **A**bstinence
*   **L**actational Amenorrhea Method (LAM)
*   **B**asal Body Temperature (BBT)
*   **C**ervical Mucus (Billings) Method
*   **R**hythm (Calendar/Safe Period) Method
*   **S**ymptothermic Method

#### 1. Sexual Abstinence
*   **Principle:** Complete avoidance of sexual intercourse.
*   **Characteristics:** It is the *only method* of birth control that is completely (100%) effective. 
*   **Drawbacks:** It is practically difficult, amounts to repression of natural forces, and may lead to temperamental changes or psychological stress.

#### 2. Coitus Interruptus (Withdrawal Method)
*   **Principle:** The oldest method of voluntary fertility control. The male withdraws his penis from the vagina just prior to ejaculation, attempting to prevent the deposition of semen.
*   **Drawbacks:** High failure rate (Pearl index around 18 to 25 per 100 woman-years) because the pre-coital secretions of the male may contain viable sperms, and a single drop of semen is sufficient to cause pregnancy. It also requires immense self-control.

#### 3. Safe Period (Rhythm or Calendar Method)
*   **Principle:** Based on the biological fact that ovulation typically occurs 12 to 16 days before the onset of the next menstruation.
*   **Calculation Rules:**
    *   **First day of fertile period** = Length of shortest cycle minus 18 days.
    *   **Last day of fertile period** = Length of longest cycle minus 10 days.
*   **Drawbacks:** It cannot be effectively used by women with irregular cycles and is not applicable during the postnatal period. It requires compulsory abstinence for almost half the month (often called *"programmed sex"*). It has a high failure rate (9 per 100 woman-years). 

> [!warning] Diagram Alert
> A circular flowchart detailing a 28-day menstrual cycle, marking days 1-7 as infertile/menstruation, days 8-21 as the fertile window, and days 22-28 as the safe post-ovulatory period

#### 4. Basal Body Temperature (BBT) Method
*   **Principle:** Relies on identifying the physiological rise in resting body temperature by **0.3°C to 0.5°C** at the time of ovulation. 
*   **Mechanism:** The temperature spike is mediated by the increased production of *progesterone*. 
*   **Practice:** The temperature must be measured every morning before getting out of bed. Intercourse is deemed safe only in the post-ovulatory infertile period, starting 3 days after the temperature rise until menstruation begins.

#### 5. Cervical Mucus Method (Billings or Ovulation Method)
*   **Principle:** Dependent on tracking changes in the characteristics of cervical mucus throughout the cycle.
*   **Pre-Ovulation & Ovulation:** Mucus becomes watery, clear, smooth, slippery, and profuse—resembling *raw egg white*. 
*   **Post-Ovulation:** Under the influence of progesterone, the mucus thickens and significantly decreases in quantity. 

#### 6. Symptothermic Method
*   **Principle:** This is a combination of three methods: the temperature (BBT) technique, the cervical mucus technique, and the calendar technique.
*   **Advantage:** It is considered *more effective* than the Billings method alone because if a woman cannot clearly interpret one sign (like mucus), she can "double-check" using the other signs (like temperature).

#### 7. Lactational Amenorrhea Method (LAM)
*   **Principle:** Exclusive breastfeeding delays the return of ovulation and prolongs postpartum amenorrhea. 
*   **Efficacy Timeline:** It provides reliable protection *only up to 6 months* postpartum, provided the mother is exclusively breastfeeding and her menstruation has not yet returned. Once menstruation resumes, lactation offers no reliable protection.

### Summary Table: Natural Family Planning Methods

| Method | Core Mechanism | Effectiveness / Pearl Index | Major Limitation |
| :--- | :--- | :--- | :--- |
| **Abstinence** | Complete avoidance of sex | 100% effective | Psychologically challenging |
| **Coitus Interruptus** | Withdrawal before ejaculation | Failure rate: 18-25 per HWY | High risk from pre-ejaculatory fluid |
| **Calendar (Rhythm)** | Abstinence during calculated fertile days | Failure rate: 24 per HWY | Useless in irregular menstrual cycles |
| **BBT Method** | Tracking post-ovulation temperature spike (0.3-0.5°C) | Moderate | Requires strict morning discipline |
| **Billings Method** | Tracking "egg-white" cervical mucus | Moderate | Requires high motivation to assess daily |
| **Symptothermic** | Combines BBT, Mucus, and Calendar methods | High among natural methods | Complex to learn and track |
| **LAM** | Postpartum prolactin suppresses ovulation | Very high (in first 6 months) | Time-limited (max 6 months) |

***Clinical Relevance:*** 
Natural family planning demands immense discipline and a solid understanding of sexuality, making it unsuitable for everyone. Furthermore, unlike barrier methods (such as condoms), **natural methods offer zero protection against Sexually Transmitted Infections (STIs) or HIV.** However, they are highly valuable for couples who refuse modern contraceptives due to religious beliefs or medical contraindications to hormones and IUDs.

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
