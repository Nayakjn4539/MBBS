---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1352
---

# Somnambulism

### Overview
Somnambulism, commonly known as **sleepwalking**, is a sleep disorder classified under the category of [[parasomnias]]. It is defined as an abnormal behavioral event associated with an incomplete arousal from sleep. 

### Pathophysiology & Sleep Phase Association
In the context of the [[electroencephalogram]] (EEG) and the sleep-wake cycle, somnambulism has a very specific physiological timing:
* **Sleep Stage:** It occurs exclusively during **NREM sleep** (Non-Rapid Eye Movement sleep) [i].
* **Specific Phase:** It is strongly associated with the deep stages of slow wave sleep, specifically **Stage 3 (N3)** [i]. 
* **EEG Characteristics of N3:** The electroencephalogram during this phase is characterized by **[[delta waves]]** (frequency of 0.5–2 Hz), which are highly synchronized, low-frequency, and high-amplitude waves [i].

> [!warning] Diagram Alert
> EEG waveforms differentiating NREM slow wave sleep stages versus REM sleep

### Epidemiology
* **Age:** Episodes of somnambulism are significantly more common in children than in adults [i].
* **Sex:** It occurs predominantly in males [i].

### Clinical Features
During a typical episode of somnambulism, the patient exhibits the following characteristics:
* **Duration:** Episodes typically last for several minutes [i].
* **Motor Activity:** Patients engage in complex automated behaviors, such as walking, while remaining clinically asleep.
* **Visual Interaction:** Somnambulists usually walk with their eyes open and are able to effectively avoid physical obstacles [i].
* **Memory:** Patients have complete amnesia regarding the event; when awakened, they cannot recall the episode [i].

### Differential Diagnosis of Parasomnias based on Sleep Phases
Understanding the sleep stage helps differentiate somnambulism from other parasomnias and [[sleep disorders]]. 

| Parasomnia / Sleep Disorder | Sleep Phase | Clinical Characteristics |
| :--- | :--- | :--- |
| **Somnambulism** (Sleepwalking) | NREM sleep (Stage 3 / Slow wave sleep) | Walking with eyes open, obstacle avoidance, amnesia of the event [i]. |
| **Nocturnal enuresis** (Bed-wetting) | NREM sleep (Slow wave sleep) | Involuntary urination during deep sleep [i]. |
| **Night terrors** (Pavor nocturnus) | NREM sleep (Slow wave sleep) | Sudden arousal with intense fear, screaming, without recall of a dream [i]. |
| **Bruxism** (Teeth grinding) | REM sleep / Light NREM | Grinding of teeth, jaw clenching during sleep [i]. |
| **REM sleep behavior disorder** | REM sleep | Lack of normal muscle atonia, acting out vivid dreams [i]. |
| **Nightmares** | REM sleep | Frightening dreams that are clearly memorized and recalled upon waking [i]. |

**Mnemonic to remember Deep NREM (Slow Wave) Parasomnias:**
*Think of the acronym **SNN** for things that happen in the **S**low **N**ight:*
* **S** - Somnambulism
* **N** - Night terrors
* **N** - Nocturnal enuresis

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
