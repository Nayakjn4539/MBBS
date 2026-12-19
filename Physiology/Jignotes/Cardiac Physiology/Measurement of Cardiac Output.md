---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 206
---

# Measurement of Cardiac Output

[[Cardiac output]] (CO) is defined as the volume of blood ejected by each ventricle per minute. It is a critical parameter for evaluating cardiac function and adequate tissue perfusion. The normal value in an average adult at rest is approximately **5 to 6 L/min**. 

Mathematically: 
**CO = Stroke volume (SV) Ã— Heart rate (HR)**

Methods for measuring cardiac output are broadly classified into **direct methods** (primarily used in animal studies or invasive surgeries) and **indirect methods** (used clinically in humans).

---

### 1. The Fick Method (Direct Fick Method)
Based on the [[Fick principle]] developed by Adolph Eugen Fick, this is considered the gold standard for measuring cardiac output. 

*   **Principle:** The amount of a given substance taken up by an organ (or the whole body) per unit of time is equal to the arteriovenous concentration difference of that substance multiplied by the blood flow to that organ.
*   **Application for CO:** Uses oxygen as the reference substance. To calculate the blood flow through the lungs (which equals the cardiac output), one must measure the total oxygen consumption of the body and the difference in oxygen concentration between arterial and mixed venous blood.
*   **Measurements Required:**
    1.  **Oxygen consumption ($O_2$ consumption):** Measured over a given period using a spirometer or Douglas bag.
    2.  **Arterial oxygen content ($[O_2]_a$):** Obtained via a sample from any peripheral artery.
    3.  **Mixed venous oxygen content ($[O_2]_v$):** Must be obtained from the pulmonary artery or right ventricle using a cardiac catheter (since venous blood from different body parts has varying $O_2$ levels until it mixes in the right heart).
*   **Formula:**
    $$Cardiac Output = \frac{O_2 \text{ consumption (mL/min)}}{[O_2]_a - [O_2]_v \text{ (mL/L blood)}}$$
*   **Example:** If $O_2$ consumption is 250 mL/min, arterial $O_2$ content is 190 mL/L, and mixed venous $O_2$ content is 140 mL/L, the CO is $250 / (190 - 140) = 5 L/min$.

> [!warning] Diagram Alert
> schematic of the fick principle showing oxygen uptake in lungs and measurement points for arterial and venous oxygen

---

### 2. Indicator Dilution Method (Dye Dilution)
This technique estimates cardiac output by analyzing the dispersion of an injected dye as it passes through the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]].

*   **Procedure:** A known amount of an indicator dye (e.g., Cardiogreen dye, Evans blue, or a radioactive isotope) is injected rapidly into a large systemic vein or the right atrium.
*   **Measurement:** Serial blood samples are drawn from a peripheral artery to determine the continuous concentration of the dye. 
*   **Analysis:** A time-concentration curve is plotted. Because blood recirculates, the curve will show a second peak. To find the concentration for a single pass through the heart, the initial downslope is mathematically extrapolated to zero to eliminate the recirculation effect.
*   **Formula:**
    $$Cardiac Output = \frac{\text{Amount of dye injected (mg)}}{\text{Average dye concentration (mg/mL)} \times \text{Duration of curve (sec)}} \times 60$$

> [!warning] Diagram Alert
> extrapolated dye concentration curve used to calculate cardiac output by the dilution method

---

### 3. Thermodilution Method
A highly popular clinical variation of the indicator dilution method, frequently used in intensive care units.

*   **Procedure:** A known volume of cold saline (the indicator) is injected into the right atrium via the proximal port of a Swan-Ganz catheter (a specialized pulmonary artery catheter).
*   **Measurement:** A thermistor at the tip of the catheter in the pulmonary artery continuously measures the changes in blood temperature.
*   **Advantages:** 
    *   The "indicator" (saline) is completely harmless and inexpensive.
    *   Tests can be repeated rapidly.
    *   No recirculation artifact occurs because the temperature change dissipates completely in the extensive pulmonary capillary bed.

---

### 4. Echocardiography (Doppler)
This is the most common non-invasive method for estimating cardiac output in clinical settings.

*   **Principle:** Uses ultrasonic waves emitted from a transducer to detect the reflection from various parts of the heart.
*   **Application:** Combined with the Doppler technique, it measures the velocity of blood flowing from the left ventricle into the ascending aorta. 
*   **Calculation:** By measuring the cross-sectional area of the aorta (also via ultrasound) and the blood velocity, the stroke volume can be determined. Multiplying stroke volume by heart rate yields the cardiac output.
*   **Other Uses:** Detects valvular lesions, measures ejection fraction, and assesses chamber size.

---

### 5. Electromagnetic Flowmeter (Direct Method)
Primarily used in experimental models or open-heart surgeries, as it requires direct exposure of a large blood vessel.

*   **Principle:** An electromagnetic flowmeter is placed around a vessel (like the aorta). The probe contains a strong magnet and electrodes.
*   **Mechanism:** Blood acts as an electrical conductor. As blood flows through the magnetic field, an electromotive force (voltage) is generated. This voltage is directly proportional to the velocity of blood flow.

---

### 6. Additional Methods
*   **Impedance cardiography:** A non-invasive method measuring changes in electrical impedance across the chest during the cardiac cycle. (Note: Highly susceptible to motion artifacts and fluid accumulation errors).
*   **Radionuclide angiocardiography / X-ray method:** Uses an intravenous radiopaque dye or radioisotope; serial X-rays or gamma cameras detect heart chamber volume in systole and diastole.
*   **Pulse-pressure method:** Uses algorithms to estimate stroke volume continuously from the contour of the arterial pressure wave (often used with arterial lines in the ICU).

---

### Summary Table of Cardiac Output Measurement Techniques

| Measurement Technique | Invasiveness | Key Principle / Indicator Used | Primary Clinical / Research Utility |
| :--- | :--- | :--- | :--- |
| **Fick Method** | Highly Invasive | Oxygen consumption & A-V $O_2$ difference | Gold standard reference; severe cardiopulmonary testing |
| **Indicator Dilution Method** | Invasive | Cardiogreen dye / Evans blue | Diagnostic cardiac catheterization |
| **Thermodilution Method** | Invasive | Cold saline via Swan-Ganz catheter | Intensive care units (ICU), surgical monitoring |
| **Echocardiography** | Non-invasive | Ultrasound waves & Doppler technique | Routine clinical assessment, bedside monitoring |
| **Electromagnetic Flowmeter** | Direct/Surgical | Magnetic field generating electromotive force | Experimental animal physiology, open-heart surgery |

---

**Mnemonic to remember the major clinical methods for calculating Cardiac Output:**
**"FIT E"** (Because measuring CO determines how **FIT** the heart is, **E**xactly!)
*   **F** - **Fick Method**
*   **I** - **Indicator Dilution Method**
*   **T** - **Thermodilution Method**
*   **E** - **Echocardiography**

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
