---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1342
---

# Alpha Waves

### Characteristics of Alpha Waves

Alpha waves are rhythmic electrical potentials recorded on an [[Electroencephalogram]] (EEG) that reflect the synchronized firing of neurons in the cerebral cortex. 

*   **Frequency:** 8 to 13 Hz (cycles per second).
*   **Amplitude:** 50 to 100 µV.
*   **Location:** Found predominantly in the posterior half of the brain, specifically the parieto-occipital regions. They can also be recorded to a lesser extent from the parietal regions and frontal regions of the scalp.
*   **Physiological State:** Most prominent in a normal, healthy adult who is awake, mentally relaxed, and resting quietly with their **eyes closed**. They are associated with a decreased level of attention.
*   **Disappearance:** Alpha waves completely disappear during deep slow-wave sleep and are replaced by other waveforms (like delta waves). 

> [!warning] Diagram Alert
> EEG tracing showing the difference between synchronized alpha rhythm (eyes closed) and desynchronized beta rhythm (eyes open) demonstrating alpha block

### Alpha Block (Arousal Response)

The alpha rhythm is highly responsive to visual input and mental concentration. 

*   **Mechanism:** When a person opens their eyes or focuses attention on a specific cognitive task, the synchronized discharge of cortical neurons is disrupted. 
*   **Transition:** The high-amplitude, regular alpha waves are instantly replaced by asynchronous, low-voltage, high-frequency [[beta waves]] (13 to 30 Hz).
*   **Terminology:** This immediate replacement of the alpha rhythm by beta activity is clinically referred to as **alpha block**, the **arousal response**, or the **alerting response**.

### Developmental Variations with Age

The baseline frequency of the dominant resting EEG rhythm undergoes significant changes throughout human development:
*   **Infants:** Display fast, beta-like activity, but the baseline occipital rhythm is extremely slow (0.5 to 2 Hz).
*   **Childhood:** The slow occipital rhythm gradually speeds up as the nervous system matures.
*   **Adolescence:** The classic adult alpha pattern (8 to 13 Hz) fully emerges and stabilizes.

### Factors Influencing Alpha Rhythm Frequency

Various physiological, metabolic, and pharmacological factors can significantly alter the frequency and amplitude of alpha waves. 

| Category | Factors Decreasing Alpha Frequency | Factors Increasing Alpha Frequency |
| :--- | :--- | :--- |
| **Metabolic / Systemic** | [[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia\|Hypoglycemia]] (low blood glucose)<br>[[Hypothermia]] (low body temperature)<br>Low adrenal glucocorticoids<br>[[Hypercapnia]] (high arterial PCO2) | Hyperglycemia<br>Hyperthermia<br>Increased glucocorticoids<br>Hypocapnia (low arterial PCO2) |
| **Pathological** | Metabolic encephalopathy<br>Toxic encephalopathy<br>[[Hyponatremia]]<br>[[Vitamin B12 deficiency]] | N/A |
| **Pharmacological** | Acute intoxication from:<br>- Alcohol<br>- Amphetamines<br>- [[Barbiturates]]<br>- [[Phenytoin]]<br>- Antipsychotics | N/A |

*Note:* [[Propofol]], a commonly used hypnotic/sedative drug, can uniquely induce an EEG rhythm that is highly analogous to the classic alpha rhythm.

#### Clinical Application: Forced Over-breathing
Voluntary hyperventilation (forced over-breathing) lowers the PaCO2 ([[hypocapnia]]), which temporarily increases the frequency of the alpha rhythm. This technique is commonly used clinically during an Electroencephalogram to provoke and unmask latent EEG abnormalities or epileptic foci.

### Mnemonic for Factors Decreasing Alpha Frequency

To remember the major metabolic and toxic causes that slow down the alpha rhythm, use the mnemonic **CHILL B**:
*   **C** - **C**ortisol is low (decreased adrenal glucocorticoids)
*   **H** - **H**ypoglycemia / **H**ypothermia / **H**yponatremia
*   **I** - **I**ntoxication (alcohol, barbiturates, amphetamines, phenytoin)
*   **L** - **L**ow [[Vitamin B12]]
*   **L** - **L**evel of CO2 is high (hypercapnia)
*   **B** - **B**rain encephalopathies (toxic or metabolic)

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
