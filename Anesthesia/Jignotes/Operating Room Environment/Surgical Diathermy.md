---
status: pending
tags: []
subject: Anesthesia
topic: Operating Room Environment
up: 55
---

# Surgical Diathermy

# Surgical Diathermy (Electrocautery) in the Operating Room

## Core Principles and Electrophysiology

Surgical diathermy, commonly referred to as electrocautery or an electrosurgical unit (ESU), is a device used to cut tissue and achieve hemostasis through coagulation. 

*   **Mechanism of Action:** ESUs generate ultrahigh-frequency electrical currents to produce a high current density at the active electrode (cautery tip). 
*   **Why it Doesn't Cause Ventricular Fibrillation:** Standard electrical line power operates at 50 to 60 Hz, a frequency that can easily induce ventricular fibrillation. To prevent this fatal complication, ESUs utilize ultrahigh electrical frequencies ranging from 0.1 to 3 MHz. These frequencies are too rapid to depolarize myocardial cells, effectively bypassing the heart's vulnerable repolarization period (the T wave).
*   **Power and Interference:** ESUs operate at high power levels (up to 400 W), which can cause inductive coupling with monitor cables, leading to significant electrical interference with electrocardiograms (ECGs) and other monitoring equipment.

## Monopolar vs. Bipolar Diathermy

Understanding the circuit pathway is critical for safe application and complication prevention.

| Feature | Monopolar Diathermy | Bipolar Diathermy |
| :--- | :--- | :--- |
| **Circuit Pathway** | Current flows from the ESU $\rightarrow$ active electrode (cautery tip) $\rightarrow$ through the patient's body $\rightarrow$ dispersal pad (return electrode) $\rightarrow$ back to ESU. | Current is confined entirely between the two tips of the surgical forceps. |
| **Tissue Effect** | High current density at the small cautery tip causes intense heat for cutting or coagulating. | Current only passes through the few millimeters of tissue grasped between the forceps. |
| **Return Electrode** | Requires a large surface area dispersal pad to ensure low current density as electricity exits the body, preventing burns. | Eliminates the need for a return electrode/dispersal pad. |
| **Interference Risk** | High risk of electromagnetic interference (EMI) with implanted cardiac devices and monitors. | Significantly lower risk of EMI and stray currents. |
| **Use Case** | Broad surgical dissection and rapid hemostasis over larger areas. | Delicate surgeries, neurosurgery, ophthalmic surgery, and patients with pacemakers/ICDs. |

## Major Complications & Risks

### 1. Alternate Site Burns
If the dispersal pad malfunctions due to disconnection, inadequate patient contact, or insufficient conductive gel, the electrical current will actively seek another pathway to exit the body. 
*   **Pathophysiology of the Burn:** Because the ESU current is high frequency, it does not strictly require traditional conductors; capacitances can bridge gaps in the circuit. The current will exit through alternate grounded points, such as ECG pads or metal parts of the operating table.
*   **Result:** Because these alternate exit points typically have a small surface area, the current density becomes extremely high, resulting in severe, deep thermal burns.

### 2. Cardiac Device Interference (Pacemakers and ICDs)
Current flowing through the patient's body can cause severe dysfunction of Cardiac Implantable Electronic Devices (CIEDs). 
*   **Implantable Cardioverter-Defibrillators (ICDs):** The ICD may misinterpret the high-frequency cautery artifact as ventricular fibrillation, triggering an inappropriate and dangerous defibrillation shock to the patient.
*   **Pacemakers:** Cautery artifacts can inhibit pacemaker function, cause the device to permanently reset to a backup mode, or trigger a rate-responsive sensor to inappropriately increase the pacing rate. 

### 3. Operating Room Fires
Electrocautery is a primary ignition source in the operating room, responsible for approximately 68% of surgical fires. 
*   **The Fire Triad:** An OR fire requires an ignition source (ESU), fuel (surgical drapes, endotracheal tubes, alcohol-based skin preps, gauze), and an oxidizer (oxygen, nitrous oxide).
*   **High-Risk Scenarios:** Procedures involving the head, neck, and airway are at the highest risk, especially when open delivery of supplemental oxygen (e.g., via nasal cannula) creates an oxygen-enriched environment directly over the surgical field.

## Best Practices & Safety Protocols

### Dispersal Pad (Return Electrode) Placement
Proper placement of the grounding pad is the anesthesia provider's and perioperative nurse's primary defense against alternate site burns. Remember the mnemonic **SAFE PAD**:

*   **S** - **Shave** excessive hair at the application site to ensure complete adhesive contact.
*   **A** - **Avoid** bony prominences and scar tissue, as these have high impedance and poor conductivity.
*   **F** - **Fleshy** areas: Apply over a large, well-vascularized muscle mass (e.g., gluteus or thigh).
*   **E** - **ECG** pads should be placed as far away from the surgical field and the ESU pathway as possible.
*   **P** - **Proximal** to the surgical site: Place the pad as close to the surgical field as practical to minimize the distance the current must travel through the body.
*   **A** - **Away** from implanted cardiac devices. Ensure the current vector does not cross the heart or the generator.
*   **D** - **Don't** place over metal prostheses, and absolutely never reuse a disposable pad.

### Managing CIEDs (Pacemakers & ICDs)
*   Always prefer **bipolar electrocautery** whenever possible in these patients.
*   If monopolar cautery is unavoidable, ensure the grounding pad is placed far from the generator to direct the current away from the device. Keep electrocautery bursts as short as possible.
*   **Pacemakers:** For surgeries above the umbilicus (where EMI is highly likely), program the pacemaker to an asynchronous mode (or apply a magnet) to prevent inappropriate inhibition of pacing.
*   **ICDs:** The antitachycardia/defibrillation function *must* be suspended preoperatively (via reprogramming or magnet application) to prevent inappropriate shocks. Always place external defibrillator pads on the patient and have a defibrillator immediately available.
*   **Postoperative Care:** Interrogate the CIED immediately after the procedure to ensure therapeutic functions are restored and no reprogramming occurred due to EMI.

### Fire Prevention
*   **Minimize Oxidizers:** Do not reflexively use high-concentration oxygen (>30%) during head and neck MAC cases. Use air or the lowest tolerated FiO2 if cautery is being used near the face.
*   **Manage Fuels:** Ensure all alcohol-based skin preparations are completely dry and avoid pooling before the surgeon uses the ESU. Moisten sponges and gauze with sterile water or saline when working in close proximity to the active electrode.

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
