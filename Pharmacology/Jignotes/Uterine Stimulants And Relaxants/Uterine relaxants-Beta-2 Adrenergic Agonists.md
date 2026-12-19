---
status: pending
tags: []
subject: Pharmacology
topic: Uterine Stimulants And Relaxants
up: 326
---

# Uterine relaxants-Beta-2 Adrenergic Agonists

# [[Uterine Relaxants]]: Beta-2 Adrenergic Agonists ([[Tocolytics]])

## Mechanism of Action
- **Target Receptors:** These agents selectively bind to and activate beta-2 adrenergic receptors located on the myometrium (uterine smooth muscle).
- **Signal Transduction:** Activation of the receptor stimulates the enzyme adenylyl cyclase, which in turn catalyzes the conversion of [[Adenosine Triphosphate|ATP]] to [[cyclic AMP]] ([[Adenylyl Cyclase-cAMP System\|cAMP]]).
- **Intracellular Response:** Elevated intracellular cAMP activates protein kinase A (PKA). This kinase promotes the sequestration of [[calcium]] into the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] and decreases the affinity of [[myosin light chain kinase]] for calcium.
- **Result:** Decreased interaction between actin and myosin, leading to profound uterine relaxation and cessation of contractions.

> [!warning] Diagram Alert
> Flowchart showing the activation of Beta-2 receptor leading to increased cAMP, decreased intracellular calcium, and subsequent relaxation of the myometrium

## Important Drugs
| Drug | Characteristics |
|---|---|
| **Ritodrine** | The prototype beta-2 agonist specifically developed and widely utilized as a tocolytic agent for uterine relaxation. |
| **Terbutaline** | Commonly used as a rapid-acting tocolytic via subcutaneous or intravenous routes. |
| **Salbutamol** | A standard bronchodilator that also possesses significant tocolytic properties. |
| **Isoxsuprine** | An older beta-2 agonist that causes both uterine relaxation and peripheral vasodilation. |

*Mnemonic to remember Beta-2 Agonist Tocolytics:*
**R**eally **T**ired of **S**eeing **I**nfants (Prematurely)
- **R**itodrine
- **T**erbutaline
- **S**albutamol
- **I**soxsuprine

## Clinical Indications
- **Management of Premature Labour / Preterm Labour:** The primary indication is to arrest uterine contractions and delay premature delivery.
- **Window for Corticosteroids:** Delaying delivery provides a crucial 48-hour window to administer antenatal corticosteroids (e.g., [[dexamethasone]] or betamethasone) to the mother, which accelerates [[Acute Respiratory Distress Syndrome|fetal lung maturity]] and reduces the risk of [[neonatal respiratory distress syndrome]].
- **In utero Transfer:** Provides sufficient time to physically transfer the mother to a specialized medical center equipped with a neonatal intensive care unit (NICU).
- **Uterine Hyperstimulation:** Used to relax a hyperactive or tetanic uterus in cases of fetal distress occurring during active labour.

## Pharmacological Adverse Effects 
Because these drugs distribute systemically, their effects are not solely limited to the [[uterus]], resulting in numerous maternal and fetal side effects.

### Maternal Adverse Effects
- **Cardiovascular:**
  - *[[Tachycardia]]* and *Palpitations*: Occur due to direct stimulation of cardiac beta-1 receptors (at higher doses) and as a reflex response to peripheral vasodilation.
  - *Hypotension*: Caused by beta-2 mediated relaxation of vascular smooth muscle.
  - *[[Cardiac Arrhythmias]]* and *Myocardial Ischemia*.
  - *Pulmonary Edema*: A rare but highly dangerous complication, especially when administered concurrently with large volumes of intravenous fluids or corticosteroids.
- **Metabolic:**
  - *[[Diabetes Mellitus|Hyperglycemia]]*: Stimulation of beta-2 receptors in the liver increases [[glycogenolysis]].
  - *[[Hypokalemia]]*: Beta-2 activation drives potassium into the intracellular space by enhancing Na+/K+ ATPase activity.
- **Neurological/Muscular:**
  - *Tremors*: Caused by action on beta-2 receptors in skeletal muscle.
  - *Restlessness* and *Anxiety*.

### Fetal & Neonatal Adverse Effects
- **Fetal Tachycardia**: The drugs easily cross the placental barrier and directly stimulate the fetal heart rate.
- **Neonatal [[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia|Hypoglycemia]]**: Maternal hyperglycemia induces increased fetal insulin secretion. Upon birth, the baby is abruptly cut off from the maternal glucose supply, leading to rebound hypoglycemia.

## Contraindications
The use of beta-2 agonists as tocolytics should be avoided in the following scenarios:
- Maternal [[Cardiovascular Diseases|cardiovascular disease]], [[ischemic heart disease]], or cardiac arrhythmias.
- Uncontrolled maternal[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]] or diabetes mellitus (due to the risk of worsening hyperglycemia and [[Metabolic Acidosis|ketoacidosis]]).
- [[Eclampsia]] or severe [[preeclampsia]].
- [[Antepartum hemorrhage]] (e.g., [[placenta previa]], [[abruptio placentae]]).
- Chorioamnionitis (infection of the fetal membranes, where immediate delivery is indicated).
- Intrauterine fetal death or lethal fetal anomalies.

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
