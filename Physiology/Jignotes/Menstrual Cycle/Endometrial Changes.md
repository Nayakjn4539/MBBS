---
status: pending
tags: []
subject: Physiology
topic: Menstrual Cycle
up: 1040
---

# Endometrial Changes

### Uterine Cycle (Endometrial Changes)

> [!warning] Diagram Alert
> Phases of the menstrual cycle showing endometrial thickness, ovarian hormone levels, and uterine gland changes

The uterine cycle refers to the cyclical changes in the endometrium of the [[uterus]] that occur in response to fluctuating levels of ovarian hormones ([[estrogen]] and [[progesterone]]).

#### Layers of the Endometrium
*   **Stratum functionale (Functional layer):**
    *   Makes up the superficial 2/3rds of the endometrium.
    *   Supplied by the highly coiled spiral arteries.
    *   This is the dynamic layer that undergoes severe morphological changes and is shed during [[menstruation]].
*   **Stratum basale (Basal layer):**
    *   Makes up the deep 1/3rd of the endometrium.
    *   Supplied by the short, straight basilar arteries.
    *   Does not shed during menstruation; it acts as the regenerative zone to rebuild the stratum functionale for the next cycle.

#### Phases of the Uterine Cycle

*Mnemonic for the phases of the uterine cycle: **M**y **P**erfect **S**ystem (Menstrual, Proliferative, Secretory)*

**1. [[Menstrual Phase]] (Days 1 to 5)**
*   **Hormonal trigger:** Withdrawal of estrogen and progesterone (due to the regression of the [[corpus luteum]]).
*   **Mechanism:**
    *   Decreased hormone levels stimulate the release of prostaglandin F2Î± (PG-F2Î±) from the endometrial cells.
    *   [[Prostaglandins]] cause intense vasoconstriction (spasm) of the spiral arteries.
    *   This lack of blood flow leads to [[Acute Limb ischemia|ischemia]] and subsequent [[Tissue Necrosis\|necrosis]] of the stratum functionale.
*   **Bleeding:** The necrotic superficial 2/3rds of the endometrium sloughs off into the uterine cavity, resulting in bleeding.
*   **Characteristics of Menstrual blood:**
    *   Contains tissue debris, cervical mucus, and serous fluid.
    *   Composed of 75% arterial blood and 25% venous blood.
    *   Contains large amounts of fibrinolysin released from endometrial tissue, which effectively lyses clots. Normal menstrual blood does *not* clot unless the flow is excessively heavy.
    *   Average blood loss is 30 mL (normal range: slight spotting to 80 mL; loss >80 mL is considered abnormal/menorrhagia).

**2. [[Proliferative Phase]] (Days 6 to 14)**
*   **Timing:** Variable in length. Ends at [[ovulation]] (typically day 14 of a 28-day cycle).
*   **Hormonal trigger:** Increasing levels of estrogen secreted by the developing ovarian follicles.
*   **Mechanism:**
    *   The stratum basale undergoes rapid cell division to repair the denuded surface.
    *   Estrogen causes profound proliferation of the uterine glands, stromal cells, and [[blood vessels]] (the spiral arteries begin to elongate).
    *   The epithelial lining is completely restored and cells become cuboidal or columnar.
*   **End Result:** By the end of this phase, the endometrium thickness is fully restored to about 3 to 5 mm. The peak of estrogen eventually triggers the [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]], which induces ovulation.

**3. [[Secretory Phase]] (Days 15 to 28)**
*   **Timing:** Highly constant, lasting exactly 14 days.
*   **Hormonal trigger:** High levels of progesterone (along with estrogen) secreted by the corpus luteum.
*   **Mechanism:**
    *   Progesterone causes the uterine glands to become highly lengthened, coiled, and tortuous.
    *   The [[Simple diffusion|epithelial cells]] of the glands begin to secrete glycogen-rich, nutritious secretory products (often called "uterine milk") to prepare the environment for potential [[implantation]] of a zygote.
    *   The spiral arteries become intensely coiled and dilated, and overall endometrial vascularity significantly increases.
    *   The endometrium becomes highly edematous and reaches its maximum thickness.
*   **Fate based on [[Fertilization]]:**
    *   *If fertilization occurs:* The developing [[fetoplacental unit]] (specifically the syncytiotrophoblast) secretes [[Human Chorionic Gonadotropin]] (hCG) to rescue the corpus luteum. This maintains progesterone levels and preserves the thick, secretory endometrium.
    *   *If no fertilization occurs:* The corpus luteum degenerates into the [[corpus albicans]] (around days 24-28), leading to a sharp drop in estrogen and progesterone, thereby triggering the next menstrual phase.

#### Summary of Endometrial Changes

| Phase | Days | Dominant Hormone | Primary Ovarian Source | Key Endometrial Features |
| :--- | :--- | :--- | :--- | :--- |
| **Menstrual Phase** | 1-5 | None (Withdrawal) | Regressing corpus luteum | Vasoconstriction of spiral arteries; shedding of stratum functionale; bleeding. |
| **Proliferative Phase** | 6-14 | Estrogen | Ovarian follicles | Regeneration from stratum basale; proliferation of straight glands; increasing thickness (3-5 mm). |
| **Secretory Phase** | 15-28 | Progesterone (with Estrogen) | Corpus luteum | Highly coiled, tortuous glands; rich glycogen secretions; highly coiled spiral arteries; edematous tissue. |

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
