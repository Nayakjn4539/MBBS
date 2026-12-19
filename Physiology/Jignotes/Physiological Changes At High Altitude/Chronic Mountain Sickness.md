---
status: pending
tags: []
subject: Physiology
topic: Physiological Changes At High Altitude
up: 571
---

# Chronic Mountain Sickness

### Chronic Mountain Sickness (Monge's Disease)

**Definition:** 
Chronic Mountain Sickness is a severe pathophysiological condition observed in individuals who reside for prolonged periods at a high altitude. It is a maladaptive response to chronic [[hypoxia]].

#### Pathophysiological Changes and Clinical Features
The progression of the disease follows a sequential disruption of the hematological and cardiovascular systems due to chronic oxygen deprivation. 

1. **[[Polycythemia]]**: 
   * There is a pronounced increase in red cell number and overall red cell mass.
   * *Mechanism:* Chronic hypoxia continuously stimulates the kidneys to produce [[erythropoietin]], which excessively drives [[erythropoiesis]] in the bone marrow.
2. **[[Pulmonary Hypertension]]**: 
   * Persistent low oxygen levels trigger widespread pulmonary vasoconstriction. 
   * This reflex attempts to shunt blood to better-ventilated areas, but chronically, it leads to sustained high pressure in the [[pulmonary circulation]].
3. **Right Heart Enlargement**: 
   * Because of the severe pulmonary hypertension, the right ventricle must pump blood against a dramatically increased afterload. 
   * This constant strain causes the right heart to become enlarged (a condition clinically termed cor pulmonale).
4. **[[Congestive Cardiac Failure]]**: 
   * Over time, the compensatory mechanisms fail. The enlarged and overworked right heart undergoes decompensation. 
   * This ultimately leads to congestive cardiac failure and, if untreated, death follows.

| Pathological Feature | Underlying Mechanism |
| :--- | :--- |
| **Polycythemia** | Chronic hypoxia $\rightarrow$ increased erythropoietin $\rightarrow$ increased red cell mass |
| **Pulmonary Hypertension** | Chronic hypoxia $\rightarrow$ global pulmonary vasoconstriction |
| **Right Heart Enlargement** | Increased pulmonary vascular resistance $\rightarrow$ increased workload on right ventricle $\rightarrow$ [[hypertrophy]] |
| **Congestive Cardiac Failure** | Progressive strain on the right heart $\rightarrow$ ventricular decompensation |

> [!warning] Diagram Alert
> Flowchart demonstrating the progression of Chronic Mountain Sickness from chronic environmental hypoxia to polycythemia, pulmonary hypertension, right heart enlargement, and eventual congestive cardiac failure

#### Mnemonic
*To remember the sequence of lethal events in Chronic Mountain Sickness, remember:* **P**lease **P**rotect **R**ight **C**ardiac-function!
* **P** = **Polycythemia**
* **P** = **Pulmonary Hypertension**
* **R** = **Right heart enlargement**
* **C** = **Congestive cardiac failure**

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
