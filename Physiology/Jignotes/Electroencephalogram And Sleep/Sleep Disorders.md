---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1357
---

# Sleep Disorders

Sleep disorders encompass a variety of conditions that affect the normal sleep-wake cycle, leading to disturbances in sleep duration, quality, or behavior during sleep. They are broadly categorized based on their manifestations and the specific stages of the [[sleep cycle]] they disrupt.

> [!warning] Diagram Alert
> Flowchart classifying major sleep disorders into Insomnia, Hypersomnia, Narcolepsy, Sleep Apnea, and Parasomnias with their respective sleep stage associations

#### 1. Insomnia
The chronic inability to sleep in spite of adequate opportunity to do so. 
*   **Primary Insomnia:** Caused by an intrinsic abnormality in the normal sleep mechanisms.
*   **Secondary Insomnia:** Sleep disturbance occurring secondary to other medical or psychological disorders.

#### 2. Hypersomnia
Characterized by excessive sleep, where the patient sleeps continuously for days to weeks. 
*   **Etiology:** Usually results from damage to the brainstem reticular activating system (RAS), subthalamus, or Adrenal Gland. 
*   **Pathophysiology:** Suggested to be caused by the destruction of dopaminergic neurons in the [[substantia nigra]], which leads to the overactivity of serotonergic neurons of the raphe nucleus.

#### 3. [[Narcolepsy]]
A chronic neurological disorder caused by the brain's inability to regulate sleep-wake cycles normally.
*   **Clinical Features:**
    *   **Sleep attacks:** Irresistible urge to sleep during the daytime.
    *   **Sudden onset of REM sleep:** Unlike normal sleep, which begins with NREM sleep, narcoleptic sleep bypasses the slow-wave stages.
    *   **Cataplexy:** Sudden loss of voluntary muscle tone.
    *   **Sleep paralysis:** Brief episodes of total paralysis at the beginning or end of sleep.
    *   *Mnemonic for Narcolepsy features*: **C-A-R-S** (**C**ataplexy, **A**bnormal onset of **R**EM, **S**leep paralysis, **S**leep attacks).
*   **Pathophysiology:** 
    *   Brains of affected individuals contain fewer hypocretin-producing neurons (also known as orexin-producing neurons) in the hypothalamus.
    *   Strong familial incidence associated with the **class II antigen** of the [[major histocompatibility complex]] (MHC) on chromosome 6 at the **HLA-DR2** or **HLA-DQW1** locus, suggesting an autoimmune destruction of these neurons.
*   **Treatment:**
    *   **Excessive sleepiness:** Amphetamine-like stimulants (e.g., modafinil, methylphenidate, methamphetamine).
    *   **Cataplexy:** Gamma hydroxybutyrate (GHB) or antidepressants (e.g., [[imipramine]], [[desipramine]]).

#### 4. [[Sleep Apnea Syndrome]]
Defined as the absence of spontaneous breathing during sleep. Episodes typically last for 10 seconds or longer and can occur 300 to 500 times each night. 
*   **Obstructive Sleep Apnea (OSA):**
    *   **Mechanism:** Obstruction of the upper airways (especially the [[pharynx]]) due to sleep-induced hypotonia of the pharyngeal muscles and the [[genioglossus muscle]]. The tongue falls back, obstructing the airway.
    *   **Symptoms:** Loud snoring, frequent brief awakenings, daytime sleepiness, morning headaches, and fatigue.
    *   **Complications:** Severe and prolonged OSA can lead to [[Systemic hypertension|hypertension]], [[cardiac arrhythmias]], [[Stroke and Rheumatic Heart Disease\|stroke]], [[heart failure]], and [[polycythemia]]. 
    *   **Treatment:** Primarily managed with Continuous Positive Airflow Pressure (CPAP). Drugs generally have little to no benefit.
*   **Central Sleep Apnea:**
    *   **Mechanism:** Primary cause is decreased neural output from the medullary respiratory center to the phrenic motor neurons that supply the diaphragm.

#### 5. Periodic Limb Movement Disorder (PLMD) & Restless Leg Syndrome
*   **Features:** PLMD involves stereotypical, rhythmic extension of the big toe and dorsiflexion of the ankle and knee during sleep. Movements last 0.5–10 seconds and recur at intervals of 20–90 seconds.
*   **Treatment:** Can be successfully treated with dopamine agonists (medications typically used in the treatment of [[Parkinson's Disease|Parkinson disease]]).

#### 6. [[Parasomnias]]
Sleep disorders associated with abnormal movements, behaviors, emotions, or perceptions during specific stages of sleep. 

**A. Parasomnias associated with NREM sleep (Slow-Wave Sleep):**
*   **[[Somnambulism]] (Sleepwalking):** Most common in children and predominantly in males. Episodes last several minutes. Patients walk with their eyes open, avoid obstacles, but have zero recall of the event upon awakening.
*   **Nocturnal enuresis:** Bed-wetting.
*   **Night terrors (Pavor nocturnus):** Sudden arousal with intense fear and autonomic signs.

**B. Parasomnias associated with REM sleep:**
*   **Bruxism:** Teeth grinding during sleep.
*   **REM sleep behavior disorder:** Loss of normal muscle atonia during REM sleep, causing patients to "act out" their dreams.
*   **Nightmares:** Frightening dreams that are vividly recalled.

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
