---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 396
---

# Ventricular Septal Defects

# Ventricular Septal Defect (VSD)

### Definition
A [[Ventricular Septal Defect]] (VSD) is a structural cardiac anomaly characterized by an abnormal communication or opening in the interventricular septum, allowing blood to flow directly between the left ventricle and the right ventricle. It is the most common form of [[congenital heart disease]] but can also occur as an acquired condition following ischemic injury.

> [!warning] Diagram Alert
> Schematic representation of the heart chambers showing an anatomical communication in the interventricular septum superiorly and the direction of the left-to-right blood shunt

### Etiology and Associations
VSDs can be classified into two major etiologic categories based on their origin:

1. **Congenital VSD:**
   * Usually presents as a left-to-right shunt due to higher pressures in the left heart.
   * Strongly associated with chromosomal abnormalities, most notably [[Down syndrome]] ([[Chromosomal Abnormalities|Trisomy 21]]), which frequently presents with congenital heart disease including VSDs and endocardial cushion defects.
2. **Acquired VSD:**
   * Occurs as a catastrophic mechanical complication of an acute myocardial infarction.
   * Caused by macrophage-mediated degradation and subsequent rupture of the necrotic ventricular septum (typically 3 to 7 days post-infarction).

### Anatomical Classification
Based on the anatomical location within the interventricular septum, VSDs are categorized into:
* **Membranous VSD:** The most common type, occurring in the membranous portion of the septum.
* **Subpulmonic VSD:** Located immediately below the pulmonary valve.
* **Infundibular VSD:** Present as multiple defects in the infundibular septum (these non-membranous types constitute the remaining 10% of cases).

### Hemodynamic Effects and Pathophysiology
The presence of a VSD alters the normal cardiac hemodynamics, primarily creating a left-to-right shunt at the ventricular level. This leads to volume and pressure overloads on various cardiac chambers and valves.

| Cardiac Structure | Hemodynamic Effect and Morphological Change |
| :--- | :--- |
| **Right Ventricle** | Undergoes **volume hypertrophy** due to the influx of shunted blood from the left side. |
| **Right Atrium** | Experiences **pressure hypertrophy** secondary to the right ventricular changes. |
| **Left Atrium & Left Ventricle** | Undergo **volume hypertrophy** to accommodate the increased pulmonary venous return. |
| **Tricuspid Valve & Pulmonary Valve** | Demonstrate enlargement and associated hemodynamic structural changes. |
| **Mitral Valve & Aortic Valve** | Demonstrate enlargement and associated hemodynamic structural changes. |

### Morphological Features
* **Gross Appearance:** The opened chambers of the heart display a distinct communication, most commonly located in the superior portion of the interventricular septum.
* **Post-Infarction VSD:** In acquired cases, the septum will show an irregular, ragged tear surrounded by soft, yellow, necrotic myocardium and a hyperemic border of granulation tissue.

### Complications
If left untreated, a significant Ventricular Septal Defect can lead to severe clinical consequences:
* **[[Pulmonary Hypertension]]:** Increased right-sided flow eventually damages the pulmonary vasculature.
* **[[Heart Disease in Pregnancy#Eisenmenger Syndrome|Eisenmenger Syndrome]]:** Reversal of the shunt (becoming a right-to-left shunt) due to irreversible pulmonary hypertension, leading to late-onset [[Cyanosis in newborn|cyanosis]].
* **[[Heart Failure]]:** Overload mechanisms eventually fail, leading to biventricular failure.
* **[[Infective Endocarditis]]:** The defect creates turbulent blood flow, increasing the risk of bacterial seeding on the endocardium.

***

**Mnemonic:** 
To remember the hemodynamic impacts of a VSD on the heart, remember **VSD** causes **V**olume **S**tress & **D**ilation:
* **V**olume hypertrophy in the Right Ventricle, Left Ventricle, and Left Atrium.
* **S**hunt is Left-to-Right.
* **D**amage to all 4 valves (enlargement/hemodynamic changes).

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
