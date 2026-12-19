---
status: pending
tags: []
subject: Physiology
topic: Posture And Locomotion
up: 1251
---

# Spinal Shock

Spinal shock is a clinical and physiological state that occurs immediately following the acute transection of the spinal cord (e.g., high neck region). All cord functions, including spinal reflexes, become profoundly depressed to the point of total silence below the level of the injury.

#### Pathophysiology
The immediate depression of spinal cord functions is caused by the sudden loss of continual **tonic excitation**. Under normal conditions, spinal neurons rely heavily on excitatory discharges transmitted from higher brain centers via descending motor pathways. The sudden interruption of these pathways removes this facilitation, rendering the anterior motor neurons and spinal interneurons unresponsive.
The major descending pathways involved include:
*   Reticulospinal tracts
*   Vestibulospinal tracts
*   Corticospinal tracts

> [!warning] Diagram Alert
> flowchart showing the stages of spinal shock following spinal cord transection, highlighting the transition from flaccid paralysis to reflex recovery and potential late-stage failure

#### Phases of Spinal Shock and Recovery
The clinical progression of a spinal cord injury can be divided into three distinct stages based on reflex activity and muscle tone:

**1. Stage of Shock (Stage of Flaccidity)**
Occurs immediately after the injury and lasts for a few hours to several days in lower animals, but can last for **2 weeks to several months** in humans.
*   **Motor and Sensory Loss:** 
    *   Complete paralysis of all skeletal muscles below the lesion (flaccidity).
    *   Abolition of all spinal reflexes (areflexia).
    *   Complete loss of all sensations (anesthesia).
*   **Autonomic System Collapse:**
    *   Arterial [[blood pressure]] drops drastically and instantly (sometimes as low as 40 mm Hg) due to the blockade of [[Autonomic Nervous System|sympathetic nervous system]] outflow, resulting in [[neurogenic shock]]. Pressure usually returns to normal within a few days as local blood vessels regain their intrinsic tone.
    *   Loss of vasomotor tone and [[Sweating Mechanism|sweating]] below the lesion level.
*   **Visceral Dysfunction:**
    *   The [[urinary bladder]] and rectum become flaccid and paralyzed.
    *   Urine accumulates without triggering a micturition reflex, leading to overflow incontinence (urine simply dribbles through the sphincters).
    *   The penis remains flaccid, and erection becomes impossible.

**2. Stage of Recovery (Stage of Reflex Activity)**
As the neurons in the spinal cord gradually adapt to the loss of descending facilitation, they upregulate their own excitability. 
*   **Return of Reflexes:** Spinal reflexes return in a specific, progressive order:
    1.  Stretch reflexes (the first to return).
    2.  Progressively more complex reflexes, such as flexor reflexes and the [[withdrawal reflex]].
    3.  Postural antigravity reflexes.
    4.  Remnants of stepping reflexes and locomotion.
*   **Development of Spasticity:** Once reflexes return, they frequently become hyperexcitable. This can lead to spasticity, exaggerated muscle jerks, and a dramatically lowered threshold for the withdrawal reflex. Even minor noxious stimuli can cause prolonged withdrawal and marked flexion-extension patterns in all limbs. 
*   **Autonomic Hyperreflexia:** The urinary bladder may regain reflex emptying capabilities, transitioning from a flaccid bladder to a spastic neurogenic bladder. 

**3. Stage of Failure (Terminal Stage)**
This stage is not a physiological necessity but occurs in chronic spinal patients due to poor nursing care, malnutrition, or recurrent infections.
*   **Reflex Exhaustion:** The threshold for all reflexes rises, making them difficult to elicit. 
*   **Musculoskeletal Complications:** Severe [[Kwashiorkor|muscle wasting]] occurs. Prolonged immobilization causes lysis of the protein matrix of bone, leading to [[hypercalcemia]] and hypercalciuria.
*   **Systemic Complications:** Formation of calcium stones in the urinary tract, combined with urinary stasis, predisposes the patient to severe urinary tract infection and [[Sepsis|septicemia]]. Poor healing of bedsores at pressure points can also lead to fatal toxemia.

---

#### Clinical Summary of Spinal Shock Stages

| Stage | Motor Presentation | Reflex Activity | Autonomic/Visceral Features |
| :--- | :--- | :--- | :--- |
| **Stage of Shock** | Flaccid paralysis | Absent (areflexia) | Hypotension, overflow incontinence, absent sweating |
| **Stage of Recovery** | Spasticity | Hyperactive, return of stretch reflexes | Return of micturition reflex, potential autonomic hyperreflexia |
| **Stage of Failure** | Muscle wasting | Depressed or absent | Severe infections (septicemia), hypercalcemia, bedsores |

---

#### Easy Mnemonic: **SPINAL**
To remember the acute features of Spinal Shock:
*   **S**ensation lost (anesthesia)
*   **P**aralysis (flaccidity)
*   **I**ncontinence (overflow incontinence)
*   **N**o reflexes (areflexia)
*   **A**utonomic drop ([[Postural Hypotension|hypotension]] & neurogenic shock)
*   **L**oss of vasomotor tone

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
