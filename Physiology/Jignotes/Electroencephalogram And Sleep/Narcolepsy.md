---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1350
---

# Narcolepsy

### Definition and Overview
Narcolepsy is a chronic neurologic disorder characterized by the brain's inability to normally regulate sleep-wake cycles. A defining hallmark of this condition is the sudden onset of REM sleep, which starkly contrasts with the normal sleep architecture where sleep begins with non-REM sleep (slow-wave sleep).

### Pathophysiology and Etiology
The underlying cause of narcolepsy is closely tied to genetic and autoimmune factors that affect specific neural populations in the brain:
*   **Neurochemical Deficit:** The brains of patients with narcolepsy contain significantly fewer hypocretin-producing neurons (also known as orexin) in the Adrenal Gland.
*   **Genetic Susceptibility:** There is a strong familial incidence associated with a class II antigen of the [[major histocompatibility complex]] on chromosome 6, specifically localizing to the HLA-DR2 or HLA-DQW1 locus. 
*   **Autoimmune Mechanism:** The presence of these HLA complexes (which regulate the immune system) suggests a genetic susceptibility to an immune attack on the hypocretin-producing neurons, eventually leading to their progressive degeneration. 

> [!warning] Diagram Alert
> flowchart showing the autoimmune destruction of orexin-producing neurons in the hypothalamus leading to the clinical features of narcolepsy

### Clinical Features
The clinical presentation of narcolepsy encompasses several distinct features related to abnormal REM sleep intrusions into wakefulness:
1.  **Excessive Daytime Sleepiness**: Patients experience an eventual, irresistible urge to sleep during daytime hours.
2.  **Cataplexy**: A sudden, episodic loss of voluntary [[muscle tone]] (or total paralysis) while the subject is awake. 
    *   It is frequently triggered by strong emotional excitement and can persist for a few seconds to minutes.
    *   Approximately three-fourths of narcoleptic patients present initially with cataplexy.
3.  **Sleep Paralysis**: Brief episodes of total muscle paralysis occurring specifically at the onset or end of a sleep episode.

> **Mnemonic for Narcolepsy Features: CORD**
> *   **C**ataplexy (loss of muscle tone triggered by emotion)
> *   **O**rexin/hypocretin deficiency (underlying mechanism)
> *   **R**EM sleep onset (sudden transition to REM)
> *   **D**aytime sleepiness (irresistible urge to sleep)

### Epidemiology
The prevalence of narcolepsy varies significantly across different geographic and ethnic populations:
*   Japan: 1 in 600 individuals.
*   United States: 1 in 1,000 individuals.
*   Israel: 1 in 500,000 individuals.

### Diagnosis and EEG Findings
Diagnosis often relies on evaluating the patient's sleep architecture using an [[electroencephalogram]] (EEG). In a normal individual, sleep progresses through stages of non-REM sleep before reaching REM sleep. In a patient with narcolepsy, the EEG tracings will demonstrate a sudden onset of REM sleep directly from the awake state. 

### Treatment and Management
While there is no cure for narcolepsy, pharmacological interventions are utilized to manage specific symptoms and improve the patient's quality of life.

| Target Symptom | Pharmacological Agent(s) | Mechanism/Notes |
| :--- | :--- | :--- |
| **Excessive Daytime Sleepiness** | Amphetamine-like stimulants (e.g., modafinil, methylphenidate, methamphetamine) | Acts as central nervous system stimulants to promote wakefulness. |
| **Cataplexy & Sleepiness** | Gamma hydroxybutyrate (GHB) | Used to reduce the frequency of cataplexy attacks and daytime sleepiness. |
| **Cataplexy** | Antidepressants (e.g., [[imipramine]], [[desipramine]]) | Frequently used off-label to suppress REM-associated muscle atonia. |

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
