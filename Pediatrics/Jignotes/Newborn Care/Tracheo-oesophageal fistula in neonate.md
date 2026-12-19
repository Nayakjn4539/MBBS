---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 143
---

# Tracheo-oesophageal fistula in neonate

### Definition and Embryology
Tracheo-oesophageal fistula (TEF) is an abnormal congenital communication between the [[trachea]] and the oesophagus, predominantly occurring in association with oesophageal atresia (EA). The anomaly arises from a defect in the mesenchyme separating the tracheobronchial diverticulum and the foregut, usually occurring between the 4th and 6th weeks of fetal life. The incidence is approximately 1 in 3,000 to 1 in 4,500 live births.

### Classification
The anatomy of the defect is widely described using the Gross classification system.

| Type | Description | Frequency |
| :--- | :--- | :--- |
| **Type A** | Pure oesophageal atresia without any fistula. | 6–8% |
| **Type B** | Upper oesophageal fistula with distal atresia. | Rare |
| **Type C** | Upper pouch atresia with a distal tracheo-oesophageal fistula. | ~85% (Most common) |
| **Type D** | Upper and lower pouch fistulae. | Rare |
| **Type E** | 'H' type (or N type) fistula without oesophageal atresia. | 3–5% |
| **Type F/G** | Oesophageal stenosis and membranous atresia. | Rare |

> [!warning] Diagram Alert
> Flowchart or line drawing illustrating the Gross Classification (Types A through E) of Tracheo-oesophageal fistula and Oesophageal atresia

### Clinical Features
*   **Early Postnatal Signs**: The neonate typically presents with excessive salivation, and bubbly oral secretions (frothing) out of the mouth and nose immediately after birth.
*   **Feeding Difficulties**: Any attempts at feeding result in severe choking, coughing, and episodes of [[Cyanosis in newborn|cyanosis]].
*   **Abdominal Findings**: 
    *   *With distal fistula (Type C)*: Marked abdominal distension develops rapidly because the mechanical ventilation or crying forces air from the trachea directly into the stomach. 
    *   *Without distal fistula (Pure EA)*: The abdomen appears abnormally flat or scaphoid because no air can enter the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 
*   **H-Type Fistula Presentation**: May evade early diagnosis; presents slightly later in infants who cough or choke primarily during feeds and suffer from recurrent [[aspiration pneumonia]].

### Associated Anomalies
Tracheo-oesophageal fistula is frequently associated with other congenital malformations, involving nearly every organ system (present in 20-30% of patients). 

*Mnemonic for Associated Anomalies:*
Remember **VACTERL sequence**:
*   **V** - Vertebral anomalies
*   **A** - Anorectal malformations (e.g., imperforate anus)
*   **C** - Cardiovascular anomalies (e.g., [[ventricular septal defect]], [[patent ductus arteriosus]], right aortic arch)
*   **T** - Tracheo-oesophageal fistula
*   **E** - Oesophageal atresia
*   **R** - Renal anomalies (e.g., hydronephrosis, renal agenesis)
*   **L** - Limb defects (e.g., radial limb defects)

*Other Associations*: CHARGE syndrome (Coloboma, Heart defects, Atresia choanae, Retardation of growth, Genitourinary anomalies, and Ear anomalies).

### Diagnosis
#### Antenatal Diagnosis
*   **Fetal Ultrasound**: Often shows [[polyhydramnios]] (due to impaired fetal swallowing of amniotic fluid) and a small, or entirely absent, gastric bubble.

#### Postnatal Diagnosis
*   **Clinical test**: Inability to pass a firm, wide-bore nasogastric tube (at least 8 French) into the stomach. The tube typically coils in the proximal oesophageal pouch and arrests at about 10 cm from the alveolar margin.
*   **Imaging (Babygram)**: An X-ray covering the neck, chest, and abdomen. 
    *   The radio-opaque catheter can be seen coiled in the upper pouch. 
    *   Air insufflation (1-2 mL) through the catheter helps outline the upper pouch clearly.
    *   Presence of gas in the stomach or intestines confirms the presence of a concomitant distal tracheo-oesophageal fistula.
    *   Absence of abdominal gas points to pure oesophageal atresia.
*   *Note*: Contrast studies (barium swallow) are generally avoided due to the high risk of severe aspiration pneumonitis.
*   **Echocardiography**: Recommended preoperatively to rule out major [[congenital heart disease]] and define the aortic arch position.

### Management 
#### Preoperative Care
Surgery is not an immediate emergency; stabilizing the neonate and preventing aspiration is the main priority.
*   **Positioning**: Nurse the infant in a propped-up (supine or lateral head-up) posture to prevent reflux of gastric acid into the lungs via the fistula.
*   **Suctioning**: Place a Replogle tube (sump catheter) in the upper oesophageal pouch attached to continuous or intermittent low-pressure suction (<5 mmHg) to clear swallowed saliva and prevent "gas-steal".
*   **Supportive therapy**: Keep the baby nil per oral (NPO). Provide intravenous fluids and broad-spectrum antibiotics to manage or prevent [[pneumonia]]. 
*   Maintain thermoneutral environment and handle minimally to avoid [[hypothermia]].

#### Surgical Repair
*   The standard surgical approach is via a right posterolateral thoracotomy.
*   It involves an extrapleural dissection, identification of the lower pouch, and ligation and division of the tracheo-oesophageal fistula.
*   This is followed by a primary single-layer, end-to-end oesophageal anastomosis to connect the two ends of the oesophagus over a feeding tube.

#### Postoperative Care & Complications
*   **Early Complications**: 
    *   Anastomotic leak (can be minor/radiological or major leading to mediastinitis, empyema, or tension pneumothorax).
    *   Anastomotic stricture.
    *   Recurrent tracheo-oesophageal fistula.
*   **Late Complications**:
    *   [[Gastro-oesophageal reflux disease]] (GERD) – extremely common (50–70%), often requiring prokinetics, H2 blockers, or surgical fundoplication.
    *   Tracheomalacia leading to abnormal "TOF cough" and stridor.
    *   Swallowing incoordination/dysmotility.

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
