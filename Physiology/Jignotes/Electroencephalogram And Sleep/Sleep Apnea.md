---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1351
---

# Sleep Apnea

### Definition and General Characteristics
Sleep apnea is defined as the abnormal absence of spontaneous breathing during sleep. While occasional apneas can occur normally, individuals with [[sleep apnea syndrome]] experience a drastically increased frequency and duration of these events.
*   **Duration:** Episodes typically last for 10 seconds or longer.
*   **Frequency:** Can occur 300 to 500 times each night, leading to severely fragmented sleep.

### Classification of Sleep Apnea
Sleep apnea is primarily categorized based on its underlying pathophysiological mechanisms. 

| Feature | Obstructive Sleep Apnea (OSA) | Central Sleep Apnea (CSA) | Mixed Sleep Apnea |
| :--- | :--- | :--- | :--- |
| **Prevalence** | Most common type. | Accounts for <1% of cases. | Accounts for ~15% of cases. |
| **Primary Defect** | Mechanical blockage of the upper airway. | Failure of neural respiratory drive. | Combination of central and obstructive mechanisms. |
| **Pleural Pressure** | High-amplitude oscillations (strong respiratory effort against blocked airway). | No oscillations (no attempt to breathe). | Initially no effort, followed by obstructed effort. |
| **Blood Gases** | Severe hypoxemia and [[hypercapnia]]. | Milder hypoxemia and hypercapnia compared to OSA. | Variable, depends on dominant component. |

> [!warning] Diagram Alert
> Tracings comparing airflow and pleural pressure oscillations in Obstructive Sleep Apnea versus Central Sleep Apnea

### Obstructive Sleep Apnea (OSA)
Obstructive sleep apnea is caused by the collapse and obstruction of the [[pharynx]] during sleep. 

**Pathophysiology & Mechanisms**
*   During normal sleep, the pharyngeal muscles relax but maintain enough tone to keep the airway open. 
*   In OSA, a particularly narrow passage or excessive relaxation causes the pharynx to close completely, halting airflow.
*   Failure of the genioglossus muscles to contract during inspiration contributes to this blockage, as these muscles normally pull the tongue forward.
*   Apneic episodes are most common and severe during REM sleep, a sleep stage characterized by maximal skeletal muscle hypotonia.

**Clinical Presentation & Cycle**
1.  The patient falls asleep, and loud snoring begins along with labored breathing.
2.  The airway collapses, leading to a long, silent period of apnea.
3.  The lack of breathing causes a significant decrease in arterial Po2 and an increase in arterial Pco2.
4.  These blood gas changes intensely stimulate the medullary chemoreceptors and [[peripheral chemoreceptors]], triggering a sudden, forceful attempt to breathe.
5.  The patient briefly awakens with loud snorts and gasps, restoring airflow, then falls back asleep, restarting the cycle.

**Consequences & Complications**
Repeated apneas lead to brief awakenings that severely fragment sleep. 
*   *Neurological/Psychiatric:* Excessive daytime sleepiness (somnolence), morning headaches, chronic fatigue.
*   *Cardiovascular:* Increased sympathetic nervous system activity, resting tachycardia, [[systemic hypertension]], [[pulmonary hypertension]], and a greatly elevated risk for [[Stroke and Rheumatic Heart Disease|stroke]], [[heart failure]], and [[cardiac arrhythmias]].
*   *Hematological:* Chronic hypoxemia can trigger increased red blood cell production, resulting in [[polycythemia]].
*   *Safety:* The incidence of motor vehicle accidents is 7 times greater in these patients compared to the general driving population.

> **Mnemonic for OSA Clinical Features: SNORED**
> **S**noring (loud, disruptive)
> **N**octurnal awakenings (with gasping/choking)
> **O**besity (major risk factor)
> **R**EM sleep exacerbation
> **E**xcessive daytime sleepiness
> **D**ecreased oxygen (hypoxemia) leading to complications

### Central Sleep Apnea (CSA)
Central sleep apnea occurs when there is a transient failure of discharge in the nerves that produce respiration.
*   **Mechanism:** Decreased neural output from the medullary respiratory center to the phrenic motor neurons that innervate the diaphragm.
*   **Clinical Presentation:** Patients make absolutely no respiratory effort during the apneic period. 

### Electroencephalogram (EEG) & Sleep Architecture Changes
Patients with sleep apnea demonstrate distinct changes in their sleep architecture measured via [[polysomnography]] and [[electroencephalogram]] (EEG):
*   Due to the frequent awakenings, patients spend more time in **stage 1 non-REM sleep** (the lightest stage of sleep).
*   They spend significantly less time in the restorative **stages 3 and 4 non-REM sleep** (slow-wave sleep).

### Treatment and Management
Treatment primarily targets the underlying cause and the severity of the obstruction.
*   **Behavioral/Lifestyle:** Weight loss in overweight or obese patients, positional therapy, and avoidance of muscle relaxants (like alcohol) or drugs that depress the respiratory drive.
*   **Mechanical Interventions:** 
    *   Continuous positive airway pressure (CPAP): A machine that acts as a pneumatic splint by increasing airway pressure to prevent pharyngeal collapse. It is the standard of care for moderate to severe OSA.
    *   Dental appliances designed to rearrange the architecture of the airway and advance the mandible.
*   **Surgical Options:** Uvulopalatopharyngoplasty (UPPP) or other surgeries to remove excess tissue or correct anatomical abnormalities.
*   **Pharmacology:** Generally, drugs have proven to have little to no benefit in treating the obstructive episodes of OSA. However, wakefulness-promoting agents may be used adjunctively for residual daytime sleepiness.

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
