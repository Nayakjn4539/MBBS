---
status: pending
tags: []
subject: Obstetrics
topic: Placenta And Fetal Membranes
up: 23
---
# Placental Circulation
Placental circulation consists of independent circulation of blood in two distinct and separate systems:
1. **Uteroplacental circulation** (Maternal circulation)
2. **Fetoplacental circulation** (Fetal circulation)

These two circulatory systems are completely separated by the placental membrane (or placental barrier), ensuring that fetal and maternal blood do not normally mix.

---
### Uteroplacental Circulation (Maternal Circulation)
Uteroplacental circulation is concerned with the flow of maternal blood through the intervillous space of the placenta to facilitate the exchange of gases, nutrients, and waste products.
*   **Arterial Supply:** The maternal blood enters the intervillous space through approximately 120 spiral arteries, which are branches of the uterine arteries that pierce the decidua basalis.
*   **Mechanism of Flow:** Maternal blood is discharged in funnel-shaped spurts into the amorphous intervillous space (which is lined by syncytiotrophoblast rather than endothelium). The blood traverses the placenta randomly without preformed channels and bathes the outer syncytiotrophoblast of the chorionic villi. 
*   **Venous Drainage:** The inflowing arterial blood pushes the deoxygenated venous blood out through venous orifices into the endometrial veins (or maternal venous sinuses), which are scattered randomly over the entire surface of the basal plate.
*   **Impact of Uterine Contractions:** During a uterine contraction, the venous outflow is closed off, preventing maternal blood from exiting the intervillous space. As the contraction intensifies, arterial inflow may also be temporarily compromised, resulting in a transient cessation of both arterial and venous blood flow.

---
### Fetoplacental Circulation (Fetal Circulation)
Fetoplacental circulation deals with the flow of fetal blood through the capillary networks within the chorionic villi.
*   **Arterial Supply:** Two umbilical arteries carry deoxygenated fetal blood from the fetal heart to the placenta. Upon reaching the chorionic plate, these vessels branch and radiate extensively before entering the stem villi. 
*   **Capillary Network:** The vessels further divide inside the villi, ultimately forming dense terminal capillary networks within the tertiary villi where gas and nutrient exchange occurs.
*   **Venous Drainage:** Oxygenated blood from the villous capillary beds coalesces into larger veins, eventually forming a single umbilical vein that carries the oxygenated blood back to the fetus.
#### Oxygenation Status in Umbilical Vessels
*   **Umbilical Arteries**: Carry *deoxygenated* blood. 
    *   **PO2:** 20–25 mm Hg
    *   **O2 Saturation:** 50–60%
*   **Umbilical Vein**: Carries *oxygenated* blood. 
    *   **PO2:** 30–40 mm Hg
    *   **O2 Saturation:** 70–80%

---
### Placental Membrane (Placental Barrier)
The placental membrane separates the maternal blood in the intervillous space from the fetal blood in the villous capillaries. It acts as a selective barrier for the transfer of substances. 
*   **Early Pregnancy Structure:** It is composed of 5 layers and is about 0.025 mm thick:
    1.  Syncytiotrophoblast
    2.  Cytotrophoblast
    3.  Basement membrane of the trophoblast
    4.  Stromal tissue (mesenchyme)
    5.  Endothelium of the fetal capillary wall along with its basement membrane
*   **Late Pregnancy Changes:** The membrane becomes progressively thinner to facilitate faster diffusion, largely due to the thinning of the syncytiotrophoblast and the disappearance of the cytotrophoblast layer.

---

### Hemodynamics of Placental Circulation
The hemodynamic changes during pregnancy are profound, accommodating massive increases in uterine perfusion required for the growing fetus.

| Parameter                                 | Approximate Value at Term      |
| :---------------------------------------- | :----------------------------- |
| **Total Placental volume**                | ~ 500 mL                       |
| **Blood volume in intervillous space**    | ~ 150 mL                       |
| **Blood volume in villi system**          | ~ 350 mL                       |
| **Uteroplacental blood flow (Maternal)**  | 500–750 mL/min                 |
| **Fetoplacental blood flow (Fetal)**      | ~ 400 mL/min                   |
| **Fetoplacental blood volume**            | 125 mL/kg of fetal body weight |
| **Uterine blood flow (Nonpregnant)**      | ~ 50 mL/min                    |
| **Uterine blood flow (Pregnant at term)** | ~ 750 mL/min                   |

*Note: The blood in the intervillous space is completely replaced 3 to 4 times every minute to maintain constant nutrient and oxygen exchange.*

> [!warning] Diagram Alert
> Schematic representation of the placental circulation showing maternal spiral arteries discharging blood into the intervillous space, venous drainage via endometrial veins, and the fetal circulation enclosed within the chorionic villi with the umbilical arteries and umbilical vein.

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
