---
status: pending
tags: []
subject: Obstetrics
topic: Hypertensive Disorders In Pregnancy
up: 128
---

# Chronic Hypertension

### Definition and Diagnosis
Chronic hypertension in the context of pregnancy is defined as [[blood pressure]] $\ge$ 140/90 mm Hg that is documented to precede the pregnancy or is identified before 20 weeks of gestation. 
*   Unlike [[gestational hypertension]] or [[preeclampsia]], which are pregnancy-induced, this condition is a pre-existing medical disorder.
*   A history of repeated pregnancies complicated by gestational hypertension or early-onset preeclampsia is a strong risk marker for latent chronic hypertension.

### Etiology and Comorbidities
While the vast majority of cases represent essential hypertension, secondary causes such as underlying renal disease or endocrine disorders must be ruled out. Common comorbidities associated with chronic hypertension include:
*   Pregestational diabetes
*   [[Obesity]]
*   Thyroid disorders
*   Collagen-vascular disease (e.g., [[systemic lupus erythematosus]])

### Maternal and Fetal Complications
The presence of chronic hypertension significantly increases the risk of adverse outcomes for both the mother and the fetus.

| Maternal Complications | Fetal/Neonatal Complications |
| :--- | :--- |
| Superimposed preeclampsia | Intrauterine growth restriction (IUGR) |
| Placental abruption | Prematurity |
| Preterm delivery | Increased [[perinatal mortality]] |
| Cerebrovascular hemorrhage | |
| Cardiac failure | |
| [[Acute renal failure]] | |

### Superimposed Preeclampsia
One of the most dangerous complications of chronic hypertension is the development of superimposed preeclampsia. 
*   **Diagnosis:** It is diagnosed when a woman with chronic hypertension develops new-onset [[proteinuria]] or a sudden, severe worsening of her baseline hypertension (typically after 24 weeks of gestation), often accompanied by signs of end-organ damage (e.g., [[Drug Induced Thrombocytopenia|thrombocytopenia]], elevated liver enzymes).
*   **Clinical Course:** Compared to "pure" preeclampsia, superimposed preeclampsia tends to develop earlier in pregnancy, is typically more severe, and is frequently accompanied by significant fetal-growth restriction.

### Preconceptional Counseling and Evaluation
Women with known chronic hypertension should ideally be evaluated before conception to optimize outcomes.
*   **Target Organ Evaluation:** Screen for underlying renal disease, [[diabetes mellitus]], and ventricular hypertrophy or retinal vascular changes.
*   **Medication Adjustment:** Teratogenic medications must be discontinued and substituted with safer alternatives prior to conception.

### Pharmacological Management During Pregnancy
The goal of antihypertensive therapy is to protect the mother from severe complications like cerebral hemorrhage and cardiac failure, while maintaining adequate uteroplacental perfusion.

*   **Target Blood Pressure:** In severe hypertension, the target is a systolic BP of 140–150 mm Hg and a diastolic BP of 90–100 mm Hg. For women with end-organ damage (e.g., renal disease), the target BP is strictly $\le$ 140/90 mm Hg.

**Safe Antihypertensive Agents:**
1.  **Methyldopa:** A centrally acting agent; often considered the first-line drug for outpatient therapy due to its long-standing safety record.
2.  **Labetalol:** A combined $\alpha$ and $\beta$-adrenergic blocker; widely used as a first-line agent. Avoid in women with [[asthma]] or [[Heart failure|congestive heart failure]].
3.  **Nifedipine:** A calcium-channel blocker; used as a second-line agent and appears safe for chronic management.

**Contraindicated Antihypertensive Agents:**
*   **Angiotensin-converting enzyme (ACE) inhibitors** (e.g., [[Captopril]], [[Enalapril]]) and **Angiotensin II receptor blockers (ARBs):** Strictly avoided in all trimesters. They impair fetal renal function leading to severe fetal oliguria and [[oligohydramnios]], which can subsequently cause pulmonary hypoplasia, bony malformations, limb contractures, and neonatal death.
*   **Diuretics:** (e.g., [[High Ceiling Diuretics|Frusemide]], Thiazides) Generally avoided as they prevent the normal physiological plasma volume expansion of pregnancy, depleting intravascular volume and worsening placental perfusion.

> **Mnemonic: Avoid "ACE" in Pregnancy**
> **A**nomalies & **A**RBs
> **C**ontractures (limb)
> **E**mpty bladder (oliguria/oligohydramnios)

### Antenatal Surveillance
Careful monitoring is required to detect early signs of fetal compromise or maternal disease progression.
*   **Maternal Monitoring:** Frequent BP checks, regular assessment of urine protein, serum creatinine, [[Uric Acid Synthesis Inhibitors|uric acid]], and [[liver function tests]].
*   **Fetal Monitoring:** 
    *   Serial [[ultrasonography]] to monitor fetal growth and detect intrauterine growth restriction.
    *   Umbilical artery Doppler velocimetry to assess placental vascular resistance.
    *   Nonstress test (NST) and Biophysical profile (BPP) starting in the third trimester.

> [!warning] Diagram Alert
> Flowchart detailing the management protocol for a pregnant patient with chronic hypertension, branching into pathways for controlled BP vs. uncontrolled BP/superimposed preeclampsia, and leading to the recommended timing of delivery.

### Timing and Mode of Delivery
The timing of delivery balances the risk of fetal prematurity against the risk of maternal complications and placental insufficiency.
*   **Controlled Chronic Hypertension:** Delivery is generally planned between **37 to 39 weeks** of gestation.
*   **Uncontrolled Severe Chronic Hypertension:** Delivery is indicated earlier, typically between **36 to 37 weeks**.
*   **Superimposed Preeclampsia:** Delivery may be required even earlier depending on maternal and fetal status.
*   **Mode of Delivery:** Vaginal delivery is always the preferred route. [[Cesarean section]] is reserved for specific obstetric indications or if [[Amniotic Fluid Disorders|induction of labor]] fails.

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
