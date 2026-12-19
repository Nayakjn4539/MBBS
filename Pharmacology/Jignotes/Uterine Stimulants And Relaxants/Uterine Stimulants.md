---
status: pending
tags: []
subject: Pharmacology
topic: Uterine Stimulants And Relaxants
up: 318
---

# Uterine Stimulants

### Uterine Stimulants (Oxytocics / Ecbolics)

Uterine stimulants, also known as [[oxytocics]] or ecbolics, are pharmacological agents that increase the tone, frequency, and amplitude of uterine contractions. They are primarily employed in obstetrics for the induction or augmentation of labor, cervical ripening, and the prevention or management of [[postpartum hemorrhage]] (PPH). 

The three major classes of uterine stimulants are **[[Oxytocin]]**, **[[Ergot alkaloids]]**, and **[[Prostaglandins]]**.

---

#### 1. Oxytocin
Oxytocin is an endogenous peptide hormone and the drug of choice for initiating and augmenting labor.
*   **Synthesis and Storage:** It is synthesized in the supraoptic and paraventricular nuclei of the [[Adrenal Gland\|hypothalamus]] and transported along the axons to be stored in the posterior pituitary (neurohypophysis) alongside [[Antidiuretic Hormone|ADH]] (antidiuretic hormone).
*   **Physiological Release:** The hormone is released in response to stimuli such as suckling, coitus, and parturition.
*   **Pharmacological Effects:** In small, controlled doses administered as an intravenous infusion in a full-term uterus, it effectively induces rhythmic uterine contractions.
*   **Therapeutic Uses:**
    *   **[[Indications and Contraindications of Labour#Induction of Labor|Induction of labor]]:** It is the standard drug of choice. It is administered via an infusion pump as a diluted intravenous solution. Typical protocols begin with an initial dose of 6 mIU/min, which is gradually advanced up to 40 mIU/min depending on the clinical response.
    *   **Augmentation of labor:** Used when the natural progression of labor is inadequate.
    *   **Postpartum hemorrhage (PPH):** Used for prophylaxis and active treatment.
*   **Adverse Effects and Precautions:** 
    *   **Uterine hyperstimulation:** Can manifest as too-frequent contractions (more than five in a 10-minute interval) or uterine tetany. This risks fetal distress and [[uterine rupture]]. If hyperstimulation occurs, the infusion must be halted immediately.
    *   Due to structural similarities with ADH, high doses can lead to fluid retention and water intoxication.

#### 2. Ergot Alkaloids
These are potent uterotonic agents derived from the fungus *Claviceps purpurea* that primarily produce sustained, tetanic contractions of the uterus.
*   **Drugs:** Ergometrine (also called Ergonovine) and Methylergometrine.
*   **Mechanism of Action:** They are amine ergot alkaloids that act as partial agonists at 5-HT2 receptors and alpha-adrenergic receptors. Their most prominent pharmacological action is the powerful and sustained contraction of the myometrium. 
*   **Pharmacokinetics:** After intravenous administration, the uterotonic effect is observed within 10 minutes. The plasma half-life of methylergonovine ranges between 0.5 and 2 hours.
*   **Therapeutic Uses:**
    *   Exclusively used in obstetrics for the **prevention and treatment of postpartum hemorrhage**.
*   **Contraindications:** 
    *   **Do NOT use for initiation of labor:** Because they cause sustained (tetanic) contractions rather than rhythmic ones, they can lead to severe fetal hypoxia.
    *   Contraindicated during pregnancy as they cause fetal distress and miscarriage. 
    *   Contraindicated in patients with obstructive vascular disease or severe [[Systemic hypertension|hypertension]] due to their vasoconstrictive properties.

#### 3. Prostaglandins
Prostaglandins are lipid compounds that stimulate myometrial contractions and promote cervical changes, effectively mimicking the natural physiological processes of labor.
*   **Drugs:** 
    *   **[[Misoprostol]]:** A synthetic derivative of PGE1.
    *   **Dinoprostone:** PGE2 analogue.
    *   **Carboprost:** A PGF2Î± derivative.
*   **Therapeutic Uses:**
    *   **Cervical ripening and Induction of labor:** Misoprostol is widely used (often off-label) either orally (e.g., 100 Âµg) or vaginally (e.g., 25 Âµg). It offers a highly cost-effective alternative for inducing cervical ripening.
    *   *[[Physiology/Jignotes/Contraception/Medical Termination of Pregnancy]]] (Abortion).**
    *   **Postpartum hemorrhage:** Carboprost is actively utilized in managing PPH refractory to oxytocin.
*   **Adverse Effects and Precautions:** 
    *   Uterine hyperstimulation and the rare risk of uterine rupture.
    *   If a patient is on misoprostol, it must be discontinued for at least 3 hours before initiating oxytocin therapy to prevent overlapping toxicity.
    *   Gastrointestinal side effects (nausea, vomiting, diarrhea) are common.

---
### Summary Table: Uterine Stimulants

| Drug Class | Important Examples | Clinical Indications | Key Adverse Effects / Precautions |
| :--- | :--- | :--- | :--- |
| **Hormone** | Oxytocin | Labor induction, labor augmentation, PPH management. | Uterine hyperstimulation, fetal distress, water intoxication. Administer strictly via infusion pump. |
| **Ergot Alkaloids** | Ergometrine, Methylergometrine | Prophylaxis and treatment of PPH. | **Contraindicated for labor induction** (causes fetal hypoxia). Avoid in pregnancy and severe hypertension. |
| **Prostaglandins** | Misoprostol, Dinoprostone, Carboprost | Cervical ripening, labor induction, medical abortion, PPH. | Uterine rupture, GI distress. Must stop misoprostol 3 hours prior to giving oxytocin. |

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
