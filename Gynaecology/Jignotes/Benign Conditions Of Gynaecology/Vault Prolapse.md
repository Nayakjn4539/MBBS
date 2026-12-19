---
status: pending
tags: []
subject: Gynaecology
topic: Benign Conditions Of Gynaecology
up: 183
---
# Vault Prolapse

**Vault prolapse** is defined as the descent of the vaginal cuff (vaginal apex) below its normal position, resulting in the eversion of the vagina. It is a condition specifically seen in patients who have undergone a total [[hysterectomy]]. The condition represents a failure of the apical support mechanisms of the uterus and vagina.

To prevent vault prolapse after hysterectomy, uterosacral ligament suspension should be performed prophylactically.

---

### Etiopathogenesis and Anatomy

The primary defect involves **Level I support** (DeLancey's levels of support) of the vagina.

*   **Mechanism:** The vaginal apex is normally suspended by the cardinal ligaments and uterosacral ligaments to the pelvic sidewall and sacrum. Loss of this suspension allows the vagina to invert.
*   **Association:** Vault prolapse is frequently associated with an enterocele (herniation of the pouch of Douglas containing small bowel).

**Risk Factors:**
*   **Previous Hysterectomy:** The primary predisposing factor.
*   **Menopause:** Estrogen deficiency leads to atrophy of connective tissues.
*   **Chronic Intra-abdominal Pressure:** Chronic cough, constipation, obesity.
*   **Parity:** Multiparity contributes to pelvic floor weakness.
*   **Connective Tissue Disorders:** E.g., [[Ehlers-Danlos syndrome]].

---

### Clinical Features

Patients may present with a variety of symptoms related to the bulge and dysfunction of adjacent organs.

*   **Sensation of a Bulge:** "Something coming down" per vaginum.
*   **Pelvic Pressure:** Heaviness or dragging sensation in the pelvis.
*   **Urinary Symptoms:**
    *   Stress urinary incontinence (if associated cystocele).
    *   Urinary retention (kinking of the urethra in severe prolapse).
*   **Bowel Symptoms:** Difficulty in defecation (if associated rectocele/enterocele).
*   **Sexual Dysfunction:** [[Dyspareunia]] or inability to have intercourse.
*   **Ulceration:** Decubitus ulcer may form on the prolapsed tissue due to friction.

> [!warning] Diagram Alert
> Sagittal view of the female pelvis showing eversion of the vaginal vault post-hysterectomy

---

### Diagnosis and Staging

Diagnosis is clinical, typically confirmed by the **Valsalva maneuver** during a pelvic examination.

*   **Examination:** The patient is examined in the lithotomy position. A Sims speculum or a bivalve speculum (disassembled) is used to visualize the vaginal apex.
*   **Quantification:** The degree of prolapse is graded using the **POP-Q (Pelvic Organ Prolapse Quantification)** system, which measures the descent relative to the [[External Genitalia#Hymen|hymen]].

---

### Prevention

Prevention is crucial at the time of the primary hysterectomy.

*   **McCall Culdoplasty:** During vaginal hysterectomy, the uterosacral ligaments are plicated and attached to the vaginal cuff to obliterate the cul-de-sac and support the vault.
*   **Uterosacral Ligament Suspension:** Attaching the vaginal cuff to the uterosacral ligaments prevents future apical descent.

---

### Management

Management depends on the severity of symptoms, the patient's age, comorbidities, and desire for sexual function.

#### 1. Conservative Management
Indicated for patients unfit for surgery, those desiring future childbearing, or mild symptomatic cases.

*   **Pessaries:** Mechanical devices inserted into the vagina to support the vault.
    *   *Types:* Ring pessary, Gellhorn pessary, or Cube pessary.
    *   *Care:* Requires regular removal and cleaning to prevent erosions.
*   **Pelvic Floor Muscle Training:** Kegel exercises to strengthen the levator ani muscles.

#### 2. Surgical Management
Surgery is the definitive treatment for symptomatic vault prolapse. It is categorized into obliterative and reconstructive procedures.

**A. Vaginal Approach**
Preferred in elderly patients or those with medical comorbidities as it is less invasive.

*   **Sacrospinous Ligament Fixation (SSLF):**
    *   The vaginal vault is sutured to the sacrospinous ligament (usually unilateral, on the right side to avoid the sigmoid colon).
    *   *Complication:* Risk of pudendal nerve or vessel injury.
*   **Uterosacral Ligament Suspension (USLS):**
    *   The vaginal vault is suspended to the remnants of the uterosacral ligaments.
    *   Can be done prophylactically or therapeutically.
*   **Le Fort Colpocleisis:**
    *   *Indication:* Elderly women who are **no longer sexually active**.
    *   *Procedure:* The vaginal walls are sutured together, obliterating the vaginal canal.
    *   *Advantage:* High success rate, short operative time, can be done under regional anesthesia.

**B. Abdominal Approach**
Preferred for younger women, sexually active patients, or those with recurrent prolapse.

*   **Abdominal Sacrocolpopexy (ASC):**
    *   Considered the **Gold Standard** for vault prolapse repair.
    *   *Procedure:* A synthetic graft (mesh) is attached to the vaginal vault and suspended to the anterior longitudinal ligament of the sacrum (typically at S1-S2 level).
    *   *Route:* Can be performed via open laparotomy, laparoscopy, or robotics.
    *   *Advantages:* Provides the best long-term anatomic support and preserves vaginal length for sexual function.

**Table: Comparison of Surgical Approaches for Vault Prolapse**

| Feature | **Abdominal Sacrocolpopexy** | **Sacrospinous Fixation / USLS** | **Colpocleisis** |
| :--- | :--- | :--- | :--- |
| **Route** | Abdominal / Laparoscopic | Vaginal | Vaginal |
| **Durability** | High (Gold Standard) | Moderate | High |
| **Sexual Function** | Preserved | Preserved | **Lost** |
| **Invasiveness** | High | Moderate | Low |
| **Recovery** | Slower | Faster | Fastest |
| **Ideal Candidate** | Young, sexually active, low surgical risk | Elderly, sexually active, or medical risks | Elderly, not sexually active, high risk |

---

### Mnemonic for Management Options
**"SUP"** for Vaginal Reconstructive Surgeries:
*   **S** - Sacrospinous fixation
*   **U** - Uterosacral suspension
*   **P** - **P**revent with McCall Culdoplasty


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
