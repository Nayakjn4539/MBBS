---
status: pending
tags: []
subject: Surgery
topic: Vascular
up: 247
---


# Duplex Doppler Ultrasound (Vascular)

### Definition and Principle
**Duplex ultrasound** is the gold standard non-invasive investigation for vascular pathology. As the name implies ("Duplex" = Double), it combines two modalities in real-time:
1.  **B-Mode (Brightness Mode):** Provides a grayscale, two-dimensional anatomic image of the blood vessel and surrounding soft tissues.
2.  **Doppler Ultrasound:** Assesses the hemodynamics (blood flow) based on the **Doppler shift principle** (change in frequency of sound waves reflected by moving red blood cells).

This combination allows for the simultaneous visualization of the vessel anatomy (lumen, wall thickness, thrombus) and the physiological characteristics of blood flow (velocity, direction, turbulence).

---

### Indications
#### Venous System
*   **Diagnosis of [[Deep Vein Thrombosis]] (DVT):** Assessment of vein compressibility and flow.
*   **Evaluation of [[Varicose Veins]]:** To identify reflux at the Saphenofemoral junction (SFJ), Saphenopopliteal junction (SPJ), and incompetent Perforator veins.
*   **Venous Mapping:** Pre-operative marking for bypass grafts (e.g., harvesting Long saphenous vein) or dialysis access.
*   **Chronic Venous Insufficiency:** Assessment of valvular competence.

#### Arterial System
*   **Peripheral Arterial Disease (PAD):** Localization of stenosis or occlusion in lower/upper limbs.
*   **Carotid Artery Disease:** Grading of Carotid stenosis to prevent stroke.
*   **Aneurysms:** Screening and surveillance of Abdominal Aortic Aneurysm (AAA) and peripheral aneurysms (e.g., popliteal).
*   **Renal Artery Stenosis:** Evaluation of secondary hypertension.
*   **Graft Surveillance:** Monitoring potency of bypass grafts and stents.

---

### Technical Aspects and Equipment

| Component | Description |
| :--- | :--- |
| **Transducer (Probe)** | **Linear Array (7.5–13 MHz):** High frequency, used for superficial structures (e.g., leg veins, carotids). Provides high resolution but low penetration.<br>**Curvilinear (2–5 MHz):** Low frequency, used for deep structures (e.g., Aorta, IVC, iliac vessels). |
| **Color Flow Mapping** | Superimposes color on the B-mode image to indicate flow direction. <br>**Mnemonic: BART** (Blue Away, Red Towards the probe). |
| **Spectral Doppler** | Displays flow velocity over time (waveform). Used to measure peak systolic velocity (PSV) and end-diastolic velocity (EDV). |

> [!warning] Diagram Alert
> Schematic of a Duplex Ultrasound machine screen showing the split view: Top half showing the color flow vessel cross-section (B-mode + Color) and bottom half showing the spectral waveform graph

---

### Examination of Venous System (Lower Limb)

#### 1. Patient Positioning
*   **For Varicose Veins (Reflux):** The patient must be **standing**. This maximizes venous distension and allows gravity to provoke reflux. The patient faces the examiner with the weight on the contralateral limb.
*   **For DVT:** The patient is usually **supine** with the head elevated (reverse Trendelenburg) to pool blood in the legs.

#### 2. Anatomical Landmarks: The "Mickey Mouse" Sign
At the groin, a transverse view is used to identify the anatomy.
*   **Face:** Common Femoral Vein (CFV).
*   **Lateral Ear:** Common Femoral Artery (CFA).
*   **Medial Ear:** Great Saphenous Vein (GSV).
This view is crucial for assessing the **Saphenofemoral Junction (SFJ)**.

> [!warning] Diagram Alert
> Cross-section diagram of the right groin ultrasound view showing the "Mickey Mouse" sign. Label the Common Femoral Artery as the lateral ear, Common Femoral Vein as the face, and Great Saphenous Vein as the medial ear

#### 3. Functional Tests
*   **Compressibility Test:** The primary test for DVT. The probe presses down on the vein.
    *   *Normal:* Vein walls collapse completely (touch each other).
    *   *DVT:* Vein is non-compressible or partially compressible due to intraluminal thrombus.
*   **Valsalva Maneuver:** Increases intra-abdominal pressure. Used to detect reflux at the SFJ.
    *   *Normal:* Flow stops.
    *   *Incompetence:* Retrograde flow (reflux) is seen/heard.
*   **Distal Augmentation (Calf Squeeze):** Squeezing the calf pushes blood up.
    *   *Normal:* Rush of antegrade flow, followed by silence (valves close).
    *   *Reflux:* Retrograde flow occurs after the squeeze release.

#### 4. Diagnostic Criteria
*   **Reflux (Incompetence):** Retrograde flow lasting **> 0.5 seconds** in superficial veins or **> 1.0 second** in deep veins indicates valvular incompetence.
*   **DVT:** Lack of compressibility, absence of flow, and visualization of echogenic thrombus.

---

### Examination of Arterial System

#### 1. Waveform Analysis
The spectral Doppler waveform indicates the health of the arterial flow.

| Waveform Type | Description | Clinical Significance |
| :--- | :--- | :--- |
| **Triphasic** | Three distinct phases: rapid systolic upstroke, early diastolic flow reversal, and late diastolic forward flow. | **Normal** high-resistance arterial flow (e.g., femoral artery). |
| **Biphasic** | Loss of the late diastolic component or the flow reversal. | Mild to moderate stenosis or proximal disease. |
| **Monophasic** | Slow upstroke (parvus) and prolonged peak (tardus). Forward flow throughout the cycle. | **Severe stenosis** or occlusion proximal to the recording site. |

#### 2. Detection of Stenosis
*   **Velocity:** Velocity increases at the site of stenosis (the "jet" effect).
*   **Spectral Broadening:** Due to turbulence, the clear "window" under the systolic peak is filled in.
*   **Aliasing:** If the velocity exceeds the sampling limit (Nyquist limit), the color display creates a mosaic pattern, and the spectral waveform wraps around the baseline.

---

### Advantages and Limitations

**Advantages:**
*   **Non-invasive:** No needles or catheters required.
*   **Radiation-free:** Safe for pregnancy and repeated use.
*   **Anatomical & Functional:** Provides hemodynamic data (reflux/stenosis) alongside anatomy.
*   **Cost-effective:** Cheaper than CT/MR Angiography.

**Limitations:**
*   **Operator Dependent:** Results rely heavily on the skill of the sonographer.
*   **Patient Factors:** Obesity, bowel gas (obscures iliac vessels/aorta), and severe calcification (acoustic shadowing) can limit image quality.
*   **Deep Vessels:** Reduced resolution for very deep structures (e.g., in heavy patients).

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
