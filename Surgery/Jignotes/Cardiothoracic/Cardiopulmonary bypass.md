---
status: pending
tags: []
subject: Surgery
topic: Cardiothoracic
up: 204
---


# Cardiopulmonary Bypass (CPB)

Cardiopulmonary bypass (CPB), often referred to as the "heart-lung machine," is a technique that temporarily takes over the function of the heart and lungs during surgery, maintaining the circulation of blood and the oxygen content of the body. This allows the surgeon to perform procedures on a **bloodless, motionless heart**.

### Principles of CPB
The core function involves diverting venous blood away from the heart, oxygenating it, removing carbon dioxide, and pumping it back into the arterial system.

> [!warning] Diagram Alert
> Schematic of a Cardiopulmonary Bypass Circuit. Show venous blood draining from the right atrium to a reservoir, passing through a pump, then an oxygenator/heat exchanger, and returning as arterial blood to the ascending aorta.

### The CPB Circuit Components
The circuit is a closed loop system requiring specific components to replace organ functions:

| Component | Function |
| :--- | :--- |
| **Venous Cannula** | Drains deoxygenated blood from the Right Atrium or Venae Cavae. |
| **Reservoir** | Collects venous blood and cardiotomy suction blood; allows air bubbles to escape. |
| **Pump** | Acts as the heart. Usually a **roller pump** or **centrifugal pump**. Delivers non-pulsatile flow. |
| **Oxygenator** | Acts as the lung. Membrane oxygenators allow gas exchange (O2 in, CO2 out). |
| **Heat Exchanger** | Controls body temperature (cools for organ protection, re-warms for weaning). |
| **Arterial Cannula** | Returns oxygenated blood to the patient, typically into the Ascending Aorta. |

---

### Initiating Cardiopulmonary Bypass

#### 1. Preparation and Anticoagulation
*   **Systemic Heparinization:** Essential to prevent massive thrombosis within the circuit.
    *   **Dose:** Typically 300–400 IU/kg.
    *   **Monitoring:** Activated Clotting Time (ACT) must be > 400–480 seconds before cannulation.
    *   **Reversal:** Protamine Sulfate is used to reverse heparin after coming off bypass.

#### 2. Arterial Cannulation
This is the outflow from the machine to the patient.
*   **Standard Site:** Ascending Aorta (distal to the planned cross-clamp site).
    *   **Technique:** Two purse-string sutures are placed. The aorta is checked for calcification (epiaortic scan or palpation) to avoid embolic stroke.
*   **Alternative Sites:**
    *   **Axillary Artery:** Gaining popularity. Provides **antegrade flow** (physiologic). Reduces risk of mobilizing atherosclerotic plaque compared to femoral. Useful in aortic dissection or extensive aortic calcification ("porcelain aorta").
    *   **Femoral Artery:** Used when the chest is not open or aorta is unapproachable. Disadvantage: **Retrograde flow** (from descending aorta up to the brain) increases risk of embolizing calcified plaques.

#### 3. Venous Cannulation
This is the inflow to the machine.
*   **Two-stage Cannula:** Single tube inserted into the right atrium; tip sits in IVC, basket sits in RA. Used for CABG or aortic valve surgery.
*   **Bicaval Cannulation:** Separate cannulas in Superior Vena Cava and Inferior Vena Cava. Essential if the right heart needs to be opened (e.g., ASD repair, Mitral valve surgery).

#### 4. Cross-Clamping and Arrest
Once flow is established:
*   **Aortic Cross-Clamp:** Applied across the ascending aorta between the arterial cannula and the heart. This isolates the heart from the systemic circulation.
*   **Cardioplegia:** The heart is arrested in **diastole** to reduce metabolic demand.

---

### Myocardial Protection: Cardioplegia
The goal is to protect the myocardium from ischemia while the aorta is clamped and no blood is flowing through the coronary arteries.

*   **Mechanism:** High concentration of **Potassium** causes electromechanical arrest (diastolic arrest).
*   **Temperature:** Solution is usually ice-cold (4°C) to induce hypothermia (myocardial temperature ~15°C), significantly lowering metabolic rate.
*   **Routes of Delivery:**
    1.  **Antegrade:** Into the aortic root (proximal to cross-clamp); flows down coronary arteries.
    2.  **Retrograde:** Into the Coronary Sinus; flows backwards through veins to capillaries. Useful if aortic valve is incompetent or coronaries are severely stenosed.
    3.  **Direct Ostial:** Directly into coronary ostia (if the aorta is opened).

---

### Physiological Management on Bypass
*   **Hypothermia:**
    *   **Mild/Moderate (28–32°C):** Routine cases.
    *   **Deep Hypothermic Circulatory Arrest (DHCA) (18°C):** Used for complex aortic arch surgery. Circulation is completely stopped to allow repair of the arch without brain damage.
*   **Hemodilution:** The circuit is primed with crystalloid fluids, causing a dilutional drop in hematocrit. This decreases blood viscosity, improving microvascular flow during hypothermia.
*   **Perfusion Pressure:** Mean Arterial Pressure (MAP) is maintained (usually 50–70 mmHg) by manipulating flow and vascular resistance.

---

### Complications of CPB
The contact of blood with foreign surfaces triggers a massive Systemic Inflammatory Response Syndrome (SIRS).

**Mnemonic: "PUMP" Problems**

*   **P - Pulmonary Injury:** "Pump lung" (ARDS-like syndrome), atelectasis, pleural effusion.
*   **U - Urological/Renal:** Acute Kidney Injury (AKI) due to hypoperfusion, non-pulsatile flow, and microemboli.
*   **M - Mental/Neurological:**
    *   **Stroke:** Embolic (air or calcium plaque).
    *   **Neurocognitive dysfunction:** "Pump head" (subtle memory loss, confusion).
*   **P - Platelet/Plasma (Coagulopathy):**
    *   Platelet dysfunction and consumption.
    *   Fibrinolysis.
    *   Heparin rebound.
    *   Hemolysis (destruction of RBCs by roller pumps).

**Other Complications:**
*   **Air Embolism:** Catastrophic; air enters the arterial line.
*   **Gastrointestinal:** Mesenteric ischemia (rare but high mortality), pancreatitis.
*   **Postcardiotomy Syndrome:** Fever, pericarditis, and pleuritis (similar to Dressler's Syndrome).

---

### Weaning from Bypass
1.  **Rewarming:** Patient is rewarmed to 37°C.
2.  **De-airing:** Air is removed from the heart chambers.
3.  **Cross-clamp removal:** Heart is reperfused. Spontaneous rhythm may return, or DC cardioversion is used (for VF).
4.  **Ventilation:** Lungs are re-expanded and ventilation resumes.
5.  **Separation:** Venous return to the machine is restricted, allowing the heart to fill and eject.
6.  **Protamine:** Administered to reverse heparin.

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
