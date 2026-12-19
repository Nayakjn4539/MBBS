---
status: pending
tags: []
subject: Surgery
topic: Basic Principles
up: 14
---

# Electrosurgery and Diathermy

### Principles of Electrosurgery

[[Electrosurgery]] involves the use of high-frequency alternating electrical current to cut tissue or achieve haemostasis. The frequency used is typically between 400 kHz and 3 MHz (Radiofrequency range).
*   **Physiological Basis:** High frequency is used because it does not depolarize nerve and muscle membranes. Frequencies below 100 kHz (like household mains at 50–60 Hz) cause neuromuscular stimulation and electrocution (Faradic effect).
*   **Mechanism:** The current passes through the tissue, creating heat due to tissue resistance (Impedance). The effect on the tissue depends on the temperature generated.

---

### Modalities of Electrosurgery

There are two primary methods of delivering current: Monopolar Diathermy and Bipolar Diathermy.

#### 1. Monopolar Diathermy
*   **Circuit:** Current flows from the generator $\rightarrow$ Active electrode (handheld pencil) $\rightarrow$ Patient's body $\rightarrow$ Patient return electrode (grounding pad/plate) $\rightarrow$ Generator.
*   **Active Electrode:** Small surface area; high current density; generates intense heat for cutting or coagulation.
*   **Return Electrode:** Large surface area; low current density; disperses current safely to prevent burns at the exit site.
*   **Uses:** General dissection, large tissue volumes, cutting through muscle or fascia.

> [!warning] Diagram Alert
> schematic showing the circuit of monopolar diathermy including generator, active electrode, patient, and return plate

#### 2. Bipolar Diathermy
*   **Circuit:** Current flows from the generator $\rightarrow$ down one prong of the forceps $\rightarrow$ through the tissue $\rightarrow$ to the other prong $\rightarrow$ back to the generator.
*   **Characteristics:**
    *   No return plate is required.
    *   The current only passes through the small amount of tissue between the forceps tips.
    *   Operates at lower voltages than monopolar.
*   **Uses:** Microsurgery, neurosurgery, operations on digits (to avoid channeling), and patients with Pacemakers.

| Feature | Monopolar Diathermy | Bipolar Diathermy |
| :--- | :--- | :--- |
| **Current Path** | Through patient to return plate | Only between instrument tips |
| **Return Plate** | **Required** | Not required |
| **Voltage** | Higher | Lower |
| **Tissue Damage** | Potential for collateral thermal spread | Minimal lateral spread |
| **Safety** | Higher risk (burns, coupling) | Safer (localised effect) |
| **Efficiency** | High (fast cutting/coagulation) | Slower (mainly coagulation) |
| **Fluid Environment**| Can be used in "wet" fields | Effective in wet fields |

---

### Waveforms and Tissue Effects

The effect on tissue is determined by the waveform of the current.

#### 1. Cutting Current
*   **Waveform:** Continuous, low voltage, high frequency sine wave.
*   **Mechanism:** Rapid heating ($>100^\circ$C) causes intracellular water to boil and turn into steam. The massive expansion explodes the cell.
*   **Effect:** Clean incision with minimal lateral thermal damage.

#### 2. Coagulation Current
*   **Waveform:** Interrupted (pulsed), high voltage, damped wave.
*   **Mechanism:** Slower heating ($<100^\circ$C) causes cellular dehydration and protein denaturation.
*   **Effect:** Formation of a coagulum (eschar) and sealing of blood vessels.
*   **Fulguration:** Non-contact coagulation where sparks spray to the tissue (used for superficial bleeding or large surface areas).

#### 3. Blended Current
*   **Waveform:** A modification of the duty cycle (mix of cutting and coagulation).
*   **Effect:** Cuts tissue but provides some simultaneous haemostasis.

> **Mnemonic:** **C**utting is **C**ontinuous. **C**oagulation is **C**eased (interrupted).

---

### Advanced Energy Sources

#### Ultrasonic Dissection (e.g., Harmonic Scalpel)
*   **Mechanism:** Uses a piezoelectric crystal to convert electrical energy into mechanical vibration.
*   **Frequency:** Oscillates at 20,000–55,000 Hz.
*   **Action:**
    1.  **Cutting:** by mechanical sawing effect.
    2.  **Coagulation:** by protein denaturation (friction heat) forming a sticky coagulum.
*   **Advantages:**
    *   No electrical current passes through the patient (safe for pacemakers).
    *   Less lateral thermal spread compared to monopolar diathermy.
    *   Less smoke production.

#### Vessel Sealing Devices (e.g., LigaSure)
*   Uses high-current, low-voltage bipolar energy combined with mechanical pressure.
*   Denatures collagen and elastin in vessel walls to create a permanent seal.
*   Can seal vessels up to 7mm in diameter.

---

### Hazards and Safety in Electrosurgery

Adherence to safety protocols is vital to prevent iatrogenic injury.

#### 1. Diathermy Burns
*   **Return Electrode Failure:** If the return pad is detached or has poor contact, the current density increases, causing a burn at the pad site. Modern machines have REM (Return Electrode Monitoring) to prevent this.
*   **Jewelry:** Current may preferentially pass through metal rings or piercings, causing burns. All metal jewelry should be removed or taped.
*   **Pooling of Solutions:** Alcohol-based skin prep must be fully dry. Pooling in the umbilicus or skin folds can ignite or cause chemical/thermal burns.

#### 2. Surgical Fires
*   **Fire Triad:** Oxidizer (Oxygen) + Ignition Source (Diathermy) + Fuel (Alcohol prep, drapes, intestinal gas).
*   **Risk:** Bowel gas (methane/hydrogen) can explode if the colon is opened with diathermy.

#### 3. Implanted Cardiac Devices
*   **Pacemakers/ICDs:** Electrosurgery can inhibit the pacemaker (sensing the current as intrinsic cardiac activity) or damage the device.
*   **Precaution:** Use **Bipolar** diathermy whenever possible. If Monopolar is necessary, place the return pad so the current path does not cross the heart/device. Keep short bursts.

#### 4. Laparoscopic Complications
*   **Capacitive Coupling:** Current is induced in a conductor (e.g., laparoscope) through intact insulation.
*   **Direct Coupling:** Active electrode touches another metal instrument (e.g., laparoscope), transferring energy to bowel or vessels outside the visual field.
*   **Insulation Failure:** Breaks in the insulation of the hook/grasper can cause burns to adjacent bowel.

### Summary of Safe Practice
*   **Check Settings:** Always confirm settings before starting. Use the lowest effective setting.
*   **Positioning:** Place return electrode on a well-vascularized muscle mass, away from implants, scars, or hairy areas.
*   **Usage:** Use intermittent short bursts. Do not activate the electrode unless it is in contact with tissue (except for fulguration).
*   **Instrument Care:** Keep tips clean of char (carbon) to maintain effectiveness.
*   **Alternative:** Use bipolar or advanced vessel-sealing devices for high-risk patients.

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
