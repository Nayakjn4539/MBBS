---
status: pending
tags: []
subject: Obstetrics
topic: Population Dynamics And Control Of Conception
up: 261
---

# Contraception in the Puerperium

**General Principles and Timing**
The choice of postpartum contraception depends largely on the mother's breastfeeding status and the specific medical eligibility criteria for each method. Appropriate counseling ensures couples can make an informed choice to space or limit pregnancies. 

**The "Rule of 3" for Postpartum Contraception Initiation:**
*   **Non-breastfeeding or partially breastfeeding women:** Initiate at **3 weeks** after delivery.
*   **Exclusively breastfeeding women:** Initiate at **3 months** after delivery.

**Methods Safe from Day 1 of Delivery**
Certain contraceptives can be initiated immediately from the first day of the puerperium without adverse effects on lactation or significantly increasing the risk of thrombosis. 
*   **[[Centchroman]]** (Non-steroidal oral contraceptive)
*   **Progesterone-only pills** (POPs or Minipills)
*   **Progesterone implants**

*Mnemonic to remember Day 1 postpartum contraceptives:* **CPR**
*   **C** - Centchroman
*   **P** - Progesterone-only pills
*   **R** - p**R**ogesterone implants

> [!warning] Diagram Alert
> Flowchart depicting the timeline for initiation of various postpartum contraceptive methods based on breastfeeding status

**Hormonal Methods**
**1. [[Combined Oral Contraceptives]] (COCs)**
*   **Risks:** Estrogen-containing pills can decrease breast milk production and significantly increase the risk of venous thrombosis in the early postpartum period. 
*   **Absolute Contraindication:** COCs are absolutely contraindicated at less than 21 days (3 weeks) postpartum.
*   **Non-breastfeeding women:** Can start at $\ge$ 3 weeks postpartum, though ideally initiated at 6 weeks.
*   **Exclusively breastfeeding women:** Can start at $\ge$ 6 weeks postpartum, but ideally delayed until $\ge$ 6 months.

**2. Progestogen-Only Contraception**
*   **Progesterone-only pills (Minipills):** These are the preferred oral contraceptives for lactating mothers as they do not suppress [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]] and are safe from day 1.
*   **Depot Medroxyprogesterone Acetate (DMPA):** This injectable steroid is safe for lactating mothers as it does not have the adverse effects of estrogen and is typically initiated at 6 weeks postpartum.

**Intrauterine Contraceptive Devices (IUCDs)**
The insertion of an [[Family Planning Methods|IUCD]] is a highly effective, temporary method of contraception. Timing of insertion in the puerperium is strictly categorized into three specific windows:
*   **Postplacental insertion:** Placed within 10 minutes of the delivery of the placenta.
*   **Postpartum insertion:** Can be placed within 48 hours of delivery.
*   **Interval insertion:** If not placed within the first 48 hours, insertion must be delayed until after 6 weeks postpartum (puerperium completion).

**[[Epilation Forceps#Sterilization|Sterilization]] (Permanent Methods)**
Couples who have completed their family can opt for permanent sterilization. 
*   **[[Female sterilization]] (Tubectomy):** 
    *   **Minilaparotomy:** This is the preferred method for puerperal sterilization. The best time to perform this is at the end of the first postpartum week. The procedure is typically performed under spinal analgesia or local anesthesia. A small infraumbilical incision is made, as the uterine fundus is palpable just below the umbilicus during the early puerperium.
    *   **Laparoscopic tubal ligation:** This method is absolutely contraindicated in the immediate postpartum period.
*   **[[Vasectomy]] (Male sterilization):** Sterility is not achieved immediately; sperms remain in the semen for 15–20 ejaculations. Couples must use an alternative barrier method for about 3 months or until a repeat [[semen analysis]] confirms azoospermia.

**[[Barrier Methods]] and Natural Methods**
*   **Condoms:** The male condom or female condom can be used safely at any time postpartum without systemic side effects and provide the added benefit of protection against sexually transmitted infections.
*   **Lactational Amenorrhea Method (LAM):** Breastfeeding induces anovulation and provides natural contraception. However, it must be exclusive, the mother must be amenorrheic, and the infant must be less than 6 months old for maximum efficacy.

**[[Emergency Contraception]]**
*   Emergency contraception can be safely used after 4 weeks in exclusively breastfeeding women, or when needed in non-breastfeeding women.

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
