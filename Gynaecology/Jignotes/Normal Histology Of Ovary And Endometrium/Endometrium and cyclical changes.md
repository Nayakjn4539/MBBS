---
status: pending
tags: []
subject: Gynaecology
topic: Normal Histology Of Ovary And Endometrium
up: 20
---
# Endometrium and cyclical changes

### Anatomy and Histology of the Endometrium

The **Endometrium** is the inner mucous lining of the Uterine cavity. Unlike the rest of the gastrointestinal tract, the uterus has no submucous layer; therefore, the endometrium is directly apposed to the **Myometrium** (muscle coat).

#### Structure
*   **Surface Epithelium:** A single layer of **Ciliated columnar epithelium**.
*   **Lamina Propria (Stroma):** Contains **Stromal cells**, **Endometrial glands**, vessels, and nerves.
*   **Glands:** Simple tubular glands lined by mucus-secreting non-ciliated columnar epithelium which penetrate the stroma and sometimes enter the muscle coat.

#### Layers of the Endometrium
Functionally and histologically, the endometrium is divided into two distinct zones:
1.  **Stratum Basalis (Basal Layer):**
    *   Lies adjacent to the myometrium.
    *   Not shed during **[[Menstruation]]**.
    *   Acts as the reservoir for regeneration of the functional layer after menses.
    *   Supplied by **Basal arteries** (straight arteries) which are not hormonally sensitive.
2.  **Stratum Functionalis (Functional Layer):**
    *   The superficial two-thirds of the endometrium.
    *   Undergoes profound cyclic changes during the menstrual cycle.
    *   Shed during menstruation.
    *   Supplied by **Spiral arteries** (coiled arteries) which are highly sensitive to hormonal changes.

> [!warning] Diagram Alert
> Cross-section of the uterine wall showing Myometrium, Basal Endometrium with straight arteries, and Functional Endometrium with spiral arteries and glands

---

### Cyclical Changes of the Endometrium (The Endometrial Cycle)

The endometrial cycle typically lasts 28 days and is divided into three distinct phases based on histological and functional changes.

#### 1. Menstrual Phase (Days 1–4)
*   **Trigger:** Withdrawal of **[[Progesterone]]** and **[[Estrogen]]** due to the regression of the **[[Corpus luteum]]** (if fertilization does not occur).
*   **Mechanism:**
    *   Vasoconstriction of the **Spiral arteries** leads to tissue ischemia and necrosis.
    *   Activation of lytic mechanisms and release of **[[Prostaglandins]]** cause disruption of the functionalis layer.
    *   The functional layer is shed along with blood.
*   **Ultrasound Appearance:**
    *   **Early menses:** Hypoechoic central echo with a thick hyperechoic endometrial echo.
    *   **Late menses:** Thin, single **Hyperechoic line** representing the cavity interface.
*   **Endometrial Thickness (ET):** 1–4 mm.

#### 2. Proliferative Phase (Days 5–14)
*   **Hormonal Control:** Driven by rising **Estrogen** (Estradiol) from the developing ovarian follicles.
*   **Histology:**
    *   **Regeneration:** Re-epithelialization occurs from the basal layer glands. "Flanges" or collars of cells grow from gland stumps to cover the raw surface.
    *   **Glands:** Initially straight, narrow, and tubular. As the phase progresses, they become longer and slightly tortuous.
    *   **Epithelium:** Changes from low columnar to tall columnar. Nuclei show **Pseudostratification** (nuclei at different levels) and frequent **[[Mitosis]]**.
    *   **Stroma:** Becomes compact and cellular.
*   **Ultrasound Appearance:**
    *   **Triple line sign** (Trilaminar appearance): A hyperechoic central line (cavity) surrounded by hypoechoic functionalis layers and hyperechoic basalis layers.
*   **Endometrial Thickness:** Increases from 3–4 mm (early) to 8–12 mm (late pre-ovulatory).

#### 3. Secretory Phase (Days 15–28)
*   **Hormonal Control:** Driven by **Progesterone** (and Estrogen) secreted by the **Corpus luteum** after **[[Ovulation]]**.
*   **Duration:** Fixed at 14 days.
*   **Histological Progression:**
    *   **Early Secretory (Day 16–17):** Appearance of **Subnuclear vacuoles** containing glycogen in the glandular epithelium. This is the first histological sign of ovulation ("Piano key" appearance).
    *   **Mid Secretory (Day 20–21):**
        *   Vacuoles move to the supranuclear position and discharge secretions into the lumen.
        *   **Stromal edema** is maximal.
        *   This corresponds to the **Implantation window**.
    *   **Late Secretory (Day 23–28):**
        *   **Predecidual changes**: Stromal cells enlarge and become polyhedral with abundant cytoplasm (decidualization). This begins around the spiral arterioles.
        *   Glands become very tortuous ("Saw-tooth" appearance) and exhausted.
        *   Spiral arteries become tightly coiled.
        *   Infiltration by **White Blood Cells** (neutrophils and lymphocytes) indicates imminent menstruation.
*   **Ultrasound Appearance:**
    *   Uniformly **Hyperechoic** (white) due to glycogen and mucus. Loss of the triple line pattern.
*   **Endometrial Thickness:** 7–14 mm (remains relatively constant or slightly increases).

> [!warning] Diagram Alert
> Timeline showing changes in gland shape (straight to coiled), stroma (compact to edematous to predecidual), and vessel tortuosity across the menstrual cycle

---

### Summary of Diagnostic Parameters

| Phase | Cycle Days | Predominant Hormone | Gland Appearance | Stroma | USG Appearance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Menstrual** | 1–4 | Hormone Withdrawal | Collapsed/Fragmented | Dense/Hemorrhagic | Thin Echogenic line |
| **Proliferative**| 5–14 | **Estrogen** | Straight $\rightarrow$ Coiled | Compact/Mitosis | **Triple line sign** |
| **Secretory** | 15–28 | **Progesterone** | Tortuous/Saw-tooth | Edematous $\rightarrow$ Decidual | Uniformly **Hyperechoic** |

### Special Conditions

*   **Pregnancy:** If implantation occurs, the endometrium transforms into the **Decidua** under the influence of persistent progesterone.
*   **Post-Menopause:** Due to lack of hormones, the endometrium becomes atrophic.
    *   Normal ET: < 4–5 mm.
    *   **Postmenopausal bleeding** with ET > 4-5 mm warrants **Endometrial sampling** to rule out malignancy.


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
