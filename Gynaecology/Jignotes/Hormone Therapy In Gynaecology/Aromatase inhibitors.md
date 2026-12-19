---
status: pending
tags: []
subject: Gynaecology
topic: Hormone Therapy In Gynaecology
up: 121
---

### Aromatase Inhibitors

**Aromatase inhibitors** (AIs) are a class of drugs that block the enzyme **aromatase** (CYP19), which is responsible for the conversion of androgens to estrogens. This inhibition leads to a significant reduction in systemic and local estrogen levels. Initially developed for breast cancer treatment, their utility has expanded into benign gynecological conditions such as infertility and endometriosis.

---

### **Mechanism of Action**

*   **Enzymatic Blockade:** These drugs inhibit the aromatase enzyme, which catalyzes the final step in estrogen biosynthesis: the conversion of **androstenedione** to **estrone** and **testosterone** to **estradiol**.
*   **Site of Action:** Aromatase is found in the ovary, placenta, and peripheral tissues (adipose tissue, brain, muscle, liver). In postmenopausal women, estrogen is primarily produced in peripheral tissues; AIs effectively block this production.
*   **Effect on HPO Axis (Infertility):** In anovulatory women (e.g., [[Polycystic Ovarian Syndrome#Polycystic Ovarian Syndrome|Polycystic Ovarian Syndrome]]), administration of AIs (like Letrozole) during the early follicular phase reduces circulating estrogen. This reduced estrogen negative feedback signals the pituitary to increase **FSH** secretion, stimulating follicular growth.

> [!warning] Diagram Alert
> Flowchart showing the conversion of Androstenedione to Estrone and Testosterone to Estradiol, with Aromatase Inhibitors blocking the arrow representing the Aromatase enzyme.

---

### **Classification**

Aromatase inhibitors are classified based on their chemical structure and mechanism of binding to the enzyme:

| **Type** | **Mechanism** | **Examples** |
| :--- | :--- | :--- |
| **Steroidal (Type I)** | Irreversible (suicide) inhibitors that bind covalently to the enzyme. | Exemestane |
| **Non-steroidal (Type II)** | Reversible inhibitors that bind to the heme group of the enzyme. | Letrozole, Anastrozole |

**Generations:**
*   **Third-Generation:** Highly selective and potent. Includes **Letrozole**, **Anastrozole**, and **Exemestane**. These are the most commonly used in current practice.

---

### **Indications in Gynecology**

#### **1. Ovulation Induction (Infertility)**
Aromatase inhibitors, particularly Letrozole, are increasingly used for ovulation induction, especially in women with Polycystic Ovarian Syndrome (PCOS).

*   **Role:** Used as an alternative to Clomiphene Citrate (CC), particularly in CC-resistant cases.
*   **Dosage:** Letrozole 2.5 mg to 5 mg orally daily for 5 days, typically starting on day 3 of the menstrual cycle.
*   **Advantages over Clomiphene Citrate:**
    *   **No Anti-estrogenic Effect on Endometrium:** Unlike CC, AIs do not deplete estrogen receptors. This results in better **endometrial thickness** and potentially better implantation rates.
    *   **Monofollicular Growth:** AIs are associated with a higher rate of monofollicular development, thereby reducing the risk of **multiple pregnancies** compared to gonadotropins or CC.
    *   **Shorter Half-life:** Rapid clearance (approx. 48 hours) compared to CC (weeks), reducing prolonged deleterious effects.

#### **2. Breast Cancer**
*   **Indication:** Treatment of **estrogen-receptor-positive (ER+)** breast cancer in **postmenopausal women**.
*   **Setting:**
    *   **Adjuvant Therapy:** Reduces the risk of recurrence.
    *   **Metastatic Disease:** Used as first-line endocrine therapy.
*   **Note:** In premenopausal women, the ovary produces abundant aromatase, and AIs alone may cause a reflex increase in gonadotropins, overcoming the blockade. Thus, they are primarily indicated in postmenopausal women or combined with ovarian suppression in premenopausal women.

#### **3. Endometriosis**
*   **Rationale:** Endometriotic implants express aromatase and can synthesize their own estrogen (local production). AIs target this local production, which is not suppressed by GnRH agonists or OCPs.
*   **Usage:** Often combined with progestins or oral contraceptives to prevent ovarian cyst formation in premenopausal women. Used for **rectovaginal** or refractory endometriosis and chronic pelvic pain.

#### **4. Uterine Leiomyomas (Fibroids)**
*   **Effect:** Can cause a reduction in fibroid size by inducing a hypoestrogenic state.
*   **Usage:** Considered for short-term preoperative shrinkage or in perimenopausal women, though GnRH agonists are more standard.

#### **5. Ovarian Cancer**
*   **Indication:** Relapsed or recurrent ovarian cancer, particularly those that are estrogen-receptor positive.
*   **Agents:** Letrozole, Anastrozole, Exemestane. They offer the advantage of low toxicity profiles.

---

### **Side Effects**

The side effect profile is generally related to profound estrogen suppression.

*   **Musculoskeletal:**
    *   **Arthralgia** (Joint pain) and myalgia.
    *   Increased risk of **osteoporosis** and bone fractures due to decreased bone mineral density.
*   **Vasomotor Symptoms:**
    *   **Hot flushes**.
    *   Night sweats.
*   **Reproductive/Genitourinary:**
    *   Vaginal dryness.
    *   Decreased libido.
*   **Systemic:**
    *   Fatigue, nausea, headache.
*   **Pregnancy Category X:** Contraindicated in pregnancy due to potential teratogenicity.

---

### **Comparison: Letrozole vs. Clomiphene Citrate**

| **Feature** | **Clomiphene Citrate (CC)** | **Letrozole (AI)** |
| :--- | :--- | :--- |
| **Mechanism** | SERM (Estrogen receptor antagonist/agonist) | Aromatase Inhibitor (Blocks estrogen synthesis) |
| **Half-life** | Long (weeks) | Short (approx. 48 hours) |
| **Endometrial Effect** | Anti-estrogenic (Thins endometrium) | No direct anti-estrogenic effect (Better thickness) |
| **Cervical Mucus** | Can make it thick/hostile | No adverse effect |
| **Multiple Pregnancy Risk** | Higher (Multifollicular growth) | Lower (Monofollicular growth favored) |
| **Primary Indication** | Traditional 1st line for Anovulation | PCOS, especially CC-resistant or obese patients |

---

### **Mnemonics**

*   **Aromatase Inhibitors Names:** "**ALEx**"
    *   **A**nastrozole
    *   **L**etrozole
    *   **Ex**emestane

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
