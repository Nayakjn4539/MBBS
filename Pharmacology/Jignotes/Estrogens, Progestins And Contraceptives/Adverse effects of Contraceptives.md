---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 313
---

# Adverse effects of Contraceptives

### Adverse Effects of Hormonal Contraceptives

The adverse effects of [[hormonal contraceptives]] can be broadly classified based on the specific hormone component responsible ([[estrogen]] vs. progestin), severity, route of administration, and effects on specific organ systems. 

#### 1. Component-Specific Mild to Moderate Adverse Effects
The most common side effects are generally mild and determined by the specific compounds and combinations used.

*   **Estrogen-induced adverse effects:**
    *   Breast fullness and tenderness
    *   Fluid retention and [[edema]]
    *   Headache
    *   Nausea and vomiting
    *   [[Cardiovascular Diseases|Hypertension]] (increased blood pressure)
*   **Progestin-induced adverse effects:**
    *   Depression and mood fluctuations
    *   Changes in libido
    *   [[Hirsutism]] (increased hair growth)
    *   Acne

#### 2. Severe and Life-Threatening Adverse Effects
Though rare, severe complications can occur, primarily driven by the estrogen component. The risk of these severe adverse effects is significantly increased in **women over the age of 35 who smoke**.

*   **Cardiovascular and Cerebrovascular Events:**
    *   [[Venous thromboembolism]] (VTE) and [[thrombophlebitis]]: Relative risk is increased by about 28%, though the absolute increase remains small in healthy individuals.
    *   Myocardial infarction
    *   [[Stroke and Rheumatic Heart Disease|Stroke]] (both hemorrhagic stroke and [[Focal Cerebral Ischemia\|ischemic stroke]])
    *   *Note:* Progestin-only products are preferred in older women who smoke due to a lower risk of these severe cardiovascular effects.

#### 3. Effects on Cancer Risk
[[Oral contraceptives]] have a mixed impact on the risk of developing certain gynecological malignancies:
*   **Decreased Risk:** Significantly reduces the incidence of [[endometrial cancer]] and [[ovarian cancer]].
*   **Increased Risk:** Associated with an increased incidence of [[Carcinoma of Cervix|cervical cancer]]. This is largely attributed to behavioral factors, as women using hormonal contraceptives are less likely to use [[barrier methods]], increasing their exposure to the [[Human Papilloma Virus|human papillomavirus]] (HPV).

#### 4. Route and Formulation-Specific Adverse Effects
*   **[[Injectable contraceptives]] (e.g., depot formulations):**
    *   **Menstrual irregularities:** Manifests as excessive bleeding or [[amenorrhea]] (incidence of amenorrhea increases with prolonged use).
    *   **Delayed Fertility:** Return of fertility can take 6 to 30 months after discontinuation. Permanent sterility is rare but possible.
    *   **Metabolic and Systemic:** Weight gain and headache occur in >5% of users.
    *   **Bone mineral density:** Prolonged use (2-3 years) can lead to decreased bone mineral density due to gonadotropin suppression lowering endogenous estrogen levels. This can also cause menopause-like symptoms such as hot flashes and vaginal dryness.
*   **Transdermal contraceptives (Patches):**
    *   Postmarketing studies indicate that women using contraceptive patches have a higher-than-expected exposure to estrogen, placing them at an increased risk for venous thromboembolism compared to standard low-dose oral pills.

#### 5. Post-Discontinuation and Pregnancy Risks
*   **Return of Fertility:** For most combined oral contraceptives, full fertility returns rapidly within 1 to 2 months. Rebound increases in fertility can result in multiple pregnancy if conception occurs in the first 2-3 cycles.
*   **Accidental Pregnancy:** If a pregnancy occurs while on hormonal contraceptives, there is an increased risk of congenital malformations, genital carcinoma in female offspring, and undescended testes in male offspring. 

> [!warning] Diagram Alert
> Flowchart illustrating the systemic effects of combined oral contraceptives, mapping the estrogenic and progestogenic pathways to their respective mild and severe adverse effects on the cardiovascular system, CNS, and reproductive organs.

### Summary Table of Adverse Effects

| Organ System / Category | Primary Adverse Effects | Associated Hormonal Component |
| :--- | :--- | :--- |
| **Gastrointestinal** | Nausea, vomiting | Estrogen |
| **Central Nervous System** | Headache, depression, decreased libido | Estrogen (Headache), Progestin (Depression/Libido) |
| **Cardiovascular** | Hypertension, myocardial infarction, stroke, thromboembolism | Estrogen |
| **Dermatological** | Acne, hirsutism | Progestin |
| **Reproductive/Breast** | Breast fullness, menstrual irregularities, amenorrhea | Estrogen (Breast), Progestin (Bleeding changes) |
| **Metabolic** | Fluid retention, weight gain, decreased bone mineral density (injectables) | Estrogen (Fluid), Progestin (Weight/Bone density) |

### Contraindications for Combined Hormonal Contraceptives

**Mnemonic to remember Absolute Contraindications: "CLoT PE"**
*   **C**erebrovascular disease or prior stroke
*   **L**iver disease (Active [[Chronic Liver Disease|liver disease]] is an absolute contraindication)
*   **T**hromboembolic disease or history of thrombophlebitis
*   **P**regnancy
*   **E**strogen-dependent neoplasms (e.g., [[breast cancer]])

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
