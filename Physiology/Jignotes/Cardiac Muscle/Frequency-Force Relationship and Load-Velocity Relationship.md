---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 158
---
# Frequency-Force Relationship and Load-Velocity Relationship

### Frequency-Force Relationship in Cardiac Muscle

The **Frequency-Force Relationship**, also known as the **Bowditch phenomenon**, **Treppe**, or **[[Staircase phenomenon]]**, describes the intrinsic ability of **cardiac muscle** to increase its **force of contraction** in response to an increase in heart rate (frequency of stimulation), within physiological limits. 

#### Mechanism of Action
The core mechanism behind this phenomenon relates to the accumulation of intracellular calcium ($Ca^{2+}$):
1. **Increased Heart Rate:** As the frequency of **[[Action Potential|action potentials]]** increases, there are more depolarizations per unit of time.
2. **Calcium Influx:** Each action potential causes a wave of $Ca^{2+}$ to enter the **cardiomyocyte** via **L-type calcium channels** located on the sarcolemma and T-tubules. 
3. **Incomplete Calcium Clearance:** Because the **diastole** (relaxation phase) is shortened at higher heart rates, the **Na+/Ca2+ exchanger** (NCX) and the **SERCA pump** (Sarcoplasmic/Endoplasmic Reticulum Calcium ATPase) do not have enough time to completely clear $Ca^{2+}$ from the cytosol.
4. **Calcium Accumulation:** The residual $Ca^{2+}$ accumulates inside the cell and is heavily taken up by the **[[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]]** (SR). 
5. **Increased Contractility:** In subsequent beats, the SR releases a much larger surge of $Ca^{2+}$ through the **ryanodine receptors** (RyR), leading to greater cross-bridge cycling between **[[actin]]** and **[[myosin]]**, which produces a stronger **myocardial contractility** (positive **inotropic effect**).

#### Clinical & Physiological Significance
* **Exercise adaptation:** Ensures that when **[[tachycardia]]** occurs during exercise, the heart pumps forcefully enough to maintain adequate **[[cardiac output]]** despite the shortened filling time.
* **Post-Extrasystolic Potentiation:** A related concept where a premature ventricular beat (extrasystole) is followed by a compensatory pause. The beat following the pause is unusually strong due to enhanced $Ca^{2+}$ accumulation in the SR.

> [!warning] Diagram Alert
> A graph showing a stepwise increase in the force of cardiac muscle contraction (staircase phenomenon) as the frequency of stimulation increases on the x-axis

***

### Load-Velocity Relationship in Cardiac Muscle

The **Load-Velocity Relationship** describes the inverse relationship between the resistance the heart must pump against (**afterload**) and the speed at which the **cardiac muscle fibers** shorten (**velocity of shortening**).

#### Core Principles
* **Inverse Proportionality:** As the load (afterload) increases, the velocity of muscle shortening decreases.
* **Maximum Velocity ($V_{max}$):** The theoretical maximum speed of muscle shortening occurs when there is *zero load* on the muscle. $V_{max}$ is determined exclusively by the rate of ATP hydrolysis by **myosin ATPase** and the level of intracellular $Ca^{2+}$. 
* **Zero Velocity ($V_0$):** When the load applied is equal to or greater than the maximum force the muscle can possibly generate, the velocity of shortening falls to zero. This results in an **[[Mechanics of Skeletal Muscle Contraction#Isometric Contraction|isometric contraction]]** (tension increases, but muscle length does not change).

#### Factors Altering the Load-Velocity Curve
* **Changes in Preload (Muscle Length):** Increasing the initial stretch of the muscle (up to an optimal length via the **Frank-Starling mechanism**) increases the maximum force generated (shifting the x-intercept to the right) but *does not* change the maximum velocity ($V_{max}$).
* **Changes in Contractility (Inotropy):** Positive inotropic agents (like **[[catecholamines]]** or **sympathetic stimulation**) increase intracellular $Ca^{2+}$ levels and the rate of cross-bridge cycling. This shifts the *entire curve* upward and to the right, meaning both the maximal force and the $V_{max}$ are increased.

> [!warning] Diagram Alert
> A force-velocity curve for cardiac muscle showing an inverse relationship with velocity on the y-axis and load on the x-axis. Show parallel curves demonstrating how positive inotropic agents shift the curve upward (increasing Vmax) while increased preload shifts the x-intercept without changing Vmax

***

### Summary Comparison Table

| Feature | Frequency-Force Relationship | Load-Velocity Relationship |
| :--- | :--- | :--- |
| **Synonyms** | **Bowditch phenomenon**, **Treppe** | Force-Velocity Curve |
| **Variables Compared** | Heart rate vs. Force of contraction | **Afterload** vs. Speed of muscle shortening |
| **Primary Driver** | Intracellular $Ca^{2+}$ accumulation | **Myosin ATPase** activity and mechanical load |
| **Nature of Relationship** | Directly proportional (up to a physiological limit) | Inversely proportional |
| **Clinical Relevance** | Explains increased contractility during exercise | Explains reduced stroke volume in severe **[[Systemic hypertension\|hypertension]]** or **[[aortic stenosis]]** |

***

### 🧠 Mnemonic 

To remember the mechanism behind the **Bowditch** Phenomenon:
**BOWDITCH**:
**B**eats 
**O**ften (high frequency) 
**W**ill 
**D**rive 
**I**ncreased 
**T**ension (contractility) & 
**C**alcium 
**H**igh (intracellular accumulation)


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
