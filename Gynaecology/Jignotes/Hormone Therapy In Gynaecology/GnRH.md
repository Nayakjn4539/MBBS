---
status: pending
tags: []
subject: Gynaecology
topic: Hormone Therapy In Gynaecology
up: 124
---


# Gonadotropin-Releasing Hormone (GnRH)

**Gonadotropin-Releasing Hormone (GnRH)**, also known as Luteinizing Hormone-Releasing Hormone (LHRH), is a pivotal hormone in reproductive physiology and a key target in gynecologic hormone therapy. It is a decapeptide synthesized by neurons in the Adrenal Gland and controls the secretion of [[gonadotropins]] ([[follicle-stimulating hormone]] (FSH) and [[luteinizing hormone]] (LH)) from the anterior pituitary.

### Physiology and Mechanism of Action

*   **Source:** Produced by neurons primarily located in the **arcuate nucleus** of the hypothalamus.
*   **Structure:** It is a decapeptide (10 amino acids) derived from a larger precursor protein.
*   **Secretion Pattern:** GnRH secretion is **pulsatile**.
    *   **Pulsatile release** is essential for physiological gonadotropin secretion and follicular growth.
    *   **Continuous release** or administration leads to receptor **down-regulation** and desensitization.
*   **Mechanism:** GnRH binds to specific receptors on the surface of pituitary gonadotrophs.
    *   **Intermittent exposure:** Up-regulates receptors ("autopriming"), increasing sensitivity.
    *   **Continuous exposure:** Down-regulates receptors, decreasing their number and sensitivity, eventually suppressing FSH and LH secretion.

> [!warning] Diagram Alert
> Hypothalamic-Pituitary-Gonadal Axis showing pulsatile GnRH release stimulating the pituitary to release LH and FSH, which act on the ovaries.

### GnRH Analogues in Therapy

Native GnRH has a very short half-life (2-4 minutes) and is rapidly degraded. For clinical use, synthetic analogues have been developed by modifying amino acids to increase potency and half-life. These are classified into **Agonists** and **Antagonists**.

#### 1. GnRH Agonists

GnRH agonists are initially stimulatory but eventually suppressive when used continuously.

*   **Mechanism of Action:**
    1.  **Flare Effect:** Initially, agonists bind to receptors and stimulate a massive release of stored FSH and LH (the "flare"), leading to a temporary increase in ovarian steroid production.
    2.  **Desensitization/Down-regulation:** With continuous administration (over 10–14 days), the pituitary receptors become desensitized and down-regulated. This uncouples receptor signaling and depletes gonadotropin pools.
    3.  **Result:** A state of **hypogonadotropic hypogonadism** (chemical menopause) characterized by low [[Cholesterol to steroid hormones|estradiol]] and [[progesterone]] levels.

*   **Common Preparations:**
    *   **Injectable (IM/SC):** Leuprolide, Triptorelin, Goserelin.
    *   **Intranasal:** Nafarelin, Buserelin (lower absorption, milder suppression).
    *   **Depot formulations:** Allow for monthly or trimonthly administration.

*   **Clinical Uses in Gynecology:**
    *   **Uterine Fibroids:** Used preoperatively to shrink fibroids (reducing size by up to 50% in 3 months) and correct [[Definition and Classification of Anemia|anemia]] by inducing amenorrhea. It also facilitates hysteroscopic or laparoscopic surgery.
    *   **[[Endometriosis]]:** Suppresses ovarian estrogen production, causing atrophy of endometrial implants and pain relief.
    *   **Infertility/ART:** Used in Controlled Ovarian Hyperstimulation protocols to prevent premature LH surges.
    *   **Central Precocious Puberty:** Continuous stimulation suppresses the premature pulsatile release.
    *   **[[Premenstrual Syndrome]] (PMS):** Specifically severe forms (PMDD), by suppressing the ovarian cycle.
    *   **Dysfunctional Uterine Bleeding:** As a second-line treatment to induce amenorrhea.

*   **Side Effects (Hypoestrogenic):**
    *   **Vasomotor symptoms:** Hot flushes (most common).
    *   **Genitourinary atrophy:** Vaginal dryness, dyspareunia.
    *   **Bone loss:** Osteopenia/osteoporosis with prolonged use (>6 months).
    *   **Mood changes:** Depression, liability.

*   **Add-Back Therapy:**
    *   To mitigate side effects (bone loss, hot flushes) during long-term therapy (>6 months), low doses of **estrogen and progestin** (e.g., low-dose OCPs or HRT) are administered concurrently. This maintains bone density without negating the therapeutic effect on the underlying condition (like endometriosis).

#### 2. GnRH Antagonists

GnRH antagonists bind competitively to GnRH receptors and block them immediately.

*   **Mechanism of Action:**
    *   **Competitive Blockade:** They bind to pituitary GnRH receptors without activating them.
    *   **Immediate Effect:** Rapid suppression of FSH and LH secretion occurs within hours (dose-dependent).
    *   **No Flare Effect:** Unlike agonists, they do not cause an initial surge of gonadotropins.

*   **Common Preparations:**
    *   Cetrorelix
    *   Ganirelix
    *   Degarelix
    *   **Elagolix** (Oral non-peptide antagonist, specifically for endometriosis/fibroids).

*   **Clinical Uses:**
    *   **[[Assisted Reproductive Technology]] (ART):** To prevent premature LH surges during ovarian stimulation. They allow for shorter treatment protocols compared to agonists.
    *   **Uterine Fibroids:** Can be used to decrease fibroid size without the initial stimulatory flare.
    *   **Endometriosis:** Emerging oral antagonists are used for pain management.

*   **Advantages over Agonists:**
    *   Rapid onset of action.
    *   Avoidance of the initial "flare" symptoms (e.g., cyst formation, temporary worsening of pain).
    *   Shorter duration of treatment in IVF cycles.

### Comparison Table: Agonists vs. Antagonists

| Feature | **GnRH Agonists** | **GnRH Antagonists** |
| :--- | :--- | :--- |
| **Action** | Initial stimulation (flare), then suppression | Immediate suppression |
| **Mechanism** | Receptor down-regulation/desensitization | Competitive receptor blockade |
| **Onset of Suppression** | Slow (7–14 days) | Rapid (hours) |
| **Flare Effect** | Yes (can worsen symptoms initially) | No |
| **Recovery** | Slower pituitary recovery after stopping | Rapid recovery of pituitary function |
| **Use in IVF** | Long protocols (start mid-luteal) | Short protocols (start mid-follicular) |
| **Examples** | Leuprolide, Goserelin, Nafarelin | Cetrorelix, Ganirelix |

### Mnemonic for Side Effects
**"HOT BONE"**
*   **HOT** flushes (Vasomotor symptoms)
*   **B**one loss (Osteoporosis)
*   **O**ther (Vaginal dryness, mood swings)
*   **N**o periods (Amenorrhea - desired effect)
*   **E**strogen deficiency state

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
