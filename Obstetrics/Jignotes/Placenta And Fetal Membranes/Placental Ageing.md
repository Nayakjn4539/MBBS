---
status: pending
tags: []
subject: Obstetrics
topic: Placenta And Fetal Membranes
up: 24
---
# Placental Ageing
### **Morphological Changes in Placental Ageing**
As the placenta approaches term, it undergoes a series of physiological, morphological, and histological changes collectively termed as placental ageing. These changes are reflective of the natural lifespan of the placental tissue and involve localized areas of degeneration.
*   **Calcium Deposition:** The maternal surface of the placenta often develops numerous small greyish spots. These spots represent calcification within degenerated areas of the cotyledons.
*   **White Infarcts:** Degeneration often leads to the formation of white infarcts, which can range in size from a few millimeters to a centimetre or more. These infarcts are most commonly located near the placental margin.
*   **Cyst Formation:** Fluid-filled cysts may develop on or within the areas of [[Abnormalities of Placenta#Placental Infarction|placental infarction]] or calcification.
*   **Fibrin Deposition:** There is often an inconsistent accumulation of fibrin within the placental structures. A prominent example is Rohr's stria, which is a layer of fibrin deposited at the bottom of the intervillous space and surrounding the fastening villi.

### **Sonographic Evaluation of Placental Maturation**
Placental ageing is routinely assessed via obstetric ultrasound to determine the grade of placental maturation. The most widely utilized grading system is the Grannum classification, which evaluates the visual changes in the chorionic plate, placental substance, and basal plate.

> [!warning] Diagram Alert
> sonographic images or schematic illustrations comparing grannum grade 0, grade 1, grade 2, and grade 3 placental maturation
![Grades of Placenta](https://ars.els-cdn.com/content/image/1-s2.0-S0031320316302886-fx1.jpg)

| **Placental Grade** | **Sonographic Features** |
| :--- | :--- |
| **Grade 0** | Characterized by a completely homogenous placenta. The chorionic plate is smooth, and the basal plate is devoid of echogenic areas. |
| **Grade I** | Echogenic densities begin to appear and are randomly dispersed throughout the placental organ, deliberately sparing the basal plate. |
| **Grade II** | Echogenic densities appear directly in the basal plate, often presenting as comma-like densities. The chorionic plate may show subtle indentations. |
| **Grade III** | Characterized by large, echofree shadows appearing within the substance of the placenta. Highly echogenic, ring-like calcifications are prominent, and indentations from the chorionic plate may extend all the way down to the basal plate, dividing the placenta into visible cotyledons. |

### **Clinical Significance of Placental Ageing**
*   **Physiological Ageing:** In a normal, uncomplicated term pregnancy, findings of mild calcifications, small white infarcts, and localized fibrin deposition are purely physiological and hold no clinical significance. 
*   **Premature Ageing:** If accelerated placental ageing (such as a Grade III placenta) is observed prematurely (e.g., before 34 weeks of gestation), it can be an indicator of placental insufficiency. 
*   **Pathological Associations:** Extensive placental infarction, marked calcification, and premature placental maturation are heavily correlated with high-risk obstetric conditions. These conditions compromise the uteroplacental blood flow and include:
    *   [[Preeclampsia]] and [[chronic hypertension]].
    *   Intrauterine growth restriction (Intrauterine Growth Restriction).
    *   Post-term pregnancy.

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
