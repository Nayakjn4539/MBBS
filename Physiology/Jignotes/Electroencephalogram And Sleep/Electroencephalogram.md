---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1341
---

# Electroencephalogram

### Electroencephalogram (EEG)

An electroencephalogram (EEG) is the graphic record of the spontaneous electrical activities generated in the cerebral cortex, picked up from the brain's surface through electrodes placed on the scalp. It is an essential diagnostic tool for assessing abnormalities in the electrical activities of the brain, evaluating [[sleep disorders]], and diagnosing epilepsies.

> [!warning] Diagram Alert
> Placement of EEG electrodes on the scalp and the recording setup

#### Mechanism of Genesis of EEG Waves
*   **Source of Electrical Activity:** The EEG waves normally reflect the summed extracellular currents resulting from the generation of postsynaptic potentials (both EPSPs and IPSPs) in the pyramidal cells of the cerebral cortex. 
*   **Not Action Potentials:** The EEG is a measure of the summation of dendritic postsynaptic potentials rather than propagated [[Action Potential|action potentials]]. 
*   **The Cortical Dipole:** The cell body-dendrite relationship in cortical neurons acts as a constantly shifting dipole. When the sum of dendritic activity is negative relative to the cell body, the neuron is depolarized and hyperexcitable; when positive, it is hyperpolarized and less excitable.
*   **Role of Synchronization:** For the activity of a group of neurons to generate a detectable EEG event on the skull, they must be oriented so that their individual currents summate. Thousands to millions of neurons must fire in synchrony to produce a recordable wave. 
*   **Subcortical Influence:** These spontaneous activities of cortical neurons are heavily influenced by afferent inputs arising from the [[thalamus]] and the [[brainstem reticular formation]], which entrain the cortical neurons to produce characteristic rhythmic waves.

#### Normal EEG Rhythms
EEG wave patterns are classified primarily by their frequency (measured in Hertz, Hz) and amplitude (measured in microvolts, µV). 

**Mnemonic to remember EEG waves from fastest to slowest:**
> **B**ats **A**lways **T**hink **D**eeply
> **B**eta (>13 Hz) → **A**lpha (8-13 Hz) → **T**heta (4-7 Hz) → **D**elta (<4 Hz)

| Wave Type | Frequency (Hz) | Amplitude (µV) | Normal Physiological State |
| :--- | :--- | :--- | :--- |
| **Beta rhythm** | 13–30 | Low | Alert, awake, open eyes, focused attention, or REM sleep. |
| **Alpha rhythm** | 8–13 | 50–100 | Awake but relaxed, resting with eyes closed. Most prominent in the parieto-occipital regions. |
| **Theta rhythm** | 4–7 | Moderate | Normal in children and during light sleep (Stages 1, 2, and 3). Abnormal in awake adults (indicates brain dysfunction). |
| **Delta rhythm** | 0.5–4 | High (up to 200) | Normal in deep sleep (Stages 3 and 4) and in infancy. Indicates serious brain disorders or [[coma]] if seen in awake adults. |
| **Gamma rhythm** | 30–80 | Low | Focused attention and high-level cognitive processing. |

> [!warning] Diagram Alert
> Tracings of Alpha, Beta, Theta, and Delta EEG waves showing frequency and amplitude differences

#### The Alpha Block (Arousal Response)
When a person who is resting quietly with their eyes closed (displaying a prominent alpha rhythm) opens their eyes and focuses their attention, the highly synchronized 8–13 Hz alpha rhythm is suddenly replaced by an irregular, low-voltage, high-frequency (13–30 Hz) beta rhythm. 
*   This phenomenon is known as the **alpha block**, **arousal response**, or **alerting response**.
*   It represents a state of *desynchronization*, where increased sensory input causes neurons to fire rapidly but asynchronously, resulting in lower amplitude waves that nullify each other.
*   *Factors altering Alpha Frequency:* The frequency of the alpha rhythm is decreased by [[Hypoglycemia in neonate|hypoglycemia]], [[hypothermia]], low levels of glucocorticoid hormones, and high arterial PCO2.

#### EEG Changes During Sleep
The EEG is instrumental in differentiating the stages of the sleep-wake cycle.

*   **Non-REM sleep (Slow-wave sleep):**
    *   **Stage 1:** Transition from wakefulness; characterized by a slight slowing of the EEG and the appearance of [[theta waves]].
    *   **Stage 2:** Marked by the appearance of [[sleep spindles]] (12–14 Hz bursts) and high-amplitude biphasic waves called **K complexes**.
    *   **Stage 3:** Appearance of high-amplitude [[delta waves]] mixed with theta activity.
    *   **Stage 4:** Maximum slowing; dominated almost entirely by large, synchronized delta waves.
*   **REM sleep (Paradoxical sleep):** 
    *   The EEG pattern abruptly changes to a low-voltage, high-frequency activity that closely resembles the awake, alert state (beta-like activity), despite the person being in deep sleep with profound muscle atonia.

> [!warning] Diagram Alert
> EEG patterns showing the progression from Stage 1 through Stage 4 NREM sleep, followed by REM sleep

#### Clinical Applications of EEG
The EEG is a vital, non-invasive tool used to diagnose and monitor various neurological disorders.

*   **Diagnosis of [[Epilepsy]]:** The EEG can confirm the type of seizure and localize the epileptogenic focus (the cortical site of abnormal discharge).
    *   *Generalized tonic-clonic seizures (Grand mal):* Fast EEG activity during the tonic phase, followed by slow waves, each preceded by a spike, during the clonic jerks.
    *   *[[Absence seizures]] (Petit mal):* Characterized by a highly distinct **3/second spike-and-wave pattern** (spike and dome pattern) that occurs over most or all of the cerebral cortex.
    *   *Focal seizures:* Show localized spikes or sharp waves restricted to specific cortical regions (e.g., temporal lobe).
*   **Detection of Intracranial space-occupying lesions:** Cerebral tumors or a [[subdural hematoma]] do not directly produce electrical activity, but they compress adjacent normal neurons, causing localized irregular or slow waves (delta activity).
*   **Assessment of Consciousness and Brain Death:** During coma, the EEG is heavily dominated by delta activity. A sustained, completely flat (isoelectric) EEG tracing, in the absence of central nervous system depressants or hypothermia, is a key clinical criterion for defining brain death.
*   **Diagnosis of Sleep Disorders:** Used to analyze [[polysomnography]] recordings for conditions like [[narcolepsy]] (characterized by early onset of REM sleep) and [[sleep apnea]].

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
