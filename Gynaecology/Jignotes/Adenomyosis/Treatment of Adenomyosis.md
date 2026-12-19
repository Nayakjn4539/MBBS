---
status: pending
tags: []
subject: Gynaecology
topic: Adenomyosis
up: 114
---

# Treatment of Adenomyosis

### Management of Adenomyosis

The management of Adenomyosis is challenging because the disease is progressive and definitive treatment ([[Hysterectomy]]) results in loss of fertility. The choice of treatment depends on the patient's age, severity of symptoms (Menorrhagia and [[Dysmenorrhea]]), and desire for future childbearing.

> [!warning] Diagram Alert
> Flowchart showing the algorithm for management of Adenomyosis dividing patients into those desiring fertility vs those who have completed their family

#### A. Medical Management
Medical therapy is the first line of management, particularly for younger patients or those desiring fertility. The rationale is based on the hormone dependency of the disease (Estrogen-dependent) and its similarity to [[Endometriosis]]. However, adenomyotic tissue within the Myometrium is generally less responsive to hormonal therapy than endometriotic tissue.

**1. Non-Hormonal Therapy**
These are used for symptomatic relief of pain and bleeding but do not regress the disease.
*   **NSAIDs (Non-Steroidal Anti-Inflammatory Drugs):**
    *   *Mechanism:* Inhibit Prostaglandin synthase, reducing prostaglandin levels which are high in adenomyotic tissue.
    *   *Effect:* Reduces Dysmenorrhea and menstrual blood loss.
    *   *Examples:* Mefenamic acid, Ibuprofen, Naproxen.
*   **[[Tranexamic Acid]]:**
    *   *Mechanism:* Antifibrinolytic agent.
    *   *Effect:* Used specifically during menstruation to reduce heavy menstrual bleeding (Menorrhagia).

**2. Hormonal Therapy**
 Aimed at inducing [[Amenorrhea]] or suppressing ovarian function to cause atrophy of the ectopic endometrium.

| Drug Class | Examples | Mechanism & Efficacy |
| :--- | :--- | :--- |
| **Levonorgestrel-releasing Intrauterine System (LNG-IUS)** | **Mirena** | • **Most effective medical therapy.**<br>• Releases local Levonorgestrel (20 mcg/day) causing endometrial atrophy and decidualization of adenomyotic foci.<br>• Significantly reduces uterine volume, bleeding, and pain.<br>• Valid alternative to hysterectomy for those wishing to preserve the uterus. |
| **[[Combined Oral Contraceptives]] (COCs)** | Ethinyl estradiol + Progestin | • Induces endometrial atrophy and reduces prostaglandin production.<br>• Continuous administration is more effective than cyclic.<br>• **Note:** In some cases, estrogen may theoretically stimulate adenomyosis, but they are generally used for symptom control. |
| **Progestogens** | Medroxyprogesterone acetate, Dienogest, Norethisterone | • oral (continuous) or injectable (DMPA).<br>• Causes decidualization and atrophy of endometrial tissue.<br>• **Side Effects:** Weight gain, breakthrough bleeding, bloating. |
| **[[GnRH Agonists]]** | Leuprolide, Goserelin | • Causes pituitary downregulation and a hypo-estrogenic state (Medical Menopause).<br>• Drastically reduces uterine size and amenorrhea.<br>• **Limitation:** Can be used only for short duration (6 months) due to side effects (bone loss, hot flushes). Symptoms recur after cessation.<br>• Useful pre-operatively to shrink the uterus. |
| **[[Danazol]]** | Synthetic androgen | • Inhibits pituitary gonadotropins and direct inhibition of enzymes.<br>• Effective but use is limited by androgenic side effects (hirsutism, voice changes, weight gain). |
| **[[Aromatase Inhibitors]]** | Letrozole | • Inhibits conversion of androgens to estrogens in peripheral tissues.<br>• Investigational use for refractory pain. |

> **Mnemonic for Medical Management:** **GLAD** to treat Adenomyosis
> *   **G** - GnRH Agonists
> *   **L** - LNG-IUS (Mirena)
> *   **A** - [[Teratology and prescribing in pregnancy#Analgesics|Analgesics]] (NSAIDs)
> *   **D** - Danazol / Dienogest

#### B. Conservative Surgical Management (Uterus-Sparing)
Indicated for women who have severe symptoms, have failed medical management, but wish to preserve the uterus (for fertility or psychological reasons).

**1. Adenomyomectomy (Excision of Adenomyosis)**
*   **Indication:** Localized Adenomyoma.
*   **Challenge:** Unlike a [[Leiomyoma]] (Fibroid), an adenomyoma lacks a distinct pseudocapsule. There is no distinct plane of cleavage between the diseased tissue and healthy Myometrium.
*   **Technique:** Wide excision of the affected myometrium. It is technically difficult and reconstruction of the uterine wall is challenging.
*   **Risks:** High recurrence rate, risk of uterine rupture in subsequent pregnancy.

**2. [[Uterine Artery Embolization]] (UAE)**
*   **Procedure:** Interventional radiology procedure where embolic agents (polyvinyl alcohol particles) are injected into uterine arteries to block blood supply.
*   **Mechanism:** Causes ischemia and necrosis of the adenomyotic tissue.
*   **Outcome:** High patient satisfaction; reduces uterine size and symptoms. However, it may affect ovarian reserve and is generally used with caution in women desiring pregnancy.

**3. Endometrial Ablation/Resection**
*   **Procedure:** Destruction of the endometrium using thermal balloon, radiofrequency, or hysteroscopic resection.
*   **Efficacy:** Effective for superficial adenomyosis (depth <2.5 mm).
*   **Failure:** High failure rate in deep adenomyosis because the regenerative basalis layer deep in the myometrium is not destroyed and gets trapped behind scar tissue (post-ablation tubal sterilization syndrome mechanism), leading to worsening pain.

**4. MRI-guided Focused Ultrasound Surgery (MRgFUS)**
*   **Technique:** Uses high-intensity focused ultrasound waves to thermally ablate the adenomyotic tissue under real-time MRI guidance.
*   **Benefit:** Non-invasive, uterus-sparing.

#### C. Definitive Surgical Management

**Hysterectomy**
*   **Status:** This is the definitive cure and the most common treatment for adenomyosis, especially in multiparous women over 40 years.
*   **Types:**
    *   **Total Hysterectomy:** Removal of uterus and cervix. Preferred if there is associated cervical pathology or deep endometriosis.
    *   **Supracervical (Subtotal) Hysterectomy:** Removal of uterus sparing the cervix. Not recommended if there is deep adenomyosis near the cervix, as symptoms may persist.
    *   **Route:** Vaginal, Laparoscopic, or Abdominal (depending on uterine size and fixity).
    *   **Ovarian Conservation:** Ovaries may be preserved in premenopausal women to avoid surgical menopause, provided there is no ovarian pathology.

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
