---
status: pending
tags: []
subject: Physiology
topic: Menstrual Cycle
up: 1037
---

# Ovulation

**Ovulation** is the physiological process during the menstrual cycle in which a mature [[Graafian follicle]] ruptures, releasing a secondary oocyte (or ovum) into the fallopian tube for potential [[fertilization]]. In a standard 28-day cycle, this event typically occurs around the 14th day. 

#### Mechanism and Hormonal Regulation
The process of ovulation is tightly regulated by the [[hypothalamo-pituitary-ovarian axis]] through both negative and positive feedback mechanisms:
*   **Pre-ovulatory Phase:** The [[Adrenal Gland\|hypothalamus]] secretes [[gonadotropin-releasing hormone]] (GnRH) in a pulsatile manner, stimulating the anterior pituitary to release [[follicle-stimulating hormone]] (FSH) and [[luteinizing hormone]] ([[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]). 
*   **Positive Feedback:** In a 28-day cycle, [[estrogen]] secretion from the growing antral follicle increases sharply between the 11th and 13th day. This high level of estrogen exerts a **positive feedback effect** on the anterior pituitary and hypothalamus.
*   **The LH Surge:** The positive feedback triggers a massive and rapid spike in the release of luteinizing hormone known as the Luteinizing Hormone (typically on the 12th-14th day). A smaller FSH surge also occurs simultaneously.
*   **Follicular Rupture:** The LH surge induces enzymatic degradation of the follicular wall and swelling of the follicle, culminating in the rupture of the Graafian follicle and the expulsion of the ovum (between the 13th and 15th day).
*   **Post-ovulatory Phase:** The remnants of the ruptured follicle transform into the [[corpus luteum]], which immediately begins secreting [[progesterone]] and beta-estradiol. These hormones exert a negative feedback on GnRH, LH, and FSH to prevent further follicular development.

> [!warning] Diagram Alert
> Hormonal changes during the menstrual cycle showing the estrogen peak, LH surge, and ovulation

#### Indicators of Ovulation
Determining the exact timing of ovulation is crucial for investigating female infertility and for family planning (such as the rhythm method or natural contraception). The clinical and laboratory indicators include:

| Indicator | Description & Mechanism |
| :--- | :--- |
| **Basal Body Temperature (BBT)** | Temperature increases by about 0.5 Â°C (0.9 Â°F) immediately *after* ovulation. This shift is due to the thermogenic effect of progesterone secreted by the newly formed corpus luteum. |
| **Mittelschmerz** | Lower abdominal pain occurring at the time of ovulation. It is caused by minor bleeding from the ruptured follicle into the [[Peritoneal Fluid\|abdominal cavity]], which irritates the peritoneum. |
| **Cervical Mucus Elasticity ([[Spinnbarkeit]])** | During the pre-ovulatory phase, high estrogen makes cervical mucus alkaline, thin, and highly elastic (can stretch up to 10 cm like a thread). Decreased elasticity shortly after indicates ovulation has occurred. |
| **[[Fern Test]]** | When pre-ovulatory cervical mucus is spread on a glass slide and dried, it forms a distinct fern-like pattern under a microscope. After ovulation, progesterone causes this pattern to disappear. |
| **LH Surge Estimation** | Urine or blood tests detecting the rapid spike in luteinizing hormone in the pre-ovulatory period provide a highly accurate predictor of impending ovulation. |
| **Ultrasound and Follicular Study** | Serial ultrasonography measures the size of the developing ovarian follicle to precisely predict and confirm the time of rupture. |
| **[[Endometrial Biopsy]]** | A biopsy taken in the second half of the cycle showing a [[secretory phase]] endometrium confirms that ovulation has taken place (as secretory changes strictly depend on progesterone). |
| **Serum Hormone Levels** | Estimating levels of serum LH, estrogen, and progesterone to confirm appropriate cyclical shifts. |
| **Laparoscopic Observation** | Direct, real-time visualization of the ovum or ruptured follicle in the abdominal cavity (rarely used just for this purpose, but definitive). |

**Mnemonic to remember the Indicators of Ovulation:** 
**CLUES** 
*   **C**ervical mucus changes (Fern Test & Spinnbarkeit)
*   **L**H surge
*   **U**ltrasound (follicular study)
*   **E**ndometrial biopsy
*   **S**hift in temperature (Basal Body Temperature) & Symptoms (Mittelschmerz)

#### Applied Physiology

1. **Anovulation**
   *   **Definition:** The failure of the ovary to release an ovum during a menstrual cycle.
   *   **Causes:** Dysfunctions in the hypothalamo-pituitary-ovarian axis, lack of an LH surge, or conditions like [[Polycystic Ovarian Syndrome#Polycystic Ovarian Syndrome|Polycystic Ovarian Syndrome]].
   *   **Consequence:** A primary cause of [[primary amenorrhea]] or [[secondary amenorrhea]] and female infertility.
   *   **Treatment:** Ovulation-inducing drugs like clomiphene are often utilized.
2. **Contraception (Rhythm/Calendar Method)**
   *   Because the ovum typically survives for 24-48 hours and sperm can survive in the female genital tract for 2 to 5 days, the "fertile period" (unsafe period) spans a few days before and after ovulation. 
   *   Avoiding coitus during this window (e.g., days 11-16 of a 28-day cycle) is the basis of natural [[Human Immunodeficiency Virus#Contraception|contraception]].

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
