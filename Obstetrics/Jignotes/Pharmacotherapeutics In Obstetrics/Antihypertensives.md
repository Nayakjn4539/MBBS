---
status: pending
tags: []
subject: Obstetrics
topic: Pharmacotherapeutics In Obstetrics
up: 243
---

# Antihypertensives

### Indications and Treatment Goals
Antihypertensive therapy is essential during pregnancy when the blood pressure (BP) reaches or exceeds 160/110 mm Hg. The primary objective of treatment is to protect the mother from severe complications such as [[eclampsia]], cerebral hemorrhage, cardiac failure, and placental abruption. 

*   **Target Blood Pressure:** The aim is to reduce the mean BP to < 125 mm Hg. In cases of severe hypertension, the target systolic BP is 140–150 mm Hg and diastolic BP is 90–100 mm Hg. If there is a risk of target organ damage (e.g., kidney disease), antihypertensives are given to maintain BP < 140/90 mm Hg.

---

### First-Line Antihypertensives
The first-line therapy for managing hypertension in pregnancy involves either Methyldopa or Labetalol.

#### 1. Methyldopa
*   **Mechanism of Action:** It is a centrally acting $\alpha$-2 adrenergic agonist.
*   **Dosage:** 250–500 mg orally, given bid/tds/qid (maximum up to 2 gm daily).
*   **Clinical Use:** Highly safe in pregnancy; it is commonly used for [[chronic hypertension]] and moderate [[gestational hypertension]] on an outpatient basis. It is slow-acting and therefore not useful for rapid lowering of BP in severe pre-eclampsia.
*   **Side Effects:** Postural hypotension, sedation, depression, hemolytic anemia, and hepatic disorders.

#### 2. Labetalol
*   **Mechanism of Action:** A combined $\alpha$ and $\beta$ adrenergic blocking agent.
*   **Dosage:** 
    *   **Oral:** 100 mg tid, which can be increased up to 2400 mg daily.
    *   **IV Infusion (Hypertensive Crisis):** 10–20 mg IV every 10–15 minutes until the desired effect is achieved (maximum up to 220 mg or 300 mg).
*   **Clinical Use:** Antihypertensive of choice for the treatment of acute severe hypertension in pregnancy. Its efficacy and safety with short-term use appear equal to methyldopa.
*   **Side Effects & Precautions:** Tremors, headache. It is contraindicated and should be avoided in women having [[asthma]] or [[congestive cardiac failure]].

---

### Second-Line Antihypertensives
#### 1. Nifedipine
*   **Mechanism of Action:** A calcium channel blocker that causes direct arteriolar vasodilatation by inhibiting slow inward calcium channels in vascular smooth muscle.
*   **Dosage:** 10–20 mg orally every 3–6 hours (sublingual route is not recommended).
*   **Side Effects & Precautions:** Maternal hypotension, headache, flushing, nausea, tachycardia, and palpitations. Combined therapy with [[magnesium sulfate]] should be used cautiously.

#### 2. Hydralazine
*   **Mechanism of Action:** Direct arteriolar vasodilator.
*   **Dosage:** 5 mg IV every 30 minutes. 
*   **Side Effects:** Headache, flushing, tachycardia, and drug-induced lupus.

#### 3. Atenolol
*   **Mechanism of Action:** $\beta$-blocker.
*   **Side Effects:** Maternal bradycardia, hypotension, hypoglycemia, and fatigue. It is associated with intrauterine growth restriction (IUGR) and should be avoided as long as possible.

---

### Drugs for Hypertensive Crisis
These drugs are reserved for short-term therapy only when other first-line or second-line drugs have failed.

| Drug | Dosage | Side Effects | Precautions |
| :--- | :--- | :--- | :--- |
| **Nitroglycerin** | 5 $\mu$g/min IV (increased every 3-5 min up to 100 $\mu$g/min) | Tachycardia, headache, [[methemoglobinemia]] | Relaxes venous and arterial smooth muscle. Contraindicated in hypertensive encephalopathy as it increases cerebral blood flow and intracranial pressure. |
| **Sodium Nitroprusside** | 0.25–5 $\mu$g/kg/min IV | Cyanide toxicity | Direct vasodilator. Used only for very short-term management. |

---

### Contraindicated Antihypertensives in Pregnancy
Certain classes of antihypertensives are strictly contraindicated during pregnancy due to severe fetal toxicity and teratogenic effects.

#### 1. ACE Inhibitors and Angiotensin II Receptor Blockers (ARBs)
*   **Examples:** [[Captopril]], [[Enalapril]], Ramipril, Lisinopril, [[Losartan]].
*   **Pathology:** These drugs are contraindicated in all trimesters. They cross the placenta and severely impair fetal renal function, leading to fetal oliguria and severe [[oligohydramnios]].
*   **Fetal Complications:** Exposure causes a spectrum of congenital defects including:
    *   Bony malformations and limb contractures
    *   Persistent patent ductus arteriosus
    *   Pulmonary hypoplasia and [[respiratory distress syndrome]]
    *   Prolonged neonatal hypotension and neonatal death
*   *Mnemonic to remember ACE Inhibitor fetal effects:* **ACE** causes **A**bnormal **C**ontractures & **E**mpty fluid (Oligohydramnios).

#### 2. Diuretics
*   **Examples:** [[High Ceiling Diuretics|Frusemide]], Thiazides.
*   **Pathology:** They are generally not used as first-line antihypertensives in pregnancy because they cause depletion of maternal intravascular volume (maternal hypovolemia).
*   **Exceptions:** They can be used as an adjunct in chronic hypertension if started before 20 weeks. They are also specifically indicated in pregnancy-related complications such as eclampsia with [[Hemodynamic Pulmonary Edema|pulmonary edema]] or severe anemia with [[heart failure]].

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
