---
status: pending
tags: []
subject: Pharmacology
topic: Sedative Hypnotics
up: 396
---

# Sleep Physiology

### Overview of Sleep
Approximately one-third of human life is spent in sleep. Based on electroencephalography (EEG) measurements and physiological characteristics, sleep is classified into two primary types: NREM sleep (Non-Rapid Eye Movement) and REM sleep (Rapid Eye Movement).

### Classification of Sleep
#### 1. NREM sleep (Non-Rapid Eye Movement)
NREM sleep is divided into distinct levels of depth, ranging from Stage 0 to Stage 4. 
*   **Stage 0:** The transitional phase extending from lying down to falling asleep.
*   **Stage 1:** The lightest stage of sleep, comprising 5 to 10% of total sleep time. Eye movements decrease and the body muscles begin to relax.
*   **Stage 2:** The predominant phase of sleep, accounting for roughly 50% of total sleep time. Eye movements are further reduced, but the individual remains easily arousable.
*   **Stage 3 and Stage 4 (Slow-wave sleep or Delta sleep):** This is the deepest, most refreshing level of sleep. It is characterized by minimal eye movements and the individual is not easily arousable. During this phase, the metabolic rate and adrenal steroid secretion are at their absolute lowest, while [[growth hormone]] secretion reaches its peak. A decrease in Delta sleep indicates poor quality sleep.

#### 2. REM sleep (Rapid Eye Movement)
*   Highly associated with dreaming and active psychological states.
*   Artificial interruption or deprivation of REM sleep leads to irritability and anxiety.
*   If the deprivation ceases, there is a compensatory "rebound increase" in REM sleep to recover the lost cycles.

> [!warning] Diagram Alert
> Hypnogram illustrating the normal sleep architecture, highlighting the alternating cycles of NREM stages 1-4 and REM sleep over a typical 8-hour period

### Impact of Sedative-Hypnotics on Sleep Architecture
Sedative-hypnotic drugs are central nervous system depressants designed to induce a calming effect (sedation) or induce and maintain a state resembling normal arousable sleep (hypnosis). However, these drugs invariably alter natural sleep architecture:

*   **[[Benzodiazepines]] (e.g., [[Anticonvulsants|Diazepam]], Temazepam):** These drugs decrease sleep latency (time taken to fall asleep) and increase total sleep duration. While they cause less distortion of the sleep architecture than older hypnotics, they significantly reduce the proportion of Slow-wave sleep (without affecting growth hormone secretion) and mildly reduce REM sleep. Discontinuation can still lead to a rebound in REM sleep.
*   **Z-drugs (e.g., Zolpidem):** These nonbenzodiazepine hypnotics affect the proportion of REM sleep the least among all sedative-hypnotics. 
*   **[[Barbiturates]] (e.g., [[Phenobarbitone]]):** These significantly disrupt the normal REM-NREM sleep cycle. They markedly decrease both REM sleep and Slow-wave sleep (Stages 3 and 4). Discontinuing barbiturates after regular use results in a severe rebound increase in REM sleep, frequently accompanied by nightmares.

### Summary of Sleep Stage Alterations

| Sleep Parameter | Normal Physiology | Effect of Benzodiazepines | Effect of Barbiturates |
| :--- | :--- | :--- | :--- |
| **Stage 2 (NREM sleep)** | ~50% of total sleep | Increased duration | Increased duration |
| **Stages 3 & 4 (Slow-wave sleep)** | Deep, restorative sleep | Significantly reduced | Markedly decreased |
| **REM sleep** | Associated with dreaming | Mildly reduced | Markedly decreased |
| **Withdrawal / Discontinuation** | Normal cycling | Mild REM sleep rebound | Severe REM sleep rebound with nightmares |

***

**Mnemonics for NREM Sleep Stages:**
To easily remember the progression of NREM sleep stages, remember **"A Light Main Deep"**:
*   **A**wake to sleep transition = **Stage 0**
*   **Light** relaxation = **Stage 1** (5-10%)
*   **Main** phase = **Stage 2** (50% of sleep)
*   **Deep** sleep = **Stage 3 & 4** (Delta sleep, lowest metabolism)

**Mnemonic for REM Sleep:**
To easily remember the features of REM sleep, use **REM**:
*   **R**ebound increase when stopped
*   **E**motions (interruption causes irritability/anxiety)
*   **M**emories and dreams occur here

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
