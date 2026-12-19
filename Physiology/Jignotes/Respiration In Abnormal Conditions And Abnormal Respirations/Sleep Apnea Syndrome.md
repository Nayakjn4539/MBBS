---
status: pending
tags: []
subject: Physiology
topic: Respiration In Abnormal Conditions And Abnormal Respirations
up: 593
---

# Sleep Apnea Syndrome

**Sleep Apnea Syndrome** is a respiratory disorder characterized by frequent episodes of apnea (cessation of breathing) during sleep. A clinical episode is typically defined as an absence of spontaneous breathing lasting for 10 seconds or longer, which can occur 300 to 500 times per night. 

> [!warning] Diagram Alert
> Flowchart illustrating the cyclical pathophysiology of Sleep Apnea: Sleep onset -> Decreased upper airway muscle tone -> Airway obstruction -> Apnea -> Hypoxemia and Hypercapnia -> Chemoreceptor activation -> Brain arousal -> Restoration of airway tone -> Hyperventilation -> Return to sleep

---

### Classification of Sleep Apnea

Sleep apnea is broadly classified into three categories based on the underlying physiological mechanism:

#### 1. Obstructive Sleep Apnea (OSA)
This is the most common form of sleep apnea. It occurs when the upper airway (primarily the [[pharynx]]) closes during inspiration due to a marked loss of muscle tone, despite continued or increased respiratory effort.

*   **Mechanism:** During REM sleep, skeletal muscle tone is naturally reduced. Relaxation of the pharyngeal muscles and the [[genioglossus muscle]] (which normally pulls the tongue forward) allows the soft tissues to collapse and obstruct the airway.
*   **Risk Factors:** 
    *   **Obesity:** Increased fat deposition in the soft tissues of the neck and pharynx.
    *   Old age.
    *   Nasal obstruction.
    *   Structural abnormalities (e.g., very large tongue, enlarged tonsils/adenoids, excessive compliance of the hypopharynx).
*   **Pathophysiological Cycle:** 
    1. Patient falls asleep and airway muscles relax $\rightarrow$ Airway obstructs.
    2. Patient makes vigorous respiratory efforts against a closed airway.
    3. Prolonged apnea leads to severe hypoxemia (decreased $P_aO_2$) and [[hypercapnia]] (increased $P_aCO_2$).
    4. Altered blood gases stimulate [[peripheral chemoreceptors]] and [[central chemoreceptors]].
    5. Chemoreceptor firing causes brief arousal from sleep, restoring upper airway tone.
    6. The patient takes loud snorts and gasps to hyperventilate and correct blood gases, then falls back asleep, restarting the cycle.

#### 2. Central Sleep Apnea (CSA)
This variant occurs when the ventilatory drive from the central nervous system to the respiratory motor neurons is temporarily abolished.
*   **Mechanism:** Decreased neural output from the medullary respiratory center to the phrenic motor neurons supplying the diaphragm. 
*   **Characteristics:** The patient makes *no respiratory effort* during the apneic episode.
*   **Severity:** The degree of hypercapnia and hypoxemia is generally less severe than in OSA, though recurrent severe cases can lead to similar complications.
*   **Ondine's Curse (Central Alveolar Hypoventilation):** An extreme, rare form of central sleep apnea where voluntary breathing is intact, but automaticity is lost. Patients can breathe while awake but hypoventilate or cease breathing when asleep.

#### 3. Mixed Sleep Apnea
A combination of obstructive and central mechanisms. Accounts for approximately 15% of sleep apnea cases (with pure central sleep apnea accounting for <1%).

---

### Comparison: Obstructive vs. Central Sleep Apnea

| Feature | Obstructive Sleep Apnea (OSA) | Central Sleep Apnea (CSA) |
| :--- | :--- | :--- |
| **Pathophysiology** | Physical airway obstruction | Absence of neural respiratory drive |
| **Respiratory Effort** | **Present** (often vigorous) | **Absent** during apneic episodes |
| **Primary Defect** | Loss of pharyngeal muscle tone | Defect in medullary respiratory center |
| **Prevalence** | Most common | Rare (<1% of isolated cases) |

---

### Alterations in Sleep Architecture

Individuals with sleep apnea experience highly fragmented sleep due to frequent micro-arousals. This severely distorts the normal sleep architecture:
*   **Stage 1 Non-REM sleep:** Time spent in this light sleep stage increases dramatically from a normal ~10% to **30-50%** of total sleep time.
*   **Stages 3 and 4 Non-REM sleep (Slow-wave sleep):** Marked reduction in deep, restorative sleep.
*   **REM sleep:** Apneic episodes are most common and severe during this phase because skeletal muscle hypotonia is most profound.

---

### Clinical Features & Complications

**Signs and Symptoms:**
*   Loud, progressive snoring interrupted by silent apneic periods, followed by loud snorts/gasps.
*   **Excessive daytime sleepiness** (day somnolence) and persistent fatigue.
*   Morning headaches.

**Systemic Complications:**
*   **Cardiovascular:** High heart rate, [[systemic hypertension]], [[pulmonary hypertension]], arrhythmias, stroke, and [[heart failure]].
*   **Hematological:** [[Polycythemia]] (increased red blood cell count) as a compensatory response to chronic recurrent [[hypoxia]].
*   **Right-sided cardiac failure:** Also known as cor pulmonale, resulting from increased afterload caused by hypoxic pulmonary vasoconstriction.

> **Mnemonic for OSA Features & Complications:** **SNORE**
> **S**noring (loud) / **S**leepiness (daytime)
> **N**eck fat (Obesity) / **N**on-REM Stage 1 increased
> **O**xygen drops (hypoxemia)
> **R**ight heart failure (cor pulmonale)
> **E**levated blood pressure (hypertension)

---

### Management and Treatment

Treatment approaches depend strongly on the etiology and severity of the apnea:

1.  **Lifestyle Modifications:** 
    *   Weight loss (highly effective for obese patients with OSA).
    *   Positional therapy (avoiding sleeping on the back).
    *   Avoidance of muscle relaxants, alcohol, and sedatives that depress the respiratory drive and relax airway muscles.
2.  **Mechanical Interventions:**
    *   **Continuous Positive Airway Pressure (CPAP):** The gold standard of care for moderate to severe OSA. It splints the airway open using a continuous stream of pressurized air.
    *   Dental appliances designed to reposition the jaw and expand the airway architecture.
3.  **Surgical Interventions:**
    *   **Uvulopalatopharyngoplasty:** Surgical excision of excess fat and tissue at the back of the throat.
    *   Removal of enlarged tonsils or adenoids (especially common in pediatric OSA).
    *   **[[Tracheostomy]]:** Creating a bypass opening in the trachea (reserved for severe, life-threatening cases unresponsive to other therapies).
4.  **Specific CSA Treatments:** 
    *   Mechanical ventilation.
    *   Bilateral diaphragmatic pacing (similar to a cardiac pacemaker) is utilized in severe cases like Ondine's Curse.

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
