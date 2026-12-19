---
status: pending
tags: []
subject: Anesthesia
topic: Monitoring Under Anesthesia
up: 9
---

# Respiratory Monitoring

<br>
# RESPIRATORY MONITORING IN ANESTHESIA

## PULSE OXIMETRY (SpO2)

Pulse oximetry is a mandatory, non-invasive monitor that provides continuous estimation of arterial hemoglobin oxygen saturation and heart rate. It is invaluable for the rapid diagnosis of hypoxemia in the perioperative setting. 

### Core Principles
Pulse oximetry cleverly combines two physiological principles: **Oximetry** (to measure oxygen saturation) and **Plethysmography** (to isolate only the pulsatile arterial blood flow, ignoring venous blood and tissue). It relies heavily on the **Beer-Lambert Law**, which states that the concentration of a substance can be determined by how much light it absorbs. 

A sensor placed on a perfused vascular bed (finger, earlobe) utilizes two light-emitting diodes (LEDs) and a photodiode detector:
*   **Red Light (660 nm):** Absorbed to a much greater degree by deoxyhemoglobin (reduced hemoglobin). 
*   **Infrared Light (940 nm):** Absorbed to a much greater degree by oxyhemoglobin.

**Memory Mnemonic:** **R**ed light is absorbed by **R**educed hemoglobin!

### Limitations and Diagnostic Artifacts
Because standard pulse oximeters only utilize two wavelengths of light, they calculate a *functional saturation* rather than a *fractional saturation*, making them highly susceptible to dyshemoglobinemias and other artifacts. 

<table>
  <thead>
    <tr>
      <th><b>Condition / Artifact</b></th>
      <th><b>Effect on SpO2 Reading</b></th>
      <th><b>Physiological Explanation</b></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Carbon Monoxide (CO) Poisoning</b></td>
      <td>Falsely <b>High</b></td>
      <td>Carboxyhemoglobin absorbs red light (660 nm) identically to oxyhemoglobin. The oximeter cannot tell them apart, giving a falsely high reading even in severe tissue hypoxia.</td>
    </tr>
    <tr>
      <td><b>Methemoglobinemia</b></td>
      <td>Tends toward <b>85%</b></td>
      <td>Methemoglobin absorbs red and infrared light equally (a 1:1 absorption ratio). On the calibration curve, a 1:1 ratio corresponds to 85%. It falsely lowers high saturations and falsely elevates dangerously low saturations.</td>
    </tr>
    <tr>
      <td><b>Intravenous Dyes</b></td>
      <td>Falsely <b>Low</b></td>
      <td>Dyes like methylene blue and indocyanine green heavily absorb light at these wavelengths, causing transient false desaturation readings.</td>
    </tr>
    <tr>
      <td><b>Poor Peripheral Perfusion</b></td>
      <td><b>Artifact / Unreliable</b></td>
      <td>Hypothermia, profound hypotension, shock, and intense vasoconstriction reduce the pulsatile arterial signal (the plethysmograph component), causing signal loss or optical shunting.</td>
    </tr>
    <tr>
      <td><b>Mainstem Bronchial Intubation</b></td>
      <td><b>Normal / Unchanged</b></td>
      <td>If the patient is breathing high concentrations of oxygen (FiO2 > 0.5), pulse oximetry will often fail to detect bronchial intubation because the well-ventilated lung masks the shunt, keeping overall saturation high.</td>
    </tr>
  </tbody>
</table>

---

## CAPNOGRAPHY (ETCO2)

Capnography is the continuous measurement and graphical display of exhaled carbon dioxide (CO2) against time. It is the absolute surest clinical sign to confirm successful endotracheal intubation and is mandatory during general anesthesia. 

### Types of Capnographs
*   **Sidestream (Diverting):** Continuously suctions a sample of gas from the circuit into the monitor's analyzer. <br> *Drawbacks:* Water precipitation can obstruct the sampling line. In pediatrics with low tidal volumes, high aspiration rates can entrain fresh gas, falsely diluting the ETCO2.
*   **Mainstream (Nondiverting):** The infrared sensor is placed directly in-line at the breathing circuit Y-piece. <br> *Drawbacks:* Adds dead space, the heavy sensor pulls on the endotracheal tube, and radiant heat can cause patient burns.

### The Normal Capnogram Waveform (The "Top Hat")
A normal waveform has four distinct phases:
1.  **Phase I (Inspiratory Baseline):** Represents the initial exhalation of anatomic and apparatus dead space, which contains absolutely zero CO2.
2.  **Phase II (Expiratory Upstroke):** A rapid, steep rise in CO2 as alveolar gas begins to mix with dead space gas.
3.  **Phase III (Alveolar Plateau):** Represents the continuous exhalation of CO2-rich alveolar gas. The absolute highest point at the end of this plateau is the **End-Tidal CO2 (ETCO2)**.
4.  **Phase IV (Inspiratory Downstroke):** A rapid vertical drop to zero as the patient inspires fresh, CO2-free gas.

### Abnormal Waveforms & Clinical Diagnosis

<table>
  <thead>
    <tr>
      <th><b>Waveform Shape</b></th>
      <th><b>Diagnosis</b></th>
      <th><b>Explanation</b></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Shark Fin Pattern</b> <br> (Slanted Phase II & III)</td>
      <td><b>Bronchospasm / COPD / Asthma</b></td>
      <td>Increased airway resistance causes alveoli to empty unevenly and slowly, delaying the rise in CO2 and eliminating the sharp upstroke and flat plateau.</td>
    </tr>
    <tr>
      <td><b>Curare Cleft</b> <br> (Dip in the Plateau)</td>
      <td><b>Spontaneous Respiratory Effort</b></td>
      <td>A dip in Phase III indicates the patient's diaphragm is contracting against the mechanical ventilator, often signifying recovery from non-depolarizing muscle relaxants.</td>
    </tr>
    <tr>
      <td><b>Elevated Baseline</b> <br> (Fails to return to zero)</td>
      <td><b>Rebreathing of CO2</b></td>
      <td>The patient is inhaling CO2. This is classically caused by an exhausted soda lime canister or an incompetent inspiratory/expiratory one-way valve in the breathing circuit.</td>
    </tr>
    <tr>
      <td><b>Sudden Flatline</b> <br> (Zero ETCO2)</td>
      <td><b>Disaster (Disconnect / Arrest)</b></td>
      <td>Sudden disappearance of ETCO2 indicates accidental extubation, esophageal intubation, complete circuit disconnection, or cardiac arrest.</td>
    </tr>
    <tr>
      <td><b>Sudden Drop</b> <br> (Lowered Plateau)</td>
      <td><b>Venous Air Embolism / Massive PE</b></td>
      <td>A sudden drop in ETCO2 without a change in ventilation indicates an abrupt reduction in pulmonary blood flow, massively increasing alveolar dead space.</td>
    </tr>
    <tr>
      <td><b>Step-Ladder Rise</b></td>
      <td><b>Malignant Hyperthermia / Hypoventilation</b></td>
      <td>A progressive, unchecked rise in ETCO2 production is the classic, highly sensitive early indicator of the hypermetabolic state of Malignant Hyperthermia.</td>
    </tr>
  </tbody>
</table>

### The PaCO2 - ETCO2 Gradient
Normally, ETCO2 is 2 to 5 mmHg lower than arterial PaCO2. This gradient exists due to normal alveolar dead space (alveoli that are ventilated but perfectly not perfused). 
*   **Clinical Pearl:** Any pathological condition that causes a severe drop in lung perfusion (such as hemorrhagic shock, cardiac arrest, or air embolism) drastically increases alveolar dead space, dilutes the expired CO2, and widens this gradient. 
*   **CPR Efficacy:** Capnography is the most reliable monitor during CPR because it is immune to motion artifact. An ETCO2 of less than 10-20 mmHg indicates inadequate chest compressions and a failure to generate cardiac output.

---

## INFRARED SPECTROSCOPY (Anesthetic Gas Analysis)

Infrared spectroscopy is the core technology used inside the anesthesia workstation to measure both exhaled carbon dioxide and volatile anesthetic gases (Isoflurane, Sevoflurane, Desflurane, Halothane). 

### Core Principles & Limitations
Similar to pulse oximetry, infrared gas analysis depends on the **Beer-Lambert Law**. Gases with asymmetrical, polyatomic molecular structures absorb specific wavelengths of infrared light. By passing an infrared beam through the gas sample and measuring the amount of light absorbed, the monitor can precisely calculate the concentration of the anesthetic agents.

**The Vital Exception:** 
Infrared spectroscopy **cannot** measure Oxygen (O2) or Nitrogen (N2). Because they are symmetrical, diatomic (non-polar) molecules, they do not absorb infrared light. 
*   To continuously measure the Fraction of Inspired Oxygen (FiO2), the anesthesia machine must use a separate technology, such as a **galvanic fuel cell**, a **polarographic electrode**, or a **paramagnetic analyzer**.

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
