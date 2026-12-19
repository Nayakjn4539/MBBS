---
status: pending
tags: []
subject: Physiology
topic: Mechanism Of Hearing
up: 1462
---
# Properties of Sound Waves

Sound is the sensation produced when longitudinal vibrations of molecules in the external environment (like air or water) strike the [[tympanic membrane]]. These vibrations consist of alternating compression and decompression waves. 

Most naturally occurring sounds are mixtures of pure tones. An irregular, unrepeated wave pattern is perceived as noise. The physical properties of a sound wave dictate how it is interpreted by the auditory system.

> [!warning] Diagram Alert
> visual representation of sound waves illustrating differences in amplitude and frequency as well as pure tones versus noise

#### 1. Pitch (Frequency)
The pitch of a sound is directly correlated with its frequency. 
*   **Measurement:** Measured in Hertz (Hz), which equates to cycles per second.
*   **Human Audibility Range:** The normal human ear can detect frequencies ranging from **20 to 20,000 Hz**. 
*   **Maximum Sensitivity:** The ear is most sensitive to frequencies between **1,000 and 4,000 Hz**.
*   **Common Ranges:**
    *   Average male conversational voice: ~120 Hz
    *   Average female conversational voice: ~250 Hz
*   **Clinical Relevance:** In older individuals, the high-frequency range is commonly diminished (a condition known as [[presbycusis]]), often restricting hearing to 50–8,000 Hz or less.

#### 2. Loudness (Amplitude)
Loudness is directly correlated with the amplitude (peak-to-peak change in sound pressure) of a sound wave. 
*   **Measurement:** Measured using the decibel scale (dB).
*   **Power Law of Hearing:** The auditory system vastly compresses the intensity scale. The human ear can distinguish sound energies that vary by $10^{12}$ (1 trillion) times, which translates to a 1 million times increase in the amplitude of movement of the basilar membrane. However, the brain interprets this massive difference as only an approximate 10,000-fold change in loudness.

#### 3. Timbre (Quality)
Timbre is the quality of sound and is correlated with harmonic vibrations (overtones) superimposed on the fundamental frequency.
*   It allows the [[central nervous system]] to distinguish between different voices or different musical instruments even when they are producing the exact same pitch and loudness.

---

### The Decibel Scale

Because the range of sound pressures that the human ear can detect is extremely large, sound intensity is expressed on a logarithmic scale rather than a linear one. 

*   **Bel and Decibel:** The intensity of sound in bels is the logarithm of the ratio of the intensity of that sound to a standard reference sound. A decibel (dB) is 0.1 bel. 
*   **Calculation:** Sound pressure level (SPL) is calculated as $SPL = 20 \log (P/P_R)$, where *P* is the sound pressure and $P_R$ is the reference pressure.
*   **Reference Pressure ($P_R$):** The standard reference level adopted is **0.0002 dyne/cm²** at 1000 Hz, which is the absolute hearing threshold for the average human.
*   **Meaning of 0 dB:** A value of 0 dB does *not* mean the absence of sound. It simply means the sound intensity is exactly equal to the standard reference threshold. 
*   **Logarithmic Progression:** Each 10 dB interval corresponds to a 10-fold increase in actual sound intensity.

### Sound Intensity Levels and Clinical Impact

| Intensity Level | Description / Example | Clinical Impact |
| :--- | :--- | :--- |
| **0 dB** | Threshold of hearing | Minimum sound detectable by a normal ear |
| **20 - 30 dB** | Faint (whispering, quiet library) | Safe, no damage |
| **40 - 50 dB** | Moderate (rainfall, normal room noise) | Safe |
| **60 - 80 dB** | Very loud (normal conversation, alarm clock, busy traffic) | Safe |
| **85 dB+** | High intensity | **Prolonged or frequent exposure causes [[hearing loss]]** (specifically outer hair cells damage) |
| **90 - 110 dB** | Extremely high (subway, chain saw) | High risk for [[sensorineural deafness]] |
| **120 - 160 dB** | Painful (jackhammer, firearms, jet plane takeoff) | Can cause immediate pain and permanent damage to the [[organ of Corti]] |

> **Mnemonic for Sound Properties:**
> **F**ish **P**lay **A**round **L**oudly
> **F**requency = **P**itch
> **A**mplitude = **L**oudness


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
