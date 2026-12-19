---
status: pending
tags: []
subject: Gynaecology
topic: Abnormal Uterine Bleeding
up: 78
---
# Normal Uterine bleeding

### Normal Uterine Bleeding (Eumenorrhea)
[[Menstruation]] is the cyclic, spontaneous shedding of the secretory endometrium accompanied by bleeding, following the withdrawal of progesterone in an ovulatory cycle. A thorough understanding of the parameters of normal menstruation is essential to accurately diagnose Abnormal Uterine Bleeding (AUB).

#### Normal Menstrual Cycle Parameters
Historically, terms like *menorrhagia*, *metrorrhagia*, and *oligomenorrhea* were used to describe bleeding patterns. However, the **International Federation of Gynecology and Obstetrics (FIGO)** introduced a new system (FIGO 2011/2018) to standardize terminology using four specific dimensions: **Frequency, Duration, Regularity, and Volume**.

The following table summarizes the limits of normal uterine bleeding according to current guidelines found in the sources.

| **Dimension** | **Description** | **Normal Limits (5th–95th Percentiles)** |
| :--- | :--- | :--- |
| **Frequency** | Length of the menstrual cycle (count from the first day of one period to the first day of the next). | **24 – 38 days** <br> *(Older texts may range 21–35 days)* |
| **Regularity** | Variation in cycle length from cycle to cycle over 12 months. | **Variation ± 2 to 20 days** <br> *(Regular cycles generally vary by < 7–9 days depending on age)* |
| **Duration** | Number of days of bleeding. | **4.5 – 8 days** <br> *(Commonly cited as ≤ 7 days or 4–6 days)* |
| **Volume** | Amount of blood loss per cycle. | **5 – 80 mL** <br> *(Mean loss is approx. 35 mL)* |

#### Detailed Characteristics
**1. Cycle Frequency**
*   The menstrual cycle is controlled by the Hypothalamic-Pituitary-Ovarian (HPO) Axis.
*   **Normal:** Cycles occurring every 24 to 38 days.
*   **Abnormal:**
    *   **Frequent:** < 24 days (Polymenorrhea).
    *   **Infrequent:** > 38 days (Oligomenorrhea).
    *   **Amenorrhea:** Absence of menses for 90 days (or 3 cycles).
**2. Regularity**
*   Regular cycles are a hallmark of **ovulatory** cycles.
*   Irregular bleeding is often associated with Anovulation or structural causes.
*   **Normal:** Cycle-to-cycle variation of **≤ 7–9 days**.
*   **Abnormal (Irregular):** Variation of **> 10 days** (some sources say >20 days).
**3. Duration of Flow**
*   Reflects the time taken for the endometrium to shed and regenerate.
*   **Normal:** Bleeding lasts **≤ 8 days**.
*   **Abnormal (Prolonged):** Bleeding lasting **> 8 days**.
**4. Volume of Blood Loss**
*   Clinical estimation of blood loss is often subjective.
*   **Normal:** **5 mL to 80 mL**.
*   **Heavy Menstrual Bleeding (HMB):** > 80 mL per cycle.
*   **Light Menstrual Bleeding:** < 5 mL per cycle.

#### Clinical Assessment of Blood Loss
Since measuring exact milliliter loss is impractical in a clinical setting, indirect indicators are used to assess if bleeding is "normal" or "heavy":
*   **Pictorial Blood Loss Assessment Chart (PBAC):** A score > 100 roughly corresponds to > 80 mL loss.
*   **Clinical Signs of Heavy Bleeding:**
    *   Passing clots (especially > 1 inch diameter).
    *   Use of > number of pads/tampons (e.g., soaking a pad in < 1 hour).
    *   Evidence of **iron deficiency anemia** (Pallor, low Ferritin).

#### Important Definitions (FIGO Terminology)
The **FIGO Classification System (PALM-COEIN)** recommends replacing confusing Latin terms with simple descriptive terms:

| **Old Term** | **New Descriptive Term** | **Definition** |
| :--- | :--- | :--- |
| **Menorrhagia** | **Heavy Menstrual Bleeding (HMB)** | Excessive menstrual blood loss (>80 mL) |
| **Metrorrhagia** | **Intermenstrual Bleeding** | Bleeding occurring between clearly defined cyclic menses |
| **Polymenorrhea** | **Frequent Menstrual Bleeding** | Cycles shorter than 24 days |
| **Oligomenorrhea** | **Infrequent Menstrual Bleeding** | Cycles longer than 38 days |

> [!warning] Diagram Alert
> visual representation of the normal menstrual cycle hormones (FSH, LH, Estrogen, Progesterone) and endometrial changes (Proliferative, Secretory, Menstrual)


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
