---
status: pending
tags: []
subject: Obstetrics
topic: Fundamentals Of Reproduction
up: 13
Date: 2026-10-26
Time: 23:07
video link:
---
# Ovulation
#### Physiology and Timing
Ovulation is the central physiological event of the [[menstrual cycle]], involving the release of a mature ovum from the ovarian follicle, which is essential for [[fertilization]] and reproduction. 
*   **Timing**: The exact day of ovulation is relatively fixed in relation to the subsequent menstrual phase. It typically occurs 14 days prior to the onset of the next [[menstruation]] (Calculated as: Total length of cycle - 14 days).
*   **Post-ovulatory Phase**: Following the release of the ovum, the remnant of the follicle transforms into the [[corpus luteum]]. The lifespan of the corpus luteum in a non-pregnant female is generally fixed at 10 to 14 days.

#### Hormonal Regulation
The physiological process of follicular rupture is entirely dependent on specific hormonal triggers from the hypothalamic-pituitary-ovarian axis.
*   **[[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]**: The surge in [[luteinizing hormone]] is the absolute prerequisite for ovulation to occur.
*   **Blood LH surge**: The peak concentration of LH in the bloodstream occurs approximately 32 to 36 hours before ovulation.
*   **Urinary LH surge**: The surge detected in the urine typically occurs about 24 hours prior to ovulation.
*   **Estrogen and Progesterone**: Peak [[estrogen]] levels trigger the LH surge. Post-ovulation, the corpus luteum takes over the production of [[progesterone]], which prepares the endometrium for potential [[implantation]].

#### Clinical Signs and Symptoms
While some females may not notice physical changes, specific clinical signs strongly correlate with the ovulatory phase:
*   **Mittelschmerz syndrome**: Also known as mid-cycle [[Chronic abdominal pain|abdominal pain]], this localized pelvic discomfort occurs precisely at the time of follicular rupture.
*   **[[Cervical mucus changes]]**: Rising preovulatory estrogen levels alter the quality of the cervical mucus to facilitate sperm transport.
    *   *[[Spinnbarkeit]]*: The mucus becomes highly elastic and clear. When tested, it can stretch to 8-10 cm between a slide and a coverslip without breaking.
    *   *[[Fern test]]*: When the preovulatory mucus is allowed to dry on a glass slide, it forms a characteristic arborization or ferning pattern under the microscope due to high sodium chloride content under estrogen influence.

> [!warning] Diagram Alert
> flowchart showing the sequence of hormonal surges (Estrogen peak -> LH surge) leading to follicular rupture and subsequent corpus luteum formation

#### Diagnostic Tests and Monitoring
Confirming and timing ovulation is a cornerstone in the evaluation and management of infertility. 

*Mnemonic to remember the methods for assessing ovulation: **F U B E***
*   **F** - **Follicular monitoring**
*   **U** - **Urinary LH Surge**
*   **B** - **[[Basal body temperature]]**
*   **E** - **[[Endometrial biopsy]]**

| Diagnostic Modality                    | Findings and Clinical Significance                                                                                                                                                                                                                                                                                                                |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Transvaginal ultrasonography (TVS)** | The most common and accurate method for follicular monitoring. Serial scans begin from day 10 of the cycle on alternate days. It tracks the dominant follicle until it reaches maturity (18-20 mm) and observes its subsequent collapse post-ovulation. During the ovulatory phase, TVS also reveals a characteristic triple layered endometrium. |
| **Urinary LH kit**                     | An over-the-counter or clinical test used to detect the urinary LH surge. A positive test predicts that ovulation will occur in approximately 24 hours, aiding in the timing of intercourse or intrauterine insemination.                                                                                                                         |
| **Basal body temperature (BBT)**       | Charting daily morning temperatures reveals a biphasic pattern. A sustained rise in temperature indicates that ovulation has occurred, driven by the thermogenic effect of progesterone secreted by the corpus luteum.                                                                                                                            |
| **Endometrial biopsy**                 | Usually performed in the late luteal phase (days 24-26). The presence of secretory changes in the endometrium confirms prior ovulation and adequate progesterone effect.                                                                                                                                                                          |

#### Anovulation and Clinical Considerations
*   **Anovular menstruation**: It is entirely possible for a female to menstruate without ovulating. Anovulatory cycles are a common physiological occurrence during adolescence, in the period following childbirth, and in women approaching [[menopause]].
*   **Pharmacological Suppression**: Hormonal [[Human Immunodeficiency Virus#Contraception|contraception]], such as combined oral contraceptive pills, function primarily by providing exogenous estrogen and progestin that inhibit the LH surge and suppress follicular growth, effectively preventing ovulation.
*   **Ovulation induction**: In cases of infertility due to anovulation (most commonly associated with [[polycystic ovarian syndrome]]), medical management involves inducing ovulation. Commonly utilized agents include clomiphene citrate, letrozole, and exogenous [[gonadotropins]] such as human menopausal gonadotropin.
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
