---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1349
---

# Orexin System

**Overview & Source**
*   Orexin, also referred to as hypocretin, is a vital neuropeptide synthesized and secreted exclusively by neurons located in the lateral hypothalamus.
*   These specialized orexin-producing neurons project widely throughout the central nervous system to coordinate and regulate essential physiological states.

**Physiological Functions**
*   **Regulation of the Sleep-Wake Cycle:**
    *   Orexin acts as a critical "switch" that regulates the transitions between sleep and wakefulness.
    *   It actively promotes and maintains the awake state by stimulating other arousal-promoting centers in the brainstem.
*   **Regulation of Appetite and Metabolism:**
    *   Orexin-A acts as a central stimulus for food intake (an orexigenic effect), functionally integrating nutritional signals with cortical arousal.

> [!warning] Diagram Alert
> Flowchart illustrating the lateral hypothalamus releasing orexin, which subsequently projects to and activates brainstem arousal centers to promote wakefulness and stimulates higher centers for food intake

### Pathophysiology: [[Narcolepsy]]

Defects or destruction within the orexin system are the primary underlying cause of narcolepsy, a chronic neurological sleep disorder marked by an inability to normally regulate sleep-wake cycles. 

| Clinical Feature | Pathophysiological Description |
| :--- | :--- |
| **Underlying Defect** | The brains of affected individuals exhibit a significant depletion of hypocretin (orexin)-producing neurons in the [[Adrenal Gland\|hypothalamus]]. |
| **Genetic/Immune Link** | Demonstrates a strong familial incidence associated with [[major histocompatibility complex]] (MHC) class II antigens, specifically at the HLA-DR2 or HLA-DQW1 locus. This suggests a targeted autoimmune destruction of orexin neurons. |
| **Cataplexy** | A sudden, episodic loss of voluntary muscle tone while the patient is awake, frequently triggered by strong emotional excitement. |
| **Sleep Attacks** | An overwhelming and irresistible urge to sleep during the daytime. |
| **Abnormal REM Sleep Onset** | Patients often enter REM sleep directly and suddenly from the awake state, bypassing the normal progression that begins with NREM sleep. |
| **Sleep Paralysis** | Brief periods of total paralysis that occur at the immediate beginning or end of sleep. |

**Mnemonic for the Orexin System:**
*   **O.R.E.X.I.N.**
    *   **O**utstandingly awake (Primary role is promoting wakefulness)
    *   **R**EM sleep regulator (Prevents abnormal REM sleep onset)
    *   **E**ating/Energy (Stimulates food intake)
    *   **X**-out in Narcolepsy (System is severely deficient in this disorder)
    *   **I**mmune destruction (HLA-linked autoimmune loss of cells causes the disease)
    *   **N**eurons located in the lateral hypothalamus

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
