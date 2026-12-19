---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 172
---

# Work Output of the Heart

The stroke work output of the heart is the amount of energy that the heart converts to physical work during each heartbeat while pumping blood into the arterial system. The total cardiac work per beat consists of two distinct physical components: external work and kinetic work. 

#### Components of Cardiac Work

1. **Volume-Pressure Work (or External Work)**
   * This is the major proportion of work output. 
   * It represents the energy used to move blood from the low-pressure venous system into the high-pressure arterial system.
   * **Calculation:** It is approximately equal to the product of stroke volume and the mean arterial pressure against which the blood is ejected. Mathematically, it is expressed as $W_e = \int P \, dV$. 
   * The work of the left ventricle is approximately seven times the stroke work of the right ventricle because aortic pressure is roughly seven times greater than pulmonary artery pressure.

2. **Kinetic Energy of Blood Flow (or Kinetic Work)**
   * This is the minor proportion of the energy, utilized to accelerate the blood to its velocity of ejection through the aortic valve and pulmonary valve.
   * Under normal resting conditions, this kinetic component is negligible (less than 1% of total work).
   * However, in states of high [[cardiac output]], such as strenuous exercise, the kinetic energy component can account for up to 50% of the total cardiac work.

#### Internal Work and Oxygen Consumption

Apart from pumping blood, the heart also expends energy to maintain internal wall tension, overcome internal friction, and maintain cellular ion gradients.

* **Internal Work ($W_i$):** Expressed as $W_i = \int \alpha T \, dt$, where $\alpha$ is a proportionality constant, $T$ is wall tension, and $dt$ is time. 
* **Pressure Work vs. Volume Work:** Generating pressure (internal work/tension) requires vastly more energy and oxygen consumption than ejecting volume. 
* **Clinical Application:** This discrepancy is highly relevant in conditions like [[aortic stenosis]]. Because the heart must generate excessively high intraventricular pressure to overcome the narrowed valve, myocardial oxygen consumption sharply increases. This makes [[angina pectoris]] much more common in aortic stenosis than in conditions of pure volume overload like [[aortic regurgitation]].

| Feature | Pressure Work | Volume Work |
| :--- | :--- | :--- |
| **Definition** | Overcoming afterload/resistance | Ejecting blood volume |
| **Energy Requirement** | Very high | Relatively low |
| **Oxygen Consumption** | Markedly increased | Slightly increased |
| **Clinical Example** | Aortic stenosis, [[Cardiovascular Diseases\|Hypertension]] | Aortic regurgitation, Exercise |

#### Graphic Analysis: The Volume-Pressure Diagram

The mechanical work of the heart is best visualized using a pressure-volume loop. 

> [!warning] Diagram Alert
> Volume-pressure diagram of the left ventricle showing the four phases of the cardiac cycle, emphasizing the area inside the loop which represents the net external work

* **Structure of the Loop:** The loop plots ventricular volume on the x-axis and intraventricular pressure on the y-axis over one complete cardiac cycle.
* **Net External Work:** The actual area enclosed within the red lines of the pressure-volume loop represents the net external work (EW) output of the ventricle during a single contraction.
* **Effect of Increased Demand:** When the heart pumps large quantities of blood, the area of the work diagram enlarges. The loop extends further to the right (increased end-diastolic volume), rises higher (increased systolic pressure), and extends further to the left (decreased end-systolic volume).

#### Chemical Energy and Cardiac Efficiency

Like skeletal muscle, [[cardiac muscle]] relies on chemical energy to provide the power for contraction. 

* **Energy Sources:**
  * 70% to 90% of myocardial energy is normally derived from the oxidative metabolism of [[fatty acids]].
  * 10% to 30% is derived from other nutrients, especially [[glucose]] and lactate.
  * Under ischemic conditions, the heart must rely on [[anaerobic glycolysis]], which consumes large amounts of [[Blood glucose homeostasis|blood glucose]] and generates large quantities of [[Lactic Acid Formation\|lactic acid]], leading to cellular acidosis and cardiac pain.

* **Cardiac Efficiency:** 
  During contraction, most chemical energy is lost as heat, with only a small fraction successfully converted into physical work.
  * **Normal Efficiency:** The maximum efficiency of a normal heart is between 20% and 25%.
  * **Pathological Efficiency:** In individuals with [[heart failure]], the heart dilates and requires immense tension just to maintain baseline pressures (due to the Law of Laplace). Because tension generation wastes energy as heat, the efficiency can plummet to as low as 5%.

> **Mnemonic for Myocardial Energy Sources:**
> **F**atty **A**cids **G**ive **L**ife
> **F**atty **A**cids (70-90%)
> **G**lucose (10-30%)
> **L**actate (10-30%)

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
