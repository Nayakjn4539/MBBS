---
status: pending
tags: []
subject: Radiology
topic: Ultrasound
up: 39
---

# Doppler Ultrasound

# Principle and Physics of Doppler Ultrasound
The Doppler effect, first described by Christian Johann Doppler in 1842, forms the fundamental basis of Doppler ultrasonography. When high-frequency sound waves encounter moving objects, such as erythrocytes (red blood cells) in the bloodstream, the reflected sound waves undergo a distinct change in frequency. This frequency shift is directly proportional to the velocity of the moving blood.

The Doppler frequency shift ($F_d$) is calculated using the following equation:
**$F_d = 2 F_i v \cos(\theta) / c$**.
*   **$F_i$:** Incident sound frequency emitted by the probe.
*   **$v$:** Velocity of the moving blood.
*   **$c$:** Speed of sound in human tissue (approximately 1540 m/s).
*   **$\theta$ (Angle of Insonation):** The exact angle between the ultrasound beam and the direction of blood flow.

The angle of insonation is a highly critical parameter for the radiologist. The maximum Doppler shift is captured when the angle is perfectly parallel to the flow at 0 degrees ($\cos 0 = 1$). For accurate velocity estimations in clinical practice, the angle must strictly be kept below 60 degrees; at larger angles, the cosine value drops steeply, multiplying minor angle misalignments into massive velocity calculation errors. The resulting frequency shift usually falls within the human audible range, allowing the machine to output the flow characteristics as an audio signal to aid in diagnosis.

# Modalities of Doppler Ultrasound

### 1. Continuous-Wave (CW) Doppler
*   **Mechanism:** Utilizes two dedicated transducer crystals simultaneously—one continuously transmits ultrasound waves while the other continuously receives the returning echoes.
*   **Advantages:** It can accurately record extremely high-velocity flows without ever experiencing aliasing.
*   **Disadvantages:** It completely lacks depth resolution (range ambiguity); the machine analyzes all flow along the entire path of the beam and cannot isolate flow from a specific depth or individual vessel.

### 2. Pulsed-Wave (PW) Doppler
*   **Mechanism:** Uses a single crystal that rapidly alternates between transmitting short pulses of ultrasound and listening for the returning echoes.
*   **Advantages:** Provides excellent depth resolution. The operator can place an electronic gate (sample volume) at a specific depth to analyze flow from a highly localized region.
*   **Disadvantages:** Highly susceptible to **aliasing**. Because it relies on the Pulse Repetition Frequency (PRF), velocities exceeding the Nyquist limit (half the PRF) are misrepresented.

### 3. Colour Flow Doppler (CFD)
*   **Mechanism:** Analyzes the phase shift of returning echoes using autocorrelation, superimposing a 2D color-coded map of blood flow onto a standard grayscale (B-mode) anatomical image.
*   **Interpretation:** By universal convention, **Red** indicates blood flowing *towards* the transducer, while **Blue** indicates blood flowing *away* from it. Lighter shades represent higher velocities, and mosaic patterns (e.g., green/yellow) indicate turbulent flow or localized aliasing.
*   **Limitations:** Slower frame rates due to multiple samplings, and it is prone to color aliasing at high velocities.

### 4. Power Doppler
*   **Mechanism:** Analyzes the total strength (amplitude or energy) of the Doppler signal rather than the phase or frequency shift.
*   **Advantages:** Much more sensitive than Color Doppler, making it exceptional for detecting slow trickling flow in very small vessels or solid organs (e.g., testicular or ovarian torsion). It is entirely independent of the Doppler angle and does not suffer from aliasing.
*   **Disadvantages:** It sacrifices all directional and velocity information and is notoriously susceptible to flash artifacts caused by breathing or patient movement.

### 5. Duplex and Triplex Scanning
*   **Duplex Scanning:** The simultaneous combination of real-time B-mode anatomical imaging with Pulsed-Wave Doppler spectral analysis.
*   **Triplex Scanning:** The combination of B-mode, Pulsed-Wave spectral Doppler, and Color Flow Doppler.

# Spectral Waveform Analysis and Indices

The morphological shape of a spectral Doppler waveform is a direct reflection of the downstream vascular resistance and vessel health.

### Hemodynamic Flow Patterns
*   **Triphasic Flow:** Normal in high-resistance peripheral beds (e.g., femoral or brachial arteries). Shows a sharp systolic forward peak, early diastolic flow reversal, and a small late diastolic forward wave.
*   **Biphasic Flow:** Can occur due to arterial vasoconstriction, cold environments, or increasing age/vessel hardening.
*   **Monophasic Flow:** Found normally in vital visceral arteries requiring continuous perfusion throughout diastole (e.g., brain, kidneys, liver, umbilical artery). However, in peripheral vessels, a monophasic pattern with a blunted peak and delayed upstroke—known as the ***tardus-parvus*** waveform—is highly pathological and indicates a severe proximal obstruction.

### Essential Diagnostic Indices
To quantify flow and resistance without needing exact velocity measurements (which bypasses the angle of insonation requirement), radiologists rely on specific mathematical ratios:
1.  **Resistance Index (RI):** *(Peak Systolic Velocity - End Diastolic Velocity) / Peak Systolic Velocity*. Crucial for evaluating transplant rejection, acute tubular necrosis, and native renal disease (RI > 0.8 is abnormal).
2.  **Pulsatility Index (PI):** *(Peak Systolic Velocity - End Diastolic Velocity) / Time-Averaged Maximum Velocity*.
3.  **Systolic/Diastolic (S/D) Ratio:** *Peak Systolic Velocity / End Diastolic Velocity*. Widely used in obstetrics to track placental resistance.

# Key Clinical Applications

| System | Pathology / Application | Key Doppler Findings |
| --- | --- | --- |
| **Carotid Arteries** | Carotid Stenosis | - Elevated Peak Systolic Velocity (PSV > 125 cm/s indicates >50% stenosis; PSV > 210 cm/s indicates >70% stenosis).<br>- Marked spectral broadening and color aliasing at the plaque site. |
| **Abdominal** | Renal Artery Stenosis (RAS) | - Main renal artery PSV > 200 cm/s.<br>- Renal-Aortic velocity Ratio (RAR) > 3.5.<br>- Distal *tardus-parvus* waveform in the intrarenal arcuate arteries with an acceleration time > 0.07 s. |
| **Scrotal** | Testicular Torsion vs. Epididymo-orchitis | - **Torsion:** Reduced or completely absent blood flow on Power/Color Doppler.<br>- **Orchitis:** Markedly increased flow (hyperemia) and low tissue reflectivity. |
| **Obstetrics** | Intrauterine Growth Restriction (IUGR) | - Decreased diastolic flow in the umbilical artery (S/D ratio > 3.0).<br>- Severe/Impending fetal death: Absent or completely reversed end-diastolic flow. |
| **Hepatic** | Budd-Chiari Syndrome & Portal Hypertension | - Absent flow in normal hepatic veins with an abnormal network of intrahepatic collaterals.<br>- Portal hypertension shows sluggish or reversed portal vein flow. |
| **Extremities** | Arterial Occlusive Disease | - PSV ratio > 2.0-2.5 at the exact site of color aliasing indicates a significant >50% stenosis.<br>- Loss of normal triphasic wave, converting to a downstream monophasic flow. |

# Ultrasound Contrast Agents in Doppler
Doppler sensitivity can be dramatically augmented using microbubble contrast agents (e.g., SonoVue). Ranging from 1 to 10 micrometers, these gas-filled bubbles (containing air or insoluble perfluorocarbons) remain fully intravascular and safely pass through the pulmonary capillaries.
*   **Mechanism:** Because there is a massive acoustic impedance mismatch between the gas inside the bubble and the surrounding fluid/blood, they strongly backscatter the ultrasound beam, amplifying the Doppler signal by up to 100-fold during rarefaction.
*   **Utility:** Ideal for characterizing focal liver lesions, mapping tumor neovascularity, evaluating TIPS stent patency, and rescuing technically difficult non-diagnostic scans.
*   **Contraindications:** Must be avoided in patients with unstable ischemic heart disease.

# Limitations and Artifacts
*   **Aliasing:** The most common Doppler artifact. When the blood velocity creates a frequency shift that exceeds the Nyquist limit (half of the PRF), the machine displays the flow wrapping around into the opposite direction channel (red turns sharply to blue, and spectral peaks are clipped and wrap below the baseline).
*   **Flash Artifact:** A severe limitation of Power Doppler where patient movement, heavy respiration, or cardiac pulsations cause sudden, sweeping bursts of color across the screen that mimic blood flow.
*   **Acoustic Shadowing / Enhancement:** Highly reflecting structures (like gallstones, bone, or heavily calcified plaques) completely block transmission, dropping a dark clean shadow that obscures blood vessels underneath, rendering Doppler useless in that region.

# Quick Mnemonics

**Mnemonic to remember Doppler flow characteristics by Organ:**
***"Vital Organs Need MORE Blood"*** -> **M**onophasic, **L**ow **R**esistance flow is required continuously for the Brain (Carotids), Liver (Hepatic), Kidneys (Renal), and Placenta (Umbilical).
***"Extremities Try Hard"*** -> **Tri**phasic, **H**igh Resistance flow is normal for resting arms and legs.

**Mnemonic for Power Doppler Traits:**
***"POWER"***
*   **P**oor temporal resolution (flash artifacts)
*   **O**utstanding sensitivity to slow/trickle flow
*   **W**ithout phase (ignores directional information)
*   **E**xact angle doesn't matter (angle independent)
*   **R**esistant to aliasing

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
