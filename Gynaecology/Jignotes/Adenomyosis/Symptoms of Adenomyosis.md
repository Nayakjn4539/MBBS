---
status: pending
tags: []
subject: Gynaecology
topic: Adenomyosis
up: 112
---
# Symptoms of Adenomyosis

Adenomyosis is a benign condition characterized by the invasion of endometrial glands and stroma into the myometrium (uterine musculature). It is predominantly a disease of **multiparous women** in the **perimenopausal age group** (typically 40–50 years).

While a significant percentage of patients may remain **asymptomatic**, those who present clinically typically exhibit specific menstrual and pain-related symptoms.

#### 1. Menstrual Abnormalities
The most common presenting symptom is abnormal uterine bleeding (AUB), specifically [[heavy menstrual bleeding]] (HMB) or menorrhagia.

*   **Heavy Menstrual Bleeding (Menorrhagia):** This occurs in approximately 40–50% of symptomatic patients. The bleeding is often profuse and may lead to [[Definition and Classification of Anemia|anemia]].
    *   **Pathophysiology:** The increased bleeding is attributed to the increased surface area of the endometrium and the inability of the myometrium to contract effectively to compress the blood vessels due to the interference of the adenomyotic tissue.
*   **Intermenstrual Bleeding:** While less common than menorrhagia, irregular bleeding or spotting between periods can occur.
*   **Postmenopausal Bleeding:** Rarely, adenomyosis can present as postmenopausal bleeding, though other causes like [[endometrial cancer]] must be ruled out first.

#### 2. Pain Symptoms
Pain is a hallmark of symptomatic adenomyosis, often described as severe and progressive.

*   **Secondary Dysmenorrhea:**
    *   This is the second most common symptom.
    *   It is typically **congestive** in nature.
    *   **Timing:** The pain often starts a few days prior to the onset of menstruation and intensifies during the bleeding phase.
    *   **Progression:** It is progressively worsening (crescendo dysmenorrhea) as the disease advances.
    *   **Mechanism:** Pain results from bleeding of the ectopic endometrial tissue within the myometrium, causing increased intramyometrial tension and pressure.
*   **Dyspareunia:** Deep pain during sexual intercourse is a frequent complaint, particularly if the uterus is tender or if there is associated [[endometriosis]].
*   **Chronic Pelvic Pain:** Many women experience a constant, dull ache or feeling of heaviness in the pelvis or lower abdomen, distinct from menstrual cramping.

> [!warning] Diagram Alert
> Cross-section of a uterus showing thickened myometrium with hemorrhagic foci characteristic of diffuse adenomyosis vs. a localized adenomyoma

#### 3. Abdominal and Pressure Symptoms
*   **Abdominal Enlargement:** The patient may notice a lower abdominal mass or fullness. The uterus is uniformly enlarged but rarely exceeds **14 weeks' gestation size**.
*   **Pressure Effects:** Although less common than with leiomyomas (fibroids), a globally enlarged adenomyotic uterus can cause pressure on adjacent organs, leading to:
    *   Urinary frequency (pressure on the bladder).
    *   [[Constipation]] or difficulty in evacuation (pressure on the rectum).

#### 4. Associated Conditions (Co-morbidities)
Symptoms of adenomyosis are often compounded by the presence of other pelvic pathologies. It frequently coexists with:
*   **Uterine Leiomyomas (Fibroids):** Common association leading to synergistic symptoms of bleeding and mass effects.
*   **Endometriosis:** Pelvic endometriosis is often found in association with adenomyosis, contributing to the severity of [[dyspareunia]] and pelvic pain.
*   **Endometrial Hyperplasia:** May coexist and contribute to heavy bleeding.

#### Clinical Signs (On Examination)
While symptoms are subjective, physical examination reveals characteristic signs:
*   **Uterine Enlargement:** The uterus is uniformly enlarged, globular in shape.
*   **Tenderness:** The uterus is typically tender on bimanual examination, especially if examined during the premenstrual phase.
*   **Consistency:** The uterus feels firm but not as hard as a fibroid uterus.
*   **Mobility:** Usually mobile unless associated with endometriosis and adhesions.

#### Differential Diagnosis based on Symptoms
Differentiating adenomyosis from leiomyomas is clinically challenging as symptoms overlap significantly.

**Table: Comparison of Symptoms between Adenomyosis and Fibroids**

| Feature | Adenomyosis | Uterine Fibroids (Leiomyomas) |
| :--- | :--- | :--- |
| **Age Group** | Typically 40–50 years (Perimenopausal) | Reproductive age (30–45 years) |
| **Parity** | Common in multiparous women | Common in nulliparous or low parity |
| **Dysmenorrhea** | **Congestive**; starts before period, worsens during flow | **Spasmodic**; mostly with menses; often absent unless complicated |
| **Bleeding** | Menorrhagia (Heavy and prolonged) | Menorrhagia (acyclic bleeding is rare unless submucosal) |
| **Uterine Shape** | Uniformly enlarged, globular | Irregularly enlarged, firm/hard |
| **Tenderness** | Tender (especially premenstrual) | Nontender (unless degenerating/infected) |
| **Associated Pain** | Dyspareunia and [[Chronic pelvic pain]] are common | Pain is rare; mostly pressure symptoms or heaviness |

---
**Mnemonic for Symptoms of Adenomyosis:** **"MADD"**
*   **M** - **M**enorrhagia (Heavy bleeding)
*   **A** - **A**bdominal enlargement (Globular uterus)
*   **D** - **D**ysmenorrhea (Secondary, congestive)
*   **D** - **D**yspareunia (Deep)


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
