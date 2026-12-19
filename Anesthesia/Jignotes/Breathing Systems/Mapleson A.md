---
status: pending
tags: []
subject: Anesthesia
topic: Breathing Systems
up: 66
---

# Mapleson A

# Breathing Systems: Mapleson A (Magill's Circuit and Lack Circuit)

## Core Concept
The Mapleson systems are a group of semi-closed anesthetic breathing circuits. They inherently lack unidirectional valves and chemical carbon dioxide (CO2) absorbers, meaning they rely entirely on an adequate Fresh Gas Flow (FGF) to flush out exhaled CO2 and prevent rebreathing. 

## Mapleson A (Magill's Circuit)
The Mapleson A, commonly referred to as the Magill Circuit, is the foundational design of this class. It is highly efficient for patients breathing on their own but highly inefficient when you need to control their breathing.

### Structural Anatomy
Understanding the physical layout of the components is crucial for both exams and clinical application:
* **Fresh Gas Inlet (FGI):** Located at the *machine end*, far away from the patient.
* **Reservoir Bag:** Also located at the *machine end*.
* **Corrugated Tubing:** Connects the machine end to the patient end. To minimize fresh gas flow requirements, the volume of gas within this tubing must be greater than or equal to the patient's tidal volume.
* **Adjustable Pressure-Limiting (APL) Valve:** Located directly at the *patient end*, close to the face mask.

### Physiological Performance
The performance of the Mapleson A circuit heavily depends on the mode of ventilation being used. 

**1. Spontaneous Ventilation (The Gold Standard)**
* **Status:** It is the *circuit of choice* and the absolute most efficient Mapleson circuit for spontaneous ventilation.
* **Required FGF:** Must equal the patient's Minute Ventilation (MV), which is approximately 70-80 mL/kg/min.
* **Mechanism:** When the patient exhales, the dead-space gas (which contains no CO2) flows directly into the corrugated tube. As exhalation continues, alveolar gas (which is rich in CO2) follows. Because the fresh gas inlet is at the machine end, the continuous flow of fresh gas acts like a pneumatic piston, pushing the CO2-rich alveolar gas out through the APL valve located near the patient's mouth. When the patient takes their next breath, they inhale fresh gas plus the CO2-free dead-space gas, ensuring zero rebreathing occurs.

**2. Controlled Ventilation (A Poor Choice)**
* **Status:** It is the *least efficient* Mapleson circuit for controlled ventilation and should generally be avoided.
* **Required FGF:** Extremely high, requiring greater than 3 times the Minute Volume (>20 L/min).
* **Mechanism:** During positive-pressure ventilation, the APL valve must be partially closed to generate adequate inspiratory pressure. Exhaled gas simply stagnates in the corrugated tubing during the expiratory phase. Because the gas stagnates, it requires a massive, unpredictable flow of fresh gas to forcefully flush the CO2 out of the APL valve before the next machine-delivered breath.

### Lack's Circuit (Coaxial Mapleson A)
A major structural flaw of the traditional Magill Circuit is that the APL valve is located right next to the patient's face. This makes the circuit heavy, bulky near the surgical field, and incredibly difficult to attach to a waste gas scavenging system, leading to dangerous operating room pollution.

The **Lack Circuit** is a brilliant structural modification that solves this problem:
* **Design:** It is a *coaxial* system, meaning it contains one tube running inside another.
* **Functionality:** The *outer tube* acts as the inspiratory limb carrying fresh gas to the patient, while the *inner tube* serves as the expiratory limb carrying waste gas away from the patient.
* **Advantage:** By routing the exhaled gas back through the inner tube, the APL valve can be moved away from the patient and relocated to the machine end. This makes the patient end much lighter and allows for seamless attachment of a scavenging system to remove waste anesthetic gases.

## High-Yield Summary Table

| Feature | Mapleson A (Magill's Circuit) | Lack's Circuit |
| :--- | :--- | :--- |
| **Configuration** | Standard linear tube <br> FGI at machine end <br> APL valve at patient end | Coaxial (tube-within-a-tube) <br> Outer tube = Inspiratory <br> Inner tube = Expiratory |
| **FGF (Spontaneous)** | 1 x Minute Ventilation (~80 mL/kg/min) | 1 x Minute Ventilation |
| **FGF (Controlled)** | Very high (>3 x Minute Ventilation) <br> Difficult to predict | Very high (>3 x Minute Ventilation) |
| **Primary Indication** | Spontaneous ventilation | Spontaneous ventilation with need for gas scavenging |
| **Major Drawback** | Difficult to scavenge waste gases <br> Heavy APL valve near patient face | Inner tube can kink or disconnect silently, causing massive rebreathing |

## Memory Aids and Mnemonics

* **A is for Awesome in Awake patients:** Mapleson **A** is the absolute best circuit for spontaneous ventilation (patients breathing on their own).
* **A is for Awful in Artificial ventilation:** Mapleson **A** is the absolute worst circuit for controlled (positive-pressure) ventilation.
* **Mapleson Efficiency Rankings:**
  * For *Spontaneous* Ventilation: **A** > D E F > B C (Mapleson A is first!).
  * For *Controlled* Ventilation: D F E > B C > **A** (Mapleson A is dead last!).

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
