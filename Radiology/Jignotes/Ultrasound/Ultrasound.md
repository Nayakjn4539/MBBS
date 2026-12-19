---
status: pending
tags: []
subject: Radiology
topic: Ultrasound
up: 38
---

# Ultrasound

# Physics and Fundamentals of Ultrasound

Ultrasound (USG) utilizes sound waves with frequencies exceeding the upper limit of human hearing (>20,000 Hz) to create diagnostic images based on the acoustic properties of tissues. In diagnostic medical imaging, the typical frequency range used is 1 to 20 MHz (MegaHertz). 

*Important Mnemonic for Frequency vs. Penetration:* 
**High Frequency = High Resolution but Highly attenuated (Short Penetration).** 
*Think of a high-frequency probe like a sprinter—fast and detailed, but gets tired quickly (superficial structures only).*
**Low Frequency = Low Resolution but Long Penetration.** 
*Think of a low-frequency probe as a marathon runner—goes the distance for deep organs, but lacks fine detail.*.

### The Piezoelectric Effect
Ultrasound generation and detection rely heavily on the **Piezoelectric Effect**, originally discovered by Pierre Curie. 
*   **Transmission (Reverse Piezoelectric Effect):** When an alternating electrical current is applied to specific crystals in the ultrasound probe, the crystals physically deform and vibrate, generating mechanical sound waves.
*   **Reception (Direct Piezoelectric Effect):** When returning sound waves (echoes) strike the crystal, the mechanical pressure deforms the crystal, which then converts the physical energy back into an electrical voltage.
*   **Crystal Material:** The most commonly used synthetic piezoelectric crystal in modern diagnostic probes is **Lead Zirconate Titanate (PZT)**. 

### Sound Wave Propagation and Interactions
Ultrasound travels as a longitudinal mechanical wave consisting of alternating compressions (high pressure) and rarefactions (low pressure). The average velocity of sound in human soft tissue is a constant **1540 meters/second**. 

When sound waves travel through the body, they undergo several interactions:
*   **Reflection:** Echoes are created when sound waves hit a boundary between two tissues with different **acoustic impedances** (tissue density x sound velocity). The greater the impedance mismatch, the stronger the reflection.
*   **Scattering:** Occurs when the sound wave strikes objects smaller than its wavelength (e.g., red blood cells). This is crucial for Doppler imaging and creates the characteristic "speckle" appearance of solid organs like the liver.
*   **Refraction:** The bending of the sound beam as it crosses a boundary between tissues with different sound velocities, governed by Snell's Law.
*   **Attenuation:** The progressive loss of acoustic energy as the wave travels, due to absorption (conversion to heat), reflection, and scattering. Air and bone cause massive attenuation, making them the enemies of ultrasound.

***

# Transducer Anatomy and Beam Geometry

To produce clear images, the ultrasound probe (transducer) is intricately designed with specific layers:

*   **Piezoelectric Crystal (PZT):** The active element generating and receiving the sound waves.
*   **Matching Layer:** Positioned on the transducer face. Its acoustic impedance lies exactly between the PZT crystal and human skin. It is typically one-fourth of a wavelength thick. It drastically minimizes sound reflection at the skin surface, allowing waves to enter the body.
*   **Acoustic Coupling Gel:** Applied to the skin to displace all air pockets. Because air reflects almost 100% of ultrasound waves, the gel acts as a seamless acoustic bridge.
*   **Backing (Damping) Block:** Placed behind the crystal, made of tungsten and epoxy resin. It acts like a brake, stopping the crystal from ringing too long. This creates short, crisp ultrasound pulses, which vastly improves **axial resolution** (the ability to distinguish structures parallel to the beam).

### Beam Geometry
*   **Fresnel Zone (Near Field):** The portion of the beam closest to the transducer where the beam converges and narrows. Lateral resolution is best at the end of the near field.
*   **Fraunhofer Zone (Far Field):** The portion of the beam beyond the focal point where it begins to diverge and widen, resulting in degraded image resolution.

***

# Modes of Ultrasound Display

Ultrasound machines convert returning echoes into digital images based on the amplitude of the echo and the time it took to return.

| Mode | Characteristics and Clinical Applications |
| --- | --- |
| **A-Mode**<br>*(Amplitude)* | <ul><li>1-Dimensional graph.</li><li>X-axis = Depth; Y-axis = Echo Amplitude.</li><li>**Uses:** Ophthalmology (orbital biometry, measuring eye length) and echoencephalography.</li></ul> |
| **B-Mode**<br>*(Brightness)* | <ul><li>2-Dimensional gray-scale image (the standard USG image).</li><li>Echo amplitude is converted into dots of varying brightness.</li><li>**Uses:** Real-time imaging of anatomical structures, solid organs, and cysts.</li></ul> |
| **M-Mode**<br>*(Motion)* | <ul><li>Plots moving structures over time.</li><li>X-axis = Time; Y-axis = Depth.</li><li>**Uses:** Fetal heart rate monitoring, echocardiography (valvular motion).</li></ul> |

***

# Basic Acoustic Appearances and Artifacts

Recognizing standard tissue appearances and ultrasound artifacts is fundamental to interpretation. 

### Tissue Echogenicity
*   **Anechoic (Black):** Fluid-filled structures transmit sound perfectly without producing internal echoes. Examples: Simple cysts, distended urinary bladder, gallbladder.
*   **Hyperechoic (White):** Highly reflective structures. Examples: Bone, calcifications, stones, fat.
*   **Hypoechoic (Dark Gray):** Tissues that reflect fewer sound waves compared to surrounding tissue. Examples: Solid tumors, normal lymph nodes.
*   **Isoechoic:** Having the same echogenicity as the surrounding background tissue.

### Common Ultrasound Artifacts

| Artifact | Description and Clinical Significance |
| --- | --- |
| **Posterior Acoustic Shadowing** | <ul><li>A black, hypoechoic band deep to a highly attenuating or reflective structure.</li><li>The sound wave is completely blocked.</li><li>**Significance:** Diagnostic hallmark for gallstones, renal calculi, and bone.</li></ul> |
| **Posterior Acoustic Enhancement** | <ul><li>A bright, hyperechoic region deep to an anechoic fluid-filled structure.</li><li>Because fluid does not attenuate sound, the beam hitting tissues deep to the fluid is unusually strong.</li><li>**Significance:** Proves a structure is truly fluid-filled (e.g., simple cyst, urinary bladder).</li></ul> |
| **Reverberation & Comet Tail** | <ul><li>Multiple, parallel, bright linear echoes appearing deep to a highly reflective interface.</li><li>Caused by sound bouncing back and forth repeatedly between two reflectors.</li><li>**Significance:** Seen with metallic clips, needles, adenomyomatosis of the gallbladder, and air/gas in the lungs.</li></ul> |
| **Speckle** | <ul><li>A textured, grainy appearance caused by the constructive and destructive interference of scattered echoes.</li><li>**Significance:** Forms the characteristic parenchymal appearance of organs like the liver and spleen.</li></ul> |

***

# Doppler Ultrasound Principles

Doppler ultrasound evaluates moving structures—primarily red blood cells—by measuring the **Doppler Shift**: the difference between the transmitted and received frequencies.

*   If blood moves **toward** the probe, the returning frequency increases (Positive Shift, traditionally coded **Red**).
*   If blood moves **away from** the probe, the returning frequency decreases (Negative Shift, traditionally coded **Blue**).

*Mnemonic for Color Doppler:* **BART** = **B**lue **A**way, **R**ed **T**oward.

### The Doppler Equation and Angle of Insonation
**Formula:** *fd = (2 × fi × v × cosθ) / c*
*(where fd = Doppler shift, fi = incident frequency, v = blood velocity, c = speed of sound, and θ = Doppler angle)*

**Critical Physics Rule:** The Doppler angle (θ) between the ultrasound beam and the blood vessel must be **less than 60 degrees** for accurate velocity calculations. If the beam is strictly perpendicular to the vessel (90 degrees), cos(90) = 0, meaning absolutely **zero flow** will be detected.

### Types of Doppler Techniques

1.  **Continuous Wave (CW) Doppler:**
    *   Uses two distinct crystals (one constantly sending, one constantly receiving).
    *   *Pros:* Can measure extremely high velocities without aliasing.
    *   *Cons:* No depth resolution (range ambiguity); it captures all flow along the beam path.
2.  **Pulsed Wave (PW) Doppler:**
    *   Uses a single crystal that alternates between sending and receiving. A "sample gate" is placed over a specific vessel.
    *   *Pros:* Excellent depth resolution (you know exactly where the flow is coming from).
    *   *Cons:* Subject to **aliasing** (inability to correctly display very high velocities, causing the spectral peak to wrap around to the negative side) if the flow exceeds the Nyquist limit.
3.  **Color Flow Doppler:**
    *   Superimposes color-coded velocity and direction information over a 2D B-mode anatomical image.
4.  **Power Doppler:**
    *   Analyzes only the amplitude (strength) of the Doppler signal, completely ignoring direction and velocity.
    *   *Pros:* Highly sensitive to extremely slow flow (e.g., testicular/ovarian torsion, solid organ perfusion). Not affected by the Doppler angle. No aliasing.
    *   *Cons:* Flash artifacts from patient movement; provides no directional information.

### Doppler Waveform Patterns
*   **Triphasic Flow:** Normal in high-resistance peripheral arteries (e.g., femoral artery). Consists of forward systolic flow, a brief early diastolic reversal, and a small forward late diastolic flow.
*   **Biphasic Flow:** Seen in states of arterial vasoconstriction.
*   **Monophasic Flow:** 
    *   *Normal:* In low-resistance visceral beds (e.g., Renal, Hepatic, Umbilical, or Internal Carotid arteries) which require continuous forward flow throughout diastole. 
    *   *Abnormal:* A "Tardus-Parvus" monophasic wave (delayed systolic upstroke and low peak) seen distal to a severe arterial stenosis.

***

# Advanced Ultrasound Technologies

*   **Tissue Harmonic Imaging (THI):** The machine sends out a low fundamental frequency but only listens for the "harmonic" frequencies (multiples of the transmitted frequency, e.g., send 2 MHz, receive 4 MHz). Because harmonic waves are generated deep within the tissue, they avoid superficial body wall scatter, dramatically reducing noise and clearing out artifacts like acoustic reverberation.
*   **Contrast-Enhanced Ultrasound (CEUS):** Employs intravenous microbubbles (gas cores like sulfur hexafluoride encased in lipid/protein shells, 1–10 µm in size). Due to the massive acoustic impedance difference between the gas bubbles and blood, they reflect sound intensely. CEUS is brilliant for visualizing complex liver tumor perfusion and endoleaks without the nephrotoxicity associated with CT/MRI contrasts.
*   **Elastography:** Evaluates tissue stiffness (elasticity). Tissues are mechanically compressed (either manually or via focused acoustic pulses), and the machine maps the resulting strain. Malignant tumors and fibrotic liver tissues are harder and deform less than normal soft tissues.

***

# Clinical Indications of Ultrasound

Ultrasound is deeply integrated across all radiological subspecialties due to its lack of ionizing radiation, real-time capability, and portability.

### 1. Obstetrics & Gynecology (OB/GYN)
*   **First Trimester Dating:** Crown Rump Length (CRL) is the most accurate method for dating.
*   **Fetal Anomalies:** Targeted scans for nuchal translucency, neural tube defects, and congenital heart defects.
*   **IUGR Assessment:** Umbilical artery Doppler. An increased Systolic/Diastolic (S/D) ratio (>3.0) or absent/reversed end-diastolic flow is ominous for severe placental insufficiency and impending fetal compromise.
*   **Pelvic Pathology:** Transvaginal sonography (TVS) is superior for ectopic pregnancy, pelvic inflammatory disease (PID), adnexal torsion (assessed via Power Doppler), and differentiating simple ovarian cysts from hemorrhagic/malignant masses.

### 2. Abdomen & Gastrointestinal
*   **Biliary System:** Investigation of choice for cholelithiasis (gallstones appearing as hyperechoic foci with posterior shadowing), acute cholecystitis, and obstructive jaundice.
*   **Liver:** Distinguishing solid masses (hepatocellular carcinoma, hemangioma) from cystic structures. Portal vein duplex scanning for portal hypertension and Budd-Chiari syndrome.
*   **Pediatric GI:** Investigation of choice for Congenital Hypertrophic Pyloric Stenosis (CHPS) and Intussusception (target sign).
*   **Acute Abdomen:** Readily visualizes acute appendicitis as a non-compressible, blind-ending tubular structure >6 mm in diameter with surrounding hyperechoic inflamed fat.

### 3. Genitourinary Tract
*   **Kidneys:** Assessing hydronephrosis, simple cortical cysts, polycystic kidney disease, and solid masses (e.g., Wilms' tumor or RCC).
*   **Testicular:** Primary modality for acute scrotum. Distinguishes testicular torsion (absent flow on Doppler) from epididymo-orchitis (hyperemia/increased flow).
*   **Prostate:** Transrectal ultrasound (TRUS) for volume measurement and guiding prostate biopsies.

### 4. Vascular
*   **Carotid Doppler:** Assesses Intima-Media Thickness (IMT) and quantifies Internal Carotid Artery (ICA) stenosis using Peak Systolic Velocity (PSV) measurements. (e.g., PSV > 125 cm/s suggests >50% stenosis).
*   **DVT (Deep Vein Thrombosis):** Investigation of choice for lower limb DVT (lack of venous compressibility and absent flow).
*   **Peripheral Arterial Disease (PAD):** Evaluates bypass graft patency and native vessel stenosis.

### 5. Point of Care & Trauma
*   **FAST Scan:** Focused Assessment with Sonography for Trauma. Rapid bedside tool to detect free intraperitoneal fluid (hemoperitoneum) or pericardial effusion in hemodynamically unstable patients.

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
