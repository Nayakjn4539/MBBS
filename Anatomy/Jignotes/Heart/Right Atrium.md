---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 516
---

# Right Atrium

### Position and External Features
The Right Atrium is the right upper chamber of the heart that receives deoxygenated (venous) blood from the entire body and pumps it into the right ventricle through the tricuspid (right atrioventricular) opening. 

*   **Surfaces and Borders Formed:** It forms the right border, a portion of the upper border, the sternocostal (anterior) surface, and a small part of the base (posterior surface) of the heart.
*   **Right Auricle:** An ear-like, extensive muscular pouch that projects anteriorly to overlap the right side of the ascending aorta.
*   **Sulcus Terminalis:** A shallow external groove on the lateral surface of the right atrium that runs between the superior and inferior vena cava openings. It externally marks the junction between the smooth and rough parts of the atrium. 

> [!warning] Diagram Alert
> External and internal features of the right atrium detailing the sulcus terminalis and the major venous openings

### Internal Features of the Right Atrium
The interior of the right atrium is divided into three distinct regions: the smooth posterior part, the rough anterior part, and the septal wall.

#### 1. Smooth Posterior Part (Sinus Venarum)
This region is developmentally derived from the right horn of the Sinus Venosus. It is smooth-walled and receives all major venous tributaries:
*   **Superior Vena Cava (SVC):** Opens into the superior part (roof) of the right atrium and has no valve.
*   **Inferior Vena Cava (IVC):** Opens into the inferoposterior part and is guarded by a rudimentary fold called the *Eustachian valve* (valve of the inferior vena cava).
*   **Coronary Sinus:** Opens medially, between the IVC opening and the tricuspid valve, bringing venous blood from the heart musculature itself. It is guarded by the *Thebesian valve* (valve of the coronary sinus).
*   **Venae Cordis Minimae & Anterior Cardiac Veins:** Numerous small veins that open directly into the right atrium through small foramina.

#### 2. Rough Anterior Part (Atrium Proper)
This region is developmentally derived from the primitive atrium. 
*   **Musculi Pectinati (Pectinate Muscles):** Transverse muscular ridges that run parallel to each other across the anterior wall and extend into the right auricle. 
*   **Crista Terminalis:** A distinct vertical muscular ridge separating the smooth and rough parts internally (corresponding to the sulcus terminalis externally). The pectinate muscles arise from this crest like the teeth of a comb. The Sinoatrial (SA) node is located in the upper part of the crista terminalis, near the opening of the SVC.

#### 3. Interatrial Septal Wall
The medial wall of the right atrium separates it from the left atrium and presents several critical embryological and anatomical landmarks:
*   **Fossa Ovalis:** A shallow, oval-shaped depression in the lower part of the septum. It represents the embryonic *septum primum*. 
*   **Limbus Fossae Ovalis (Anulus Ovalis):** The prominent, distinct upper and lateral margin of the fossa ovalis. It represents the lower free edge of the embryonic *septum secundum*.
*   **Triangle of Koch:** A highly important topographic and surgical landmark on the septal wall.
    *   **Boundaries:** 
        1. *Anteriorly:* Base of the septal leaflet of the tricuspid valve.
        2. *Posteriorly:* Tendon of Todaro (a fibrous structure running under the endocardium).
        3. *Inferiorly (Base):* Opening of the coronary sinus.
    *   **Content:** The Atrioventricular (AV) node lies at the apex of this triangle.

> **Mnemonic for Triangle of Koch Boundaries:**
> Remember the 3 **T**'s:
> **T**endon of Todaro, **T**ricuspid valve (septal leaflet), and the **T**ube of the coronary sinus.

### Embryological Summary Table

| Adult Structure | Embryological Derivative |
| :--- | :--- |
| **Rough anterior part (Atrium Proper)** | Primitive atrium |
| **Smooth posterior part (Sinus Venarum)** | Right horn of sinus venosus |
| **Fossa Ovalis** | Septum primum |
| **Limbus Fossae Ovalis** | Septum secundum |

### Clinical Anatomy
*   **Right Atrial Enlargement / Hypertrophy:** Conditions like pulmonary hypertension or tricuspid stenosis can cause the right atrium to enlarge, which is visible on an ECG as peaked P-waves (P pulmonale).
*   **Atrial Septal Defect (ASD):** Failure of the septum primum and septum secundum to fuse completely after birth leads to a patent foramen ovale (or ASD), allowing blood to shunt between the left and right atria. 
*   **Surgical Importance of the Triangle of Koch:** Electrophysiologists and cardiac surgeons must carefully identify the boundaries of the Triangle of Koch to avoid damaging the AV node during procedures (e.g., catheter ablation for arrhythmias or valve repairs).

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
