---
status: pending
tags: []
subject: Pharmacology
topic: Uterine Stimulants And Relaxants
up: 319
---

# Oxytocin

## Overview
*   Oxytocin is a peptide hormone secreted by the posterior pituitary gland (along with [[antidiuretic hormone]]).
*   It belongs to the pharmacological class of [[uterine stimulants]] (also known as [[oxytocics]] or ecbolics), which are agents that increase the motility and force of contractions of the [[uterus]].

## Synthesis and Storage
*   **Synthesis:** Produced in the supraoptic nucleus and paraventricular nucleus of the Adrenal Gland.
*   **Transport & Storage:** Transported down the neuronal axons and stored in the [[neurohypophysis]] (posterior pituitary).
*   **Release:** Secreted in response to specific physiological stimuli such as suckling, coitus, and parturition.

> [!warning] Diagram Alert
> pathway of oxytocin synthesis in the hypothalamus, axonal transport, and exocytotic release from the posterior pituitary in response to physiological stimuli

## Pharmacological Actions

### 1. Uterus
*   Stimulates rhythmic uterine contractions.
*   **Dose-dependent effects:**
    *   *Small doses* (via intravenous infusion): Increase the frequency and force of contractions with complete relaxation of the myometrium in between.
    *   *High doses*: Cause sustained (tetanic) contractions.
*   **Pregnancy effect:** The sensitivity of the uterus to oxytocin increases progressively during pregnancy. It reaches a peak at term due to the marked upregulation of oxytocin receptors driven by [[estrogen]].

### 2. Breast
*   Contracts the myoepithelial cells surrounding the mammary alveoli.
*   Causes the **[[milk ejection reflex]]** (milk let-down), which facilitates the expression of milk from the alveoli and ducts. 
*   *Note:* It does not increase actual milk production.

### 3. [[Omega-3 Fatty Acid#Cardiovascular System|Cardiovascular System]]
*   In high doses, it acts as a vasodilator, causing transient [[Postural Hypotension|hypotension]], reflex tachycardia, and facial flushing.

### 4. [[Kidney]]
*   Exhibits a weak antidiuretic action. High doses given with large volumes of IV fluids can cause significant water retention.

## Pharmacokinetics and Administration
*   Being a peptide, it gets destroyed in the gastrointestinal tract and is **not effective orally**.
*   **Routes:** Administered via intravenous infusion (preferred for labor), intramuscular injection, or intranasal spray.
*   **Half-life:** Has a very short plasma half-life. This is highly advantageous in obstetrics because the intensity of action can be precisely controlled by adjusting the IV drip rate, and the effect terminates quickly if hyperstimulation occurs.

## Therapeutic Uses

**Mnemonic for Uses:** **I AM PO**
*   **I**nduction of labour
*   **A**ugmentation of labour
*   **M**ilk let-down (Breast engorgement)
*   **P**ostpartum haemorrhage
*   **O**xytocin challenge test

### 1. Induction of Labour
*   It is the **drug of choice** for inducing labour.
*   **Advantages:**
    *   Short half-life allows exact titration of the dose.
    *   Allows normal relaxation of the uterus between contractions, ensuring adequate placental blood supply and preventing fetal hypoxia.
    *   Does not contract the lower uterine segment, thus allowing unhindered fetal descent.

### 2. Augmentation of Labour
*   Used to accelerate labour when uterine contractions are weak or not progressing effectively.

### 3. Postpartum Haemorrhage (PPH)
*   **Drug of choice** for the prevention and treatment of PPH.
*   Forceful contraction of the uterine muscle compresses the bleeding blood vessels passing through its meshwork, rapidly arresting the haemorrhage from the inner surface exposed by placental separation.
*   It is safe to use in hypertensive women (unlike ergometrine, which is strictly contraindicated).

### 4. [[Breast feeding problems#Breast Engorgement|Breast Engorgement]]
*   Administered as an intranasal spray a few minutes before suckling to facilitate milk let-down in mothers experiencing an inefficient milk ejection reflex.

### 5. Oxytocin Challenge Test
*   Used to assess uteroplacental adequacy in high-risk pregnancies. Oxytocin is infused at very low concentrations to elicit mild contractions; a marked increase in fetal heart rate indicates inadequacy.

## Adverse Effects
*   **Uterine hyperstimulation:** Can lead to fetal distress (due to impaired placental blood flow) and, rarely, [[uterine rupture]].
*   **Water intoxication:** Due to its antidiuretic hormone-like action, especially when prolonged high doses are administered with large volumes of electrolyte-free IV fluids.
*   **Cardiovascular:** Hypotension and [[tachycardia]] (typically seen with rapid IV bolus doses).
*   Placental abruption.

## Contraindications
Oxytocin administration is strictly avoided in scenarios where normal vaginal delivery is unsafe or impossible:
*   Fetal distress
*   [[Cephalopelvic disproportion]]
*   Abnormal fetal presentation (e.g., transverse lie)
*   Previous classical caesarean section or major uterine surgery
*   [[Placenta previa]]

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
