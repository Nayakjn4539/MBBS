---
status: pending
tags: []
subject: Gynaecology
topic: Displacement Of Uterus
up: 186
---

# Retroflexion of Uterus

### Retroflexion of Uterus (Backward Displacement)

**Retroflexion** and **Retroversion** are types of backward displacement of the uterus. While often used interchangeably, they are anatomically distinct:
*   **Retroversion:** The entire uterus is tilted posteriorly (backwards) in relation to the axis of the [[vagina]]. The angle of version is altered.
*   **Retroflexion:** The body of the uterus is bent backward on the cervix at the level of the internal os. The angle of flexion is altered.

Commonly, both conditions coexist (Retroverted Retroflexed Uterus).

#### Anatomy and Orientation
*   **Normal Position:** The uterus is normally **anteverted** (tilted forward) and **anteflexed** (bent forward). The cervix points backward towards the posterior fornix.
*   **Retroverted Position:** The uterine axis is tilted posteriorly.
    *   **Cervix Position:** The cervix points **anteriorly** (upward and forward) towards the pubic symphysis.
    *   **Uterine Body:** The body of the uterus lies in the **rectovaginal pouch** (Pouch of Douglas) or against the sacrum.

#### Etiology (Causes)
The causes can be classified into mobile (correctable) and fixed (adherent) types.

**1. Mobile Retroversion**
*   **Congenital/Developmental:** Often seen in asthenic women; considered a normal variant in about 15-20% of women.
*   **Acquired:**
    *   **Puerperal:** Laxity of ligaments (Round ligaments) and subinvolution of the uterus following childbirth.
    *   **Prolapse:** Retroversion is the first step in the process of [[uterine prolapse]] (as the uterus aligns with the vaginal axis).
    *   **Tumors:** An anterior uterine fibroid or ovarian tumor pushing the uterus backward.

**2. Fixed Retroversion**
*   **Chronic Pelvic Inflammatory Disease (PID):** Adhesions bind the uterus to the rectum or Pouch of Douglas.
*   **Endometriosis:** Dense adhesions and fibrosis, particularly involving the uterosacral ligaments, pull and fix the uterus posteriorly.

#### Clinical Features
Most cases of mobile retroversion are **asymptomatic**. Symptoms, when present, are often due to associated pathology (e.g., endometriosis, PID) or pelvic congestion.

*   **Symptoms:**
    *   **Chronic Pelvic Pain/Backache:** Often due to pelvic congestion or stretching of the uterine ligaments (uterosacral).
    *   **Dyspareunia:** Deep pain during intercourse (collision dyspareunia), especially if the ovaries are prolapsed into the Pouch of Douglas.
    *   **Dysmenorrhea:** Congestive dysmenorrhea may occur due to venous stasis.
    *   **Menstrual Disturbances:** Menorrhagia (excessive bleeding) may be associated with increased surface area or congestion.
    *   **Infertility:** Rarely a direct cause. May be due to:
        *   Cervix pointing away from the seminal pool in the posterior fornix.
        *   Associated tubal blockage or endometriosis.

#### Diagnosis
*   **Bimanual Pelvic Examination:**
    *   **Inspection:** On speculum examination, the cervix is often seen pointing anteriorly.
    *   **Palpation:**
        *   The anterior fornix feels empty.
        *   The body of the uterus is felt through the **posterior fornix**.
        *   The cervix points upward and forward; the **posterior lip** of the cervix is encountered first.
        *   Differentiation from a posterior adnexal mass (e.g., ovarian cyst, fibroid) is crucial. In retroversion, the mass is continuous with the cervix and moves with it.
*   **Uterine Sound:**
    *   Passed to determine the direction of the uterine cavity.
    *   **Precaution:** In retroversion, the sound must be guided posteriorly. If guided anteriorly (as for a normal uterus), there is a high risk of **uterine perforation**.
*   **Ultrasound:**
    *   **Transvaginal Sonography (TVS):** Confirms the position and excludes other pathologies (e.g., fibroids, endometriosis).

> [!warning] Diagram Alert
> Sagittal view comparing Anteverted vs. Retroverted Uterus showing the axis angles

#### Complications in Pregnancy
*   **Retroverted Gravid Uterus:**
    *   Usually, the uterus corrects itself (spontaneous restitution) by 12 weeks of gestation.
    *   **Incarceration:** Rarely, the uterus fails to rise out of the pelvis, becoming trapped (incarcerated) below the sacral promontory.
    *   **Retention of Urine:** The cervix is displaced anteriorly and superiorly, compressing the [[urethra]] against the pubic symphysis, leading to acute urinary retention.
    *   **Abortion:** Potential risk if incarceration occurs or due to associated defective implantation environment.

#### Management

**1. Asymptomatic Cases**
*   **No treatment** is required. Reassurance is sufficient.

**2. Symptomatic Mobile Retroversion**
*   **Pessary Test:** A **Hodge** or **Smith pessary** can be inserted to manually correct and maintain the uterus in an anteverted position. If symptoms (e.g., backache) are relieved, the retroversion is the likely cause, and surgery may be considered.
*   **Surgery (Ventrosuspension):** Indicated if the pessary test is positive or for deep dyspareunia.
    *   **Modified Gilliam’s Operation:** Shortening of the round ligaments to pull the uterus forward.
    *   **Baldy-Webster Operation:** Another technique involving round ligaments.
    *   **Laparoscopic Ventrosuspension:** Minimally invasive tightening of round ligaments.

**3. Fixed Retroversion**
*   Treatment focuses on the underlying cause (e.g., **Endometriosis** or **PID**).
*   **Adhesiolysis:** Surgical release of adhesions to mobilize the uterus.

#### Mnemonics
**To remember the position of the cervix in retroversion:**
*   **"RAP"**: **R**etroversion -> **A**nterior **P**ointing Cervix. (Normally it points Posteriorly).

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
