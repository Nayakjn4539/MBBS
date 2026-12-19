---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 225
---

# Bernoullis Principle

*Please note: While the provided sources introduce foundational hemodynamic concepts such as velocity-flow-pressure relationships and the kinetic energy components of cardiac work, the detailed mathematical formulas and specific clinical applications of Bernoulli's principle discussed below incorporate information from outside the given sources. You may want to independently verify that outside information.*

### General Concept of Bernoulli's Principle
*   **Definition**: Bernoulli's Principle states that in an ideal, incompressible fluid with steady flow, the total mechanical energy along a streamline remains constant. 
*   **Energy Conservation**: The total energy of flowing blood is the sum of its pressure energy (lateral pressure exerted on vessel walls), kinetic energy (associated with movement/velocity), and gravitational potential energy (associated with height/elevation).
*   **The Inverse Relationship**: Assuming the height of the vessel remains constant, if the blood velocity increases, the lateral [[blood pressure]] must decrease proportionally to keep the total energy constant.

> [!warning] Diagram Alert
> A schematic showing a blood vessel with a narrowed central region (stenosis). The diagram should illustrate fluid streamlines converging into the stenosis, with annotations showing increased velocity (V2 > V1) and decreased lateral pressure (P2 < P1) in the narrowed segment compared to the wider segments.

### Components of Total Fluid Energy
| Energy Component | Hemodynamic Equivalent | Formula Variable |
| :--- | :--- | :--- |
| **Potential Energy** | Lateral Blood Pressure | $P$ (Pressure) |
| **Kinetic Energy** | Flow Velocity | $\frac{1}{2}\rho v^2$ ($\rho$ = blood density, $v$ = blood velocity) |
| **Gravitational Energy** | Hydrostatic Pressure | $\rho gh$ ($g$ = gravity, $h$ = height) |

### Application to Cardiovascular Physiology

#### 1. Velocity-Flow-Pressure Relationship
*   **Flow Continuity**: Flow ($Q$) is equal to Velocity ($v$) × Cross-Sectional Area ($A$). 
*   Because the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]] is a closed circuit, as the cross-sectional area of a blood vessel narrows, the blood velocity must increase to maintain a constant flow.
*   According to Bernoulli's Principle, this rapid increase in velocity at the narrowed site converts potential energy into kinetic energy, resulting in a localized drop in lateral blood pressure.

#### 2. Cardiac Work and Kinetic Energy
*   The heart performs work to generate both pressure (potential energy) and flow velocity (kinetic energy).
*   **At Rest**: The kinetic energy component of total cardiac work is extremely small and normally considered negligible.
*   **During Exercise**: With highly elevated [[cardiac output]], the velocity of ejected blood increases drastically. The kinetic energy component increases geometrically with velocity ($v^2$) and can account for up to 50% of total cardiac work.

### Clinical Implications

#### A. Vascular Stenosis and the Venturi Effect
*   In a narrowed blood vessel (e.g., due to an atherosclerotic plaque), blood velocity severely increases to maintain flow.
*   The corresponding drop in lateral pressure can create a suction-like effect (the Venturi effect). If the lateral pressure drops below the surrounding tissue pressure, the vessel walls may flutter or completely collapse.

#### B. [[Aortic Stenosis]]
*   When the aortic valve is abnormally narrowed, the left ventricle must generate significantly higher pressure to overcome the resistance.
*   As blood shoots through the stenotic valve at incredibly high velocities, the lateral pressure within the valve orifice drops dramatically.

#### C. Diagnostic Application in Echocardiography
*   The **Simplified Bernoulli Equation** ($\Delta P = 4v^2$) is utilized daily in clinical echocardiography.
*   By measuring the maximum velocity ($v$) of blood flowing through a narrowed valve using Doppler ultrasound, clinicians can accurately estimate the pressure gradient ($\Delta P$) across the valve without requiring invasive cardiac catheterization. 

### Easy to Remember Mnemonic
To remember the core concept of Bernoulli's principle in vessels:
**"High V, Low P"**
Whenever the **V**elocity of blood goes up (like in a stricture or stenosis), the lateral **P**ressure goes down.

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
