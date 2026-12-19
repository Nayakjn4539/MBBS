---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Adrenergic Drugs
up: 100
---

# Alpha Adrenergic Blockers

### Classification of Alpha Adrenergic Blockers

**Non-Selective $\alpha$-Blockers (Block both $\alpha_1$ and $\alpha_2$)**
*   **Irreversible:** [[Phenoxybenzamine]].
*   **Reversible (Competitive):** [[Phentolamine]], Tolazoline.

**Selective $\alpha_1$-Blockers**
*   **Systemic (for Hypertension & BPH):** [[Prazosin]], Terazosin, Doxazosin, Alfuzosin.
*   **Prostate-specific ($\alpha_{1A}$ selective):** Tamsulosin, Silodosin.

**Selective $\alpha_2$-Blockers**
*   Yohimbine. (These have limited clinical utility).

---

### [[Bicarbonate Buffer#Mechanism of Action|Mechanism of Action]] and Pharmacodynamics

*   **Vascular Smooth Muscle:** Normal sympathetic control of the vasculature occurs largely through agonist actions on alpha-1 adrenergic receptors. Blockade of these receptors reduces sympathetic tone of blood vessels, resulting in decreased peripheral vascular resistance and lowered [[blood pressure]].
*   **Cardiac Response:** The lowered blood pressure induces reflex tachycardia. This cardiac stimulation is greatly accentuated with non-selective $\alpha$-blockers because they also block presynaptic alpha-2 adrenergic receptors, leading to enhanced release of [[norepinephrine]] from cardiac sympathetic nerves.
*   **Genitourinary Tract:** Blockade of $\alpha_1$ receptors (specifically $\alpha_{1A}$) relaxes smooth muscle in the [[prostate gland]] and the bladder neck, which relieves outflow obstruction.

> [!warning] Diagram Alert
> flowchart showing mechanism of alpha blockade leading to vasodilation, decreased peripheral vascular resistance, and subsequent reflex tachycardia

---

### Therapeutic Uses

#### 1. [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]
*   Pheochromocytoma is a catecholamine-secreting tumor of the [[adrenal medulla]].
*   **Phenoxybenzamine** is used preoperatively (for 1 to 3 weeks) to control episodes of severe hypertension and minimize adverse effects of excess catecholamines like myocardial injury and contraction of plasma volume. It is also the definitive therapy for inoperable or malignant pheochromocytoma.
*   **Phentolamine** is used for short-term control of hypertension during surgery and for the phentolamine test (a pharmacological diagnostic tool).

#### 2. [[Benign Prostatic Hyperplasia]] (BPH)
*   $\alpha_1$-blockers are preferred for providing symptomatic relief of urination disorders associated with an enlarged prostate.
*   **Tamsulosin** and **Silodosin** are highly specific for $\alpha_{1A}$ receptors in the prostate, providing relief from outflow obstruction with minimal effects on blood pressure.
*   **Prazosin**, **Terazosin**, and **Doxazosin** can be used if the patient has co-existing [[Systemic hypertension|hypertension]] along with Benign Prostatic Hyperplasia.

#### 3. Hypertension
*   Selective $\alpha_1$-blockers (e.g., Prazosin, Terazosin, Doxazosin) are used for mild-to-moderate hypertension, although they are generally not first-line agents unless compelling indications (like BPH) are present.
*   Non-selective blockers are contraindicated for essential hypertension due to severe [[postural hypotension]] and reflex tachycardia.

#### 4. Other Uses
*   **[[Scorpion sting]] envenomation:** Prazosin is the drug of choice to counteract severe sympathetic overactivity and [[Hemodynamic Pulmonary Edema|pulmonary edema]] caused by scorpion venom.
*   **Peripheral Vascular Disease & [[Raynaud's Phenomenon]]:** Alpha blockers like Phenoxybenzamine and Prazosin have been utilized to improve peripheral blood flow.
*   **Cheese Reaction:** Phentolamine is administered intravenously to treat severe hypertensive crisis caused by interactions between MAO inhibitors and tyramine-rich foods.

---

### [[Oral Contraceptive Pills#Adverse Effects|Adverse Effects]]

*   **Postural Hypotension (Orthostatic Hypotension):** Very common, especially during the initiation of therapy (known as the "first-dose effect" with Prazosin), leading to dizziness, fatigue, and fainting upon standing.
*   **Reflex Tachycardia and Palpitations:** More severe with non-selective agents.
*   **Nasal Congestion:** Due to vasodilation of the nasal mucosal blood vessels.
*   **Ejaculatory Dysfunction:** Retrograde ejaculation or inhibition of ejaculation is a notable side effect, particularly with Silodosin and Phenoxybenzamine.
*   **Intraoperative Floppy Iris Syndrome:** An ocular complication associated strongly with Tamsulosin.

---

### Mnemonic
To remember the major adverse effects of $\alpha$-blockers, use the mnemonic **"F-A-I-N-T"**:
*   **F**irst-dose syncope (Postural hypotension)
*   **A**rrhythmia / Reflex tachycardia
*   **I**ris (Intraoperative floppy iris syndrome with Tamsulosin)
*   **N**asal congestion
*   **T**rouble with ejaculation (Retrograde ejaculation)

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
