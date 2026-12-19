---
status: pending
tags: []
subject: Anesthesia
topic: Mechanical Ventilation
up: 86
---

# Ventilator Modes

# Mechanical Ventilation: Ventilator Modes

## Fundamental Concepts: The Phase Variables
To truly understand any mode of mechanical ventilation, you must first understand how a ventilator delivers a single breath. Every breath is defined by three core **Phase Variables**:
*   **Trigger (What starts the breath?):** Inspiration begins when a preset parameter is met. The trigger can be **Time** (ventilator initiates breath at a set respiratory rate) or **Patient effort** (ventilator detects a change in pressure or flow from the patient attempting to inhale).
*   **Target / Limit (What is the goal of the breath?):** The variable (Pressure, Volume, or Flow) that the ventilator is set to achieve and maintain during inspiration. It acts as an upper boundary. 
*   **Cycle (What ends the breath?):** The variable (Time, Volume, or Flow) that, once reached, terminates inspiration and opens the expiratory valve to allow passive exhalation.

**Mnemonic to remember Phase Variables:**
**TTC**: **T**rigger (Starts), **T**arget (Maintains), **C**ycle (Ends).

---

## 1. Volume Control Ventilation (VCV)
*Also known as Assist-Control Volume Control (AC-VC) or Continuous Mandatory Ventilation (CMV)*

In VCV, the primary goal is to deliver a guaranteed minute ventilation by delivering a strict, preset volume to the patient. 

*   **Mechanism:** The ventilator delivers a **Preset Tidal Volume (VT)** at a **Preset Respiratory Rate**. 
*   **Trigger:** Time (machine-triggered) or Patient effort (assist-triggered).
*   **Target/Limit:** Volume and Flow.
*   **Cycle:** Volume (inspiration ends when the preset VT is fully delivered). 
*   **Pressure Dynamics:** Because the volume and flow are fixed, the **Airway Pressure is variable** and depends entirely on the patient's airway resistance and lung/chest wall compliance. 
*   **Advantages:** 
    *   Guarantees delivery of a preset tidal volume, minimizing the risk of hypoventilation and hypercapnia.
    *   Provides full ventilatory support, reducing the work of breathing for exhausted patients.
*   **Disadvantages:** 
    *   **High risk of Barotrauma:** If lung compliance drops (e.g., ARDS, pulmonary edema) or airway resistance increases (e.g., bronchospasm, kinked tube), the airway pressure will skyrocket to force the set volume into the lungs.
    *   Patient-ventilator dyssynchrony if the patient desires a larger volume or faster flow rate than what is set. 

## 2. Pressure Control Ventilation (PCV)
*Also known as Assist-Control Pressure Control (AC-PC)*

In PCV, the ventilator's primary goal is to protect the lungs from high pressures by setting a strict ceiling on the airway pressure.

*   **Mechanism:** The ventilator delivers a **Preset Inspiratory Pressure** for a **Preset Inspiratory Time** at a **Preset Respiratory Rate**. 
*   **Trigger:** Time or Patient effort.
*   **Target/Limit:** Pressure. 
*   **Cycle:** Time (inspiration ends when the preset inspiratory time elapses).
*   **Volume Dynamics:** Because the pressure and inspiratory time are fixed, the **Tidal Volume and Flow are variable** depending on lung compliance and airway resistance. The flow pattern is typically decelerating, which helps optimally recruit alveoli.
*   **Advantages:**
    *   Limits peak airway pressures, thereby significantly reducing the risk of barotrauma and volutrauma.
    *   Excellent for patients with poor lung compliance (e.g., ARDS) or those needing prolonged inspiratory times to recruit collapsed alveoli.
*   **Disadvantages:**
    *   **Risk of Hypoventilation:** If the patient's lung compliance worsens or resistance increases (e.g., bronchospasm), the delivered tidal volume will drop, potentially leading to dangerous hypoventilation. Minute ventilation is not guaranteed.

## 3. Synchronized Intermittent Mandatory Ventilation (SIMV)
SIMV is a hybrid mode designed to provide partial ventilatory support while encouraging the patient to use their own respiratory muscles. 

*   **Mechanism:** The ventilator delivers a preset number of mandatory breaths (which can be either Volume-Controlled or Pressure-Controlled). Crucially, these mandatory breaths are **synchronized** with the patient's spontaneous breathing efforts to prevent breath stacking. 
*   **Spontaneous Breathing:** In between the mandatory breaths, the patient is free to take unrestricted spontaneous breaths. These spontaneous breaths can be entirely unsupported or assisted with Pressure Support (PS).
*   **Advantages:**
    *   Prevents breath stacking and patient-ventilator dyssynchrony (a major advantage over older IMV modes).
    *   Causes less hypotension than continuous mandatory modes because spontaneous breaths promote better venous return.
    *   Preserves respiratory muscle strength and is an excellent mode for weaning patients off the ventilator.
*   **Disadvantages:**
    *   If the mandatory rate is set too low and the patient is weak, the backup support may be insufficient, leading to rapid respiratory muscle fatigue. 
    *   Can increase the overall work of breathing if spontaneous breaths are completely unsupported.

## 4. Pressure Support Ventilation (PSV)
PSV is a strictly spontaneous weaning mode. The patient must have an intact respiratory drive to use this mode safely.

*   **Mechanism:** Every breath is initiated by the patient. Once triggered, the ventilator delivers a **Preset Positive Pressure** to assist the patient's inspiratory effort. 
*   **Trigger:** Patient effort (flow or pressure trigger).
*   **Target/Limit:** Pressure.
*   **Cycle:** Flow. Inspiration ends when the patient's inspiratory flow rate drops to a predetermined level (usually 25% of the peak inspiratory flow).
*   **Volume & Rate Dynamics:** The patient has complete control over their respiratory rate, inspiratory time, and tidal volume (though tidal volume is augmented by the pressure support).
*   **Advantages:**
    *   Greatly improves patient comfort and synchrony.
    *   Overcomes the added airway resistance imposed by the endotracheal tube and ventilator circuit, reducing the work of breathing.
    *   An ideal step-down mode for weaning from mechanical ventilation.
*   **Disadvantages:**
    *   **No guaranteed backup rate.** If the patient becomes heavily sedated, apneic, or fatigued, ventilation completely ceases (unless the machine has an apnea backup alarm/mode).
    *   Cannot be used as a standalone mode in comatose or paralyzed patients.

---

## 5. Modern Dual Control Modes (e.g., PRVC)
**Pressure-Regulated Volume Control (PRVC) / Volume Control Plus / PCV-VG**
Dual modes combine the best features of both Pressure and Volume ventilation. 
*   **Mechanism:** The provider sets a **Target Tidal Volume**, but the ventilator delivers the breath using a **Pressure Control** decelerating flow pattern. 
*   **How it works:** The ventilator continuously calculates lung compliance. It automatically adjusts the inspiratory pressure breath-by-breath to deliver the guaranteed tidal volume using the lowest possible airway pressure.
*   **Advantages:** Ensures a guaranteed minute ventilation (like VCV) while preventing barotrauma (like PCV). It is considered the mode of choice in many modern critical care settings.

---

## Summary Table of Core Ventilator Modes

| Mode | Trigger | Target / Limit | Cycle | Pros & Cons |
| --- | --- | --- | --- | --- |
| **Volume Control (VCV)** | Machine (Time) or Patient | Volume & Flow | Volume | <ul><li>**Pro:** Guaranteed tidal volume and minute ventilation</li><li>**Con:** High risk of barotrauma if lung compliance drops (high airway pressures)</li></ul> |
| **Pressure Control (PCV)** | Machine (Time) or Patient | Pressure | Time | <ul><li>**Pro:** Limits peak airway pressures; lowers barotrauma risk; better for ARDS</li><li>**Con:** Tidal volume varies with compliance; risk of severe hypoventilation</li></ul> |
| **SIMV** | Machine (synchronized) or Patient | Volume or Pressure | Volume or Time | <ul><li>**Pro:** Prevents breath stacking; allows spontaneous breathing; great for weaning</li><li>**Con:** Can increase work of breathing and lead to fatigue if mandatory rate is too low</li></ul> |
| **Pressure Support (PSV)** | Patient ONLY | Pressure | Flow | <ul><li>**Pro:** Excellent for weaning; very comfortable; overcomes ET tube resistance</li><li>**Con:** No backup rate; dangerous if patient goes apneic or loses respiratory drive</li></ul> |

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
