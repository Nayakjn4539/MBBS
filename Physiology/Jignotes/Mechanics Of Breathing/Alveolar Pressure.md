---
status: pending
tags: []
subject: Physiology
topic: Mechanics Of Breathing
up: 532
---

# Alveolar Pressure

### Alveolar Pressure (Intrapulmonary Pressure)

Alveolar pressure ($P_A$), also referred to as intrapulmonary pressure, is the pressure of the air inside the [[alveoli]] of the [[Anantomical development of lungs|lungs]]. It is a critical determinant of airflow into and out of the respiratory tract during the cardiac cycle and respiratory cycle. 

By convention, in respiratory physiology, pressures within the lungs and chest wall are measured relative to atmospheric pressure ($P_{atm}$), which is assigned a baseline reference value of 0 cm Hâ‚‚O.

#### Basic Principles and Boyle's Law
The flow of air in the [[Examination of the Newborn#Respiratory System|respiratory system]] is strictly governed by pressure gradients: air flows from an area of higher pressure to an area of lower pressure. 
* According to Boyle's Law ($P \propto 1/V$), the pressure of a gas in a closed container is inversely proportional to the volume of the container. 
* Changes in the volume of the thoracic cavity directly alter the volume of the lungs, thereby changing the alveolar pressure to drive airflow.

> [!warning] Diagram Alert
> A graph plotting the changes in alveolar pressure, pleural pressure, and lung volume against time during a single normal respiratory cycle (inspiration and expiration)

---

### Alterations During the Respiratory Cycle

The alveolar pressure fluctuates cyclically above and below atmospheric pressure during normal quiet breathing (eupnea).

#### 1. End-Expiration / Pre-Inspiration (Resting State)
* At the very end of an [[expiration]] and before the next [[inspiration]] begins, there is a momentary pause where no airflow occurs.
* The glottis is open, and the air spaces of the lungs are in direct communication with the external atmosphere.
* **Alveolar Pressure:** 0 cm Hâ‚‚O (Equal to atmospheric pressure).
* The lung volume at this point is the Functional Residual Capacity (FRC).

#### 2. During Inspiration
* Inspiration is an active process initiated by the contraction of the diaphragm and the external intercostal muscles.
* As the thoracic cage expands, the parietal pleura pulls the visceral pleura outward, causing the lungs to inflate.
* The increase in lung volume results in a corresponding drop in alveolar pressure (via Boyle's law).
* **Alveolar Pressure:** Drops to roughly **-1 cm Hâ‚‚O**.
* This negative pressure creates a gradient that draws approximately 500 mL of air (Tidal Volume) into the lungs until the pressure equalizes again.

#### 3. End-Inspiration
* The inspiratory muscles cease contracting, and lung expansion stops.
* Airflow momentarily ceases.
* **Alveolar Pressure:** Returns to **0 cm Hâ‚‚O**.

#### 4. During Expiration
* Normal resting expiration is a passive process dependent on the elastic recoil of the lungs and chest wall.
* Relaxation of the inspiratory muscles causes the thoracic volume to decrease.
* The contracting volume of the lungs compresses the trapped air.
* **Alveolar Pressure:** Rises to roughly **+1 cm Hâ‚‚O**.
* This positive pressure gradient forces air out of the lungs into the atmosphere.

#### Summary Table of Pressure Changes During Quiet Breathing
| Phase of Breathing | Airflow | Transmural/Transpulmonary Flow | Alveolar Pressure ($P_A$) |
| :--- | :--- | :--- | :--- |
| **End of Expiration (FRC)** | None | Stable | 0 cm Hâ‚‚O |
| **Mid-Inspiration** | Inward | Increasing volume | -1 cm Hâ‚‚O |
| **End of Inspiration** | None | Stable | 0 cm Hâ‚‚O |
| **Mid-Expiration** | Outward | Decreasing volume | +1 cm Hâ‚‚O |

*Note: In normal quiet breathing, a pressure gradient of just 1 cm Hâ‚‚O is sufficient to move normal tidal volume due to the low [[airway resistance]] of the healthy [[tracheobronchial tree]].*

---

### Interaction with Other Pulmonary Pressures

Understanding alveolar pressure is essential when calculating other critical physiological pressures:

1. **Transpulmonary Pressure ($P_L$)** 
   * **Formula:** $P_L$ = Alveolar pressure ($P_A$) - Pleural pressure ($P_{pl}$).
   * **Significance:** It is the distending pressure that keeps the lungs inflated. Since pleural pressure is normally negative (e.g., -5 cm Hâ‚‚O at rest), $P_L$ is positive (0 - (-5) = +5 cm Hâ‚‚O). To increase lung volume, a positive transpulmonary pressure is required.
2. **Transairway Pressure ($P_{ta}$)**
   * **Formula:** $P_{ta}$ = Airway pressure - Pleural pressure.
   * **Significance:** Important for determining airway patency and defining the Equal Pressure Point during forced expiration.

---

### Applied Physiology & Clinical Significance

#### 1. Forced Expiration and Dynamic Airway Compression
During a forced expiratory maneuver, the abdominal muscles and internal intercostal muscles contract forcefully, creating a highly positive pleural pressure (e.g., +20 to +30 cm Hâ‚‚O). 
* This pushes the alveolar pressure extremely high (e.g., +35 cm Hâ‚‚O).
* As air travels up the airways, pressure dissipates due to airway resistance. 
* The point where intraluminal airway pressure equals the external pleural pressure is the **Equal Pressure Point (EPP)**.
* Downstream (toward the mouth) of the EPP, the airway pressure drops below the surrounding pleural pressure, resulting in dynamic airway compression and limiting the maximal expiratory flow rate. 
* In Chronic Obstructive Pulmonary Disease (COPD), loss of elastic recoil and higher airway resistance moves the EPP closer to the smaller, cartilage-less alveoli, causing premature airway closure and air trapping.

#### 2. [[Valsalva Maneuver]]
When an individual takes a deep breath and forcibly exhales against a closed glottis, alveolar pressure can spike drastically to +50 up to +100 cm Hâ‚‚O. This drastically increases intrathoracic pressure, temporarily impeding [[venous return]] and altering [[cardiac output]] and arterial blood pressure.

#### 3. MÃ¼ller's Maneuver
Attempting to inhale forcefully against a closed glottis creates profoundly negative alveolar pressures (down to -80 cm Hâ‚‚O), strongly pulling blood into the intrathoracic compartment.

#### 4. [[Positive Pressure Ventilation]]
During mechanical ventilation or [[artificial respiration]], the physiological pressure gradients are reversed. Instead of the diaphragm dropping to create negative alveolar pressure, a machine pushes air directly into the [[trachea]], creating a highly positive alveolar pressure to physically inflate the lungs.

> **Mnemonic:**
> To remember the normal quiet breathing pressure shifts, think **"IN-to the Negatives, OUT to the Positives"**:
> * **IN**spiration = $P_A$ drops **IN**to the negatives (-1).
> * **OUT** (Expiration) = $P_A$ pushes **OUT** to the positives (+1).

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
