---
status: pending
tags: []
subject: Pharmacology
topic: Uterine Stimulants And Relaxants
up: 323
---

# Ergot Alkaloids-Methylergometrine

### **Ergot Alkaloids: Methylergometrine and Ergometrine**

**Overview**
*   **Ergot** is the dried sclerotium of the fungus *Claviceps purpurea* which grows on the rye plant.
*   **[[Ergot alkaloids]]** contain potent bioactive compounds including ergotamine, ergonovine (also known as **ergometrine**), and its semisynthetic derivative **methylergonovine** (or **methylergometrine**).
*   While ergotamine and its derivatives are primarily used for managing migraine headaches, ergometrine and methylergometrine are exclusively used as **[[uterine stimulants]]** (uterotonics) in obstetric practice.

#### **Mechanism of Action**
*   **Uterotonic Action**: The primary action is to stimulate strong contractions of the myometrium. This is believed to result from partial agonistic action on **5-HT2 receptors** (serotonin receptors) and **alpha-adrenergic receptors**.
*   **Other Receptors**: They possess very weak agonistic and practically no antagonistic action on vascular alpha-adrenergic receptors (hence, systemic vasoconstriction is not as significant compared to other ergot alkaloids). They also act as weak dopaminergic agonists on pituitary lactotropes and the chemoreceptor trigger zone (CTZ).

#### **Pharmacological Actions**

**1. [[Uterus]]**
*   **Effect**: Increases the force, frequency, and duration of uterine contractions.
*   **Dose-dependent response**:
    *   **Low doses**: Contractions are phasic with normal relaxation phases in between.
    *   **Moderate doses**: Raises the basal tone of the uterus.
    *   **High doses**: Produces sustained, tetanic uterine contracture.
*   **Sensitivity**: The gravid uterus is highly sensitive to these drugs. A marked increase in sensitivity occurs at term and in the early puerperium. The stimulant action prominently involves the lower segment of the uterus as well.

**2. [[Omega-3 Fatty Acid#Cardiovascular System|Cardiovascular System]] (CVS)**
*   Ergometrine and methylergometrine are much weaker vasoconstrictors than ergotamine and have a low propensity to cause endothelial damage.
*   They can raise [[blood pressure]] (BP), but this is generally not clinically significant at the standard doses used in obstetrics.

**3. [[Central Nervous System]] (CNS) and [[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal Tract]] (GIT)**
*   No overt CNS effects occur at usual doses. High doses can produce complex actions via partial agonistic/antagonistic interactions with adrenergic, serotonergic, and dopaminergic receptors in the brain.
*   They have a low emetic potential compared to ergotamine, though vomiting can still occur via the stimulation of dopamine D2 receptors in the CTZ.
*   High doses can increase [[peristalsis]] in the GIT.

#### **Pharmacokinetics**
*   **Administration**: Can be given orally, sublingually, intramuscularly (IM), or intravenously (IV).
*   **Onset and Duration**: They have a very rapid onset of action. After IV administration, the uterotonic effect can be observed within 10 minutes. The effect typically lasts for 3 to 6 hours.
*   **Metabolism**: The plasma half-life of methylergometrine is between 0.5 and 2 hours.

#### **Therapeutic Uses**
*   **[[Postpartum Hemorrhage]] (PPH)**: The principal and almost exclusive indication is the prevention and treatment of postpartum hemorrhage. The sustained uterine contraction mechanically compresses the bleeding maternal blood vessels at the placental attachment site.
*   *Clinical Pearl*: They are **never** used for the induction or initiation of labor. The sustained, high-tone uterine contractions they produce would lead to severe fetal hypoxia and potential uterine rupture.

#### **Adverse Effects**
*   **Gastrointestinal**: Nausea and vomiting (due to direct CTZ stimulation).
*   **Cardiovascular**: Vasoconstriction leading to an increase in blood pressure, which may be associated with blurred vision and headache.
*   **Ischemic Events**: Rarely, vasospasm of the coronary arteries can occur, resulting in chest pain or [[angina pectoris]].

#### **Contraindications**
*   **Pregnancy**: Strictly contraindicated in patients who are pregnant. Administration before the delivery of the fetus is known to cause severe fetal distress, fetal hypoxia, and miscarriage.
*   **Cardiovascular Disease**: Contraindicated in patients with a history of [[ischemic heart disease]], [[Systemic hypertension|hypertension]], [[preeclampsia]], and peripheral vascular disease due to their potential vasoconstrictive effects.

> [!warning] Diagram Alert
> Flowchart illustrating the binding of methylergometrine to 5-HT2 and alpha-adrenergic receptors on the myometrium, leading to an increase in intracellular calcium, resulting in sustained uterine contraction and mechanical compression of uterine blood vessels

#### **Summary Profile**

| Feature | Methylergometrine / Ergometrine |
| :--- | :--- |
| **Drug Class** | Amine derivative of Ergot alkaloids |
| **Primary Receptors** | Partial agonist at 5-HT2 receptors and alpha-adrenergic receptors |
| **Target Organ** | Uterus (myometrium) |
| **Primary Action** | Uterine stimulant (produces sustained contractions and increased basal tone) |
| **Major Indication** | Prophylaxis and treatment of Postpartum Hemorrhage |
| **Induction of Labor** | **Absolutely Contraindicated** (causes fetal hypoxia) |
| **Vascular Effect** | Weak vasoconstriction (can cause mild BP elevation and rarely angina) |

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
