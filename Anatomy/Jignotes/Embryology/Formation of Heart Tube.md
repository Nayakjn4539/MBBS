---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 242
---

# Formation of Heart Tube
**Embryological Origin:** The heart tube is derived from the splanchnopleuric layer of the [[lateral plate mesoderm]], specifically within the horseshoe-shaped cardiogenic area.

**Timeline:** Development begins during the **3rd week** of intrauterine life. The heart starts beating by the **21st day**, and cardiac activity becomes visible on ultrasonography by the **6th to 7th week** of gestation.

#### Sequential Steps of Formation
1. **Appearance of Angioblastic Cords:** During the 3rd week of development, bilateral paired endothelial strands called angioblastic cords develop within the [[intraembryonic mesoderm]] of the cardiogenic area.
2. **Canalization:** These solid mesenchymal cords undergo rapid canalization (hollowing out) to form two bilateral endocardial tubes.
3. **Fusion:** As the embryo undergoes lateral folding, the right and left endocardial tubes are brought toward the midline, where they fuse in a craniocaudal sequence to form a single, continuous primitive heart tube.
4. **Segmentation:** As the primitive heart tube rapidly elongates within the [[pericardial cavity]], it develops alternating constrictions and dilatations, compartmentalizing it into distinct functional regions.

> [!warning] Diagram Alert
> Flowchart illustrating the transition from angioblastic cords to two endocardial tubes, followed by their midline fusion into a single primitive heart tube with multiple dilatations

### Dilatations of the Primitive Heart Tube
From the cranial (arterial) end to the caudal (venous) end, the primitive heart tube presents four primary dilatations,,:
1. **Bulbus Cordis**
2. **Primitive Ventricle**
3. **Primitive Atrium**
4. **Sinus Venosus**

*Mnemonic to remember the cranio-caudal order:* **B**ig **P**ounding **P**ulses **S**tart ➔ **B**ulbus cordis, **P**rimitive ventricle, **P**rimitive atrium, **S**inus venosus.

#### 1. Bulbus Cordis
This is the cranial-most arterial end of the heart tube. It is further subdivided into three distinct morphological segments:
* **Distal 1/3rd (Truncus Arteriosus):** The distal-most outflow portion that connects to the aortic sac.
* **Middle 1/3rd (Conus Cordis):** The intermediate segment. 
* **Proximal 1/3rd:** The dilated segment communicating directly with the primitive ventricle.

#### 2. Primitive Ventricle
Situated immediately caudal to the bulbus cordis and separated from it by the bulboventricular sulcus. It primarily contributes to the thick-walled muscular structures of the left side of the heart.

#### 3. Primitive Atrium
Connected to the primitive ventricle via the narrow atrioventricular canal. It expands laterally to form the atrial appendages during cardiac looping.

#### 4. Sinus Venosus
The caudal-most venous receiving end of the heart tube. 
* It communicates with the primitive atrium via the sinoatrial orifice.
* It structurally consists of a central body and two lateral prolongations: the right and left horns.
* Each horn receives venous return from three major embryonic veins,:
  * **Vitelline vein** (returning deoxygenated blood from the yolk sac)
  * **Umbilical vein** (returning oxygenated blood from the placenta)
  * **Common cardinal vein** (returning deoxygenated blood from the embryo's body)

### Fate of the Heart Tube Dilatations (Adult Derivatives)

| Embryological Structure | Sub-part / Region | Adult Cardiovascular Derivative |
| :--- | :--- | :--- |
| **Bulbus Cordis** | Distal 1/3rd (Truncus Arteriosus) | [[Ascending aorta]] and [[Pulmonary trunk]], |
| | Middle 1/3rd (Conus Cordis) | Smooth outflow tracts (infundibula) of the [[Right ventricle]] and [[Left ventricle]], |
| | Proximal 1/3rd | Trabeculated (rough) part of the Right ventricle, |
| **Primitive Ventricle** | Entire structure | Trabeculated (rough) part of the Left ventricle, |
| **Primitive Atrium** | Entire structure | Trabeculated (rough) anterior part of the [[Right atrium]] and rough part of the [[Left atrium]] (auricles), |
| **Sinus Venosus** | Right horn | Smooth posterior part of the Right atrium (Sinus venarum), |
| | Left horn | [[Coronary sinus]] and oblique vein of left atrium, |

> [!warning] Diagram Alert
> Anatomical diagram of the single primitive heart tube color-coded to show its four primary dilatations with arrows pointing to their respective adult cardiovascular derivatives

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
