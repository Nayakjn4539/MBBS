---
status: pending
tags: []
subject: Obstetrics
topic: Hypertensive Disorders In Pregnancy
up: 125
---

# Gestational Hypertension

#### Definition and Diagnostic Criteria
Gestational hypertension is a form of pregnancy-induced hypertension characterized by the new onset of elevated blood pressure without the systemic complications typically seen in pre-eclampsia. The diagnosis is established based on the following criteria:
*   **Blood Pressure Levels:** Rise of blood pressure to $\ge$ 140 mm Hg systolic or $\ge$ 90 mm Hg diastolic, recorded on two separate occasions at least 4 hours apart.
*   **Onset:** Manifests after the 20th week of gestation (typically presenting late in pregnancy, often > 37 weeks).
*   **Absence of Proteinuria:** It is unassociated with [[proteinuria]] or pathological edema.
*   **Absence of End-Organ Damage:** There is no evidence of hemoconcentration, [[Drug Induced Thrombocytopenia|thrombocytopenia]], raised serum uric acid level, or hepatic dysfunction.
*   **Postpartum Resolution:** The blood pressure must come down to normal levels within 6 weeks (42 days) following delivery. 

#### Clinical Features
*   The condition is mostly asymptomatic in its early stages.
*   An isolated increase in diastolic blood pressure during a routine antenatal visit is often the first sign, usually occurring after 32 weeks of gestation.
*   Patients may exhibit a rapid weight gain of > 1 kg/week.

#### Differential Diagnosis
It is crucial to differentiate gestational hypertension from other hypertensive disorders, as it may be a precursor to a more severe condition. Both gestational hypertension and [[pre-eclampsia]] appear to be two phases of the same disorder.

| Clinical Feature | Gestational Hypertension | Pre-eclampsia | [[Chronic Hypertension]] |
| :--- | :--- | :--- | :--- |
| **Onset of Hypertension** | After 20 weeks gestation | After 20 weeks gestation | Before pregnancy or < 20 weeks gestation |
| **Proteinuria / End-Organ Damage** | Absent | Present | Absent (unless superimposed pre-eclampsia develops) |
| **Postpartum Resolution** | Normalizes within 6 weeks | Resolves postpartum | Persists beyond 6 weeks postpartum |

#### Management Protocols

##### General Management and Surveillance
The primary goal in managing mild cases (BP < 160/100 mm Hg) is to monitor for maternal and fetal well-being and catch any progression to severe disease.
*   **Monitoring:** Frequent antenatal check-ups are required (1–2 weeks interval up to 28 weeks, and weekly thereafter) to monitor blood pressure and test for urinary proteins to rule out superimposition of pre-eclampsia. 
*   **Activity and Rest:** Absolute bed rest is *not* recommended for non-severe hypertension, as it increases the risk of [[venous thromboembolism]] and does not prevent the progression to severe pre-eclampsia. However, for moderate hypertension (150/100–160/109 mm Hg), adequate physical and mental rest, along with restriction of daily activity, may be advised.
*   **Diet:** Routine salt restriction is not recommended. A normal diet with adequate protein intake is permitted.
*   **Patient Education:** Women must be educated regarding the warning signs and symptoms of severe pre-eclampsia (e.g., severe headache, blurring of vision, epigastric pain, oliguria) so they can seek immediate medical attention.

##### Pharmacological Therapy
For mild to moderate gestational hypertension, the benefits of antihypertensives are debated, but they become essential if the blood pressure rises to severe levels ($\ge$ 160/110 mm Hg) to protect the mother from complications like [[eclampsia]], cerebral hemorrhage, and placental abruption. 
*   **First-line Agents:** 
    *   **Methyldopa:** Centrally acting agent; highly safe and commonly used for outpatient therapy.
    *   **Labetalol:** A combined $\alpha$ and $\beta$ adrenergic blocker. It should be avoided in women with asthma or congestive cardiac failure.
    *   **Nifedipine:** A calcium channel blocker used orally.
*   **Contraindicated Drugs:** ACE inhibitors (e.g., Enalapril, Captopril) and Angiotensin-II receptor blockers are absolutely contraindicated in pregnancy as they can impair fetal renal function, leading to fetal oliguria, [[oligohydramnios]], and congenital defects (bony malformations, limb contractures, pulmonary hypoplasia).
*   **Seizure Prophylaxis:** Routine use of [[Magnesium sulfate]] is not indicated for non-severe gestational hypertension. It is reserved for women who develop severe features or impending eclampsia.

##### Obstetric Management
*   **Timing of Delivery:** If the blood pressure is well-controlled and the maternal-fetal condition is stable, expectant management is continued. Delivery is optimally planned at $\ge$ 37 completed weeks of gestation. 
*   **Mode of Delivery:** Vaginal delivery is the preferred approach for all cases of hypertension during pregnancy. [[Cesarean section]] is strictly reserved for standard obstetrical indications or in the event of failed induction of labor.

#### Prognosis and Follow-Up
*   A prospective follow-up is essential to ensure the blood pressure normalizes within 6 weeks of delivery. 
*   Women who develop gestational hypertension have a much higher incidence of developing essential hypertension in later life compared to those with pre-eclampsia.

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
