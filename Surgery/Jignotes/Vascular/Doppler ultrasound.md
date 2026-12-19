---
status: pending
tags: []
subject: Surgery
topic: Vascular
up: 246
---

# Doppler Ultrasound in Vascular Surgery

Doppler ultrasound is a fundamental non-invasive diagnostic tool in vascular surgery that utilizes the **Doppler effect** to evaluate blood flow velocity and direction within vessels. It is the primary investigation for both arterial diseases and venous disorders.

### Principles and Modalities

The technique relies on the frequency shift of sound waves refected of moving red blood cells.

*   **Continuous Wave (CW) Doppler:**
    *   Uses two crystals (one transmits, one receives).
    *   **Hand-held Doppler:** Commonly used at the bedside to assess the Ankle Brachial Pressure Index (ABPI) and to listen to arterial signals.
    *   Cannot provide depth information or cross-sectional images.
*   **Pulsed Wave (PW) Doppler:**
    *   Uses a single crystal to transmit and receive.
    *   Allows sampling of flow at a specific depth (sample volume).
    *   Used for **Spectral Analysis** (analyzing waveforms).
*   **Color Flow Doppler:**
    *   Superimposes color over a B-mode (grayscale) image to indicate flow direction and mean velocity.
    *   **BART convention** (Standard): **B**lue **A**way, **R**ed **T**owards the probe.
    *   *Note:* In venous scanning, it is conventional to use **Blue** to represent antegrade venous flow (towards the heart) and **Red** for reverse flow (reflux).
*   **Duplex Scan:**
    *   Combines **B-mode imaging** (high-resolution grayscale anatomy) with **Doppler flow** information.
    *   Provides both functional (flow) and anatomical (structure) information.
    *   **Triplex Scan:** Adds color flow mapping to the Duplex.

---

### Venous Doppler and Duplex Assessment

This is the investigation of choice for [[Varicose Veins]] and [[Deep Vein Thrombosis]] (DVT).

#### 1. Assessment of Varicose Veins
*   **Patient Position:** Examination is ideally performed with the patient **standing** to maximize venous distension and detect reflux. The patient faces the examiner with the weight on the opposite limb and the leg to be examined externally rotated.
*   **Probe Selection:** High-frequency linear array transducer (**7.5–13 MHz**) is appropriate for most lower limbs.
*   **Key Landmarks:**
    *   **Mickey Mouse Sign:** Seen at the groin in a transverse view.
        *   **Face:** Common Femoral Vein (CFV).
        *   **Ears:** Common Femoral Artery (CFA) (Lateral) and Great Saphenous Vein (GSV) (Medial).
        *   *Note:* The Profunda Femoris Artery is **not** a part of the Mickey Mouse sign.

> [!warning] Diagram Alert
> Cross-sectional diagram of the groin vessels showing the Mickey Mouse sign: CFA as one ear, GSV as the other ear, and CFV as the face

*   **Indications for Scan:**
    1.  **Saphenofemoral Junction (SFJ) Incompetence:** Assessed in transverse view.
    2.  **Saphenopopliteal Junction (SPJ) Incompetence.**
    3.  **Perforator Incompetence:** Locates "blow-outs" or incompetent communicating veins.
    4.  **Venous Hemodynamical Mapping (VHM) / Cartography:** Essential preoperative mapping of venous anatomy and reflux sources.

*   **Interpretation of Signals:**
    *   **Uniphasic Signal:** Flow in one direction (Normal).
    *   **Biphasic Signal:** Indicates reversal of flow (Incompetence/Reflux).
    *   **Reflux:** Defined as retrograde flow lasting **>0.5 seconds** upon release of distal compression (calf squeeze) or during the Valsalva maneuver.

#### 2. Assessment of Deep Vein Thrombosis (DVT)
*   **Patient Position:** Supine.
*   **Diagnostic Criteria for DVT:**
    *   **Loss of Compressibility:** The vein does not collapse under probe pressure (Most reliable sign).
    *   **Direct Visualization:** Thrombus may be seen as echogenic material within the lumen.
    *   **Loss of Phasicity:** Normal venous flow varies with respiration; this is lost in DVT.
    *   **Absence of Flow Augmentation:** No increase in flow when the calf is squeezed.

---

### Arterial Doppler Assessment

Used to assess Peripheral Arterial Disease (PAD) and ischemia.

*   **Waveform Analysis:**
    *   **Triphasic:** Normal arterial flow. Consists of:
        1.  Rapid systolic forward flow.
        2.  Transient early diastolic flow reversal.
        3.  Slow late diastolic forward flow.
    *   **Biphasic:** Loss of diastolic components; indicates mild to moderate stenosis/disease.
    *   **Monophasic:** Low velocity, continuous forward flow, "dampened" signal. Indicates severe disease or flow distal to a significant stenosis/occlusion.
    *   **Absent:** No flow signal (Occlusion).

*   **Clinical Applications:**
    *   **Ankle Brachial Pressure Index (ABPI):** Hand-held Doppler is used to detect systolic pressures in the brachial, dorsalis pedis, and posterior tibial arteries.
    *   **Localization of Stenosis:** Detecting increased velocity (jet) at the site of narrowing and turbulence (spectral broadening) distally.
    *   **Graft Surveillance:** Monitoring patency of bypass grafts.

---

### Advanced and Intraoperative Uses

#### 1. Endovenous Interventions
Doppler is mandatory for guiding minimally invasive treatments like **Endovenous Laser Ablation (EVLA)** or **Radiofrequency Ablation (RFA)**.
*   **Guidance:** Used for percutaneous cannulation of the vein (usually GSV or SSV).
*   **Positioning:** Confirms the catheter tip position (e.g., 2 cm distal to the SFJ) to prevent deep vein thrombosis.
*   **Tumescent Anesthesia:** visualizes the injection of anesthetic fluid around the vein (halo appearance) to protect surrounding structures.

#### 2. B-Flow Imaging
*   Digitally coded free flow ultrasound.
*   Allows simultaneous visualization of flowing blood (without color overlay) and stationary structures.
*   Useful for visualizing valve leaflet mechanisms and complex hemodynamics.

#### 3. Intraoperative Doppler
*   Used to assess the patency of anastomoses or repair during vascular reconstruction.
*   Used in Varicose Vein surgery to ensure stripping of the correct vessel.

---

### Summary of Diagnostic Findings

| Condition | Doppler/Duplex Finding |
| :--- | :--- |
| **Normal Vein** | Compressible, Uniphasic flow, Augments with squeeze |
| **Deep Vein Thrombosis** | **Non-compressible**, No flow/filling defect, No augmentation |
| **Venous Incompetence** | **Biphasic flow**, Retrograde flow >0.5s (Reflux) |
| **Normal Artery** | **Triphasic** high-resistance waveform |
| **Arterial Stenosis** | Increased peak systolic velocity (PSV), Spectral broadening |
| **Arterial Occlusion** | No flow signal, Monophasic "tardus parvus" flow distally |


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
