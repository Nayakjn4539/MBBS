---
status: pending
tags: []
subject: Anesthesia
topic: Operating Room Environment
up: 54
---

# Electrical Safety and MicroshockMacroshock Protection

# Electrical Safety in the Operating Room

Operating room (OR) electrical safety is paramount due to the unique combination of powerful electronic medical equipment, conductive fluids (like blood and saline), and invasive procedures that bypass the skin's natural electrical resistance. Understanding how electrical current interacts with the body and the protective systems built into the OR is essential for preventing catastrophic injuries.

## The Physiology of Electrical Shock: Macroshock vs. Microshock

To understand electrical hazards, you must differentiate between current applied to the surface of the body and current applied directly to the heart. The physiologic effect of electrical current depends on its location, duration, frequency, and current density.

### Macroshock
*   **Definition:** A large amount of electrical current applied to the intact skin or surface of the body. 
*   **Mechanism:** The high resistance of dry, intact skin protects the internal organs from small currents. However, if a large enough current passes through the body, it can reach the heart and disrupt its electrical activity.
*   **Thresholds:** The threshold for inducing ventricular fibrillation via macroshock is **100 milliamperes (mA)**.

### Microshock
*   **Definition:** A very small amount of electrical current applied *directly* to the myocardium.
*   **Mechanism:** Bypassing the skin's high resistance provides a direct, highly conductive pathway to the heart. This can occur via cardiac pacing wires, central venous pressure (CVP) catheters, pulmonary artery catheters, and even columns of blood or normal saline in monitoring lines. 
*   **Thresholds:** Because the current is delivered directly to the vulnerable tissue, the threshold for ventricular fibrillation drops drastically to **100 microamperes (µA)**. 
*   **Safety Standard:** The maximum allowed leakage current in OR equipment is strictly regulated to **10 µA** (well below the fatal threshold).

**Mnemonic for Fibrillation Thresholds: The Rule of 100s**
*   **MACRO**shock is for the **MA**sses: 100 **mA** (milliamperes)
*   **MICRO**shock is for the **MYOCARDIUM**: 100 **µA** (microamperes)
*   *Note: 1 mA = 1000 µA.*

## The OR Power Supply: Isolation Transformers

Most patient electrocutions in a standard environment happen because the person touches a live wire while grounded (e.g., standing on the earth). The current flows from the live wire, through the body, and back to the ground, completing the circuit. Complete patient isolation is impossible during surgery, so the OR power supply itself is isolated from the ground.

*   **The Isolation Transformer:** Unlike your household utility power (which is grounded), the secondary wiring of an OR isolation transformer is *ungrounded*. 
*   **How it Protects:** It provides two live, ungrounded voltage lines to the OR equipment. If a grounded patient accidentally touches *one* of these live wires, **no shock occurs** because there is no completed circuit back to the secondary coil of the transformer. 
*   **The "Two-Fault" Rule:** In an isolated system, it takes *two* concurrent electrical faults to deliver a shock. A single fault merely converts the ungrounded system into a grounded system without harming the patient.

## The Line Isolation Monitor (LIM)

Because a single fault silently removes the protection of the isolated power system, we need a device to warn us when this happens. This is the job of the Line Isolation Monitor (LIM).

*   **Function:** The LIM continuously monitors the integrity of the isolated power system. It measures the potential for current flow from the isolated power supply to the ground and predicts how much current *could* flow if a second short circuit were to develop.
*   **Alarm Threshold:** The LIM alarm is typically triggered when the predicted hazard current exceeds **2 mA to 5 mA**.
*   **Crucial Concept - The LIM Alarms, but DOES NOT cut power:** The alarm visually and audibly warns the team that the system has partially reverted to a grounded system. Unlike a household Ground-Fault Circuit Interrupter (GFCI), it does *not* interrupt power. Why? Because shutting off a life-sustaining cardiopulmonary bypass machine or mechanical ventilator mid-surgery is far more hazardous than the risk of an electrical shock.
*   **Troubleshooting a LIM Alarm:** The LIM alarms when the *sum* of leakage current exceeds the threshold. Therefore, the **last piece of equipment plugged in** is usually the defective one. Unplug it to see if the alarm stops. If that piece of equipment is life-sustaining, keep it running and unplug non-essential equipment to bring the total leakage current below the threshold.

## Surgical Diathermy (Electrosurgery / Electrocautery)

Electrosurgical units (ESUs) cut tissue and coagulate bleeders by generating high-density electrical currents.

*   **High Frequency is Key:** Standard line power operates at 50 to 60 Hz, which easily triggers ventricular fibrillation. ESUs utilize ultrahigh electrical frequencies of **0.1 to 3 MHz (100,000 to 3,000,000 Hz)**. At these ultrahigh frequencies, the current does not induce ventricular fibrillation.
*   **The Dispersal Pad (Return Electrode):** Current passes from the small active electrode (the Bovie tip) through the patient, and exits via a large dispersal pad. 
*   **Prevention of ESU Burns:** The exit pad must have a very large surface area to ensure *low current density* as the current leaves the body. If the pad is disconnected, lacks conductive gel, or has poor contact, the current will seek an alternative path to exit (e.g., through ECG pads or metal operating table parts). Because these alternative exit points have a small surface area, the high current density will cause severe severe thermal burns.

## Cardiac Implantable Electronic Devices (CIEDs) & Electromagnetic Interference (EMI)

Patients with CIEDs—such as pacemakers or implantable cardioverter-defibrillators (ICDs)—require meticulous electrical safety management, as ESUs are the most common source of electromagnetic interference (EMI).

*   **The Danger of EMI:** The CIED may sense the electrical artifact from the ESU and misinterpret it. 
    *   *In Pacemakers:* EMI can be misinterpreted as spontaneous cardiac activity, causing the pacemaker to inappropriately *inhibit* pacing (oversensing), leading to severe bradycardia or asystole in a pacemaker-dependent patient.
    *   *In ICDs:* EMI can be misinterpreted as ventricular fibrillation, triggering the device to deliver an inappropriate and dangerous defibrillation shock to the patient.
*   **Management Strategies:**
    *   **Bipolar vs. Monopolar:** Use bipolar cautery whenever possible. If monopolar must be used, limit it to short bursts and place the return pad as far from the CIED as possible to prevent current from crossing the device.
    *   **Magnets and Reprogramming:** 
        *   Placing a magnet over a pacemaker typically converts it to an asynchronous mode (e.g., pacing at a fixed rate, ignoring EMI).
        *   Placing a magnet over an ICD typically suspends its antitachyarrhythmia (shock) functions, but *does not* necessarily make it pace asynchronously.
        *   *Rule of Thumb:* Always interrogate the device preoperatively and postoperatively. If the surgery is above the umbilicus, EMI is highly likely, and formal reprogramming by cardiology is usually required.

## Summary Tables for Quick Review

| Electrical Concept | Fibrillation Threshold | Significance in Anesthesia |
|---|---|---|
| **Macroshock** | 100 mA | Current applied to intact skin. Skin resistance protects organs. |
| **Microshock** | 100 µA | Current delivered directly to the heart (via CVP/Pacing wires). <br> • *Max allowed OR equipment leakage:* 10 µA. |

<br>

| Equipment/System | Function / Mechanism | Critical Safety Point |
|---|---|---|
| **Isolation Transformer** | Ungrounds the OR power supply. | Prevents shock if a patient touches a single live wire. Requires TWO faults to cause a shock. |
| **Line Isolation Monitor (LIM)** | Measures potential current flow to the ground. | Alarms at 2-5 mA to warn of a single fault. <br> • *DOES NOT shut off power!* |
| **Electrosurgical Unit (ESU)** | Uses 0.1 - 3 MHz frequency to cut/coagulate without causing VFib. | Ensure proper placement of the dispersal pad. Poor contact leads to exit-site thermal burns. |
| **CIEDs (Pacemakers/ICDs)** | Devices susceptible to Electromagnetic Interference (EMI) from the ESU. | EMI causes pacemakers to inhibit (bradycardia) and ICDs to shock. Use a magnet or reprogram pre-op. |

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
