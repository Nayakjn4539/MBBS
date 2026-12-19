---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 148
---

# Diaphragmatic Hernia in neonate

### Congenital Diaphragmatic Hernia (CDH)

**Definition and Embryology**
Congenital diaphragmatic hernia is a structural defect in the diaphragm that allows intra-abdominal contents to protrude into the thoracic cavity. It occurs due to the failure of closure of the pleuroperitoneal canal at the end of the embryonic period, generally between 8 and 10 weeks of gestation. The presence of abdominal viscera in the chest impairs normal lung development, leading to the hallmark pathophysiological features of pulmonary hypoplasia and [[pulmonary hypertension]]. 

**Types of Diaphragmatic Hernia**

| Feature | Bochdalek hernia | Morgagni hernia |
| :--- | :--- | :--- |
| **Location** | Posterolateral defect | Anteromedial defect |
| **Frequency** | Most common (approx. 85%) | Less common |
| **Affected Side** | Predominantly left-sided | Usually right-sided |
| **Presentation Age** | Usually presents at birth or in the early neonatal period | Often presents later in life |

> [!warning] Diagram Alert
> anatomical locations of bochdalek and morgagni hernias on the diaphragm

**Clinical Manifestations**
The clinical presentation heavily depends on the degree of pulmonary hypoplasia and pulmonary hypertension. 
*   **Respiratory Distress**: Manifests immediately or within the first few hours after birth with tachypnea, grunting, chest retractions, and [[Cyanosis in newborn|cyanosis]].
*   **Abdominal Findings**: The abdomen appears classically flat or sunken, clinically described as a scaphoid abdomen.
*   **Chest Findings**: The chest may appear barrel-shaped or present as a funnel chest. Auscultation reveals decreased air entry on the affected side and the abnormal presence of bowel sounds in the chest cavity.
*   **Cardiac Signs**: Mediastinal shift occurs away from the hernia, leading to displaced heart sounds (e.g., heart sounds heard clearly on the right side in a standard left-sided hernia).

*Mnemonic to remember CDH presentation and immediate care: **HERNIA***
*   **H**eart sounds shifted (due to mediastinal shift)
*   **E**mpty/scaphoid abdomen
*   **R**espiratory distress at birth
*   **N**asogastric tube needed immediately (for decompression)
*   **I**ntestines in the thoracic cavity
*   **A**bsolute contraindication to bag and mask ventilation

**Diagnostic Evaluation**

**1. Antenatal Diagnosis:**
*   Often suspected on routine prenatal [[ultrasonography]] which demonstrates fluid-filled bowel loops in the thorax, an absent stomach or viscera in the abdomen, and [[polyhydramnios]] (present in 80% of affected pregnancies).
*   Associated anomalies, particularly [[congenital heart disease]] (e.g., hypoplastic heart, atrial septal defect), should be actively searched for as they heavily influence hemodynamic stability and outcome.

**2. Postnatal Diagnosis:**
*   **Chest radiograph**: This is the definitive diagnostic tool. It shows abnormal air-filled bowel loops in the hemithorax, an absent diaphragm shadow on the affected side, and contralateral mediastinal shift.
*   **Nasogastric tube placement**: Passing a radiopaque feeding tube prior to the X-ray helps confidently confirm the location of the gastric bubble within the chest.

> [!warning] Diagram Alert
> chest x-ray of a neonate showing air-filled bowel loops in the left hemithorax with rightward mediastinal shift and a scaphoid abdomen

**Prognostic Factors**
Survival and long-term morbidity are predicted by several antenatal and postnatal markers.

| Prognostic Indicator | Good Prognosis | Poor Prognosis |
| :--- | :--- | :--- |
| **Lung-to-head circumference ratio** | > 1.5 (approaches 100% survival) | < 1.0 (ratio < 0.6 has 0% survival) |
| **Liver Position** | Intra-abdominal | Herniation of the left lobe of the liver into the thorax |
| **Gestational Age at Diagnosis** | Late third trimester | < 24 weeks gestation |
| **Cardiac Anatomy** | Normal proportions | Fetal cardiac ventricular disproportion |
| **Pulmonary Hemodynamics** | Normal vascular transition | Severe persistent pulmonary hypertension of the newborn |

**Management Principles**

**1. Delivery Room Resuscitation:**
*   **Avoid Bag and Mask Ventilation**: Bag and mask ventilation is an **absolute contraindication** in suspected CDH. It forcefully drives air into the esophagus and inflates the herniated bowel loops, which catastrophically increases compression on the already hypoplastic lungs.
*   **Immediate Intubation**: Secure the airway early using [[endotracheal intubation]] and provide mechanical ventilation to expand the lungs safely.
*   **Gastrointestinal Decompression**: Promptly insert a large-bore orogastric tube or nasogastric tube and leave it open or apply continuous suction to decompress the stomach and intestines, reducing lung compression.

**2. Medical Stabilization in the NICU:**
*   CDH is recognized as a physiological emergency, NOT a surgical emergency. The primary goal is to stabilize pulmonary hemodynamics before any operative repair is attempted.
*   **Ventilator Strategies**: Utilize advanced modalities like high frequency ventilation, allow permissive hypercapnia, and strictly avoid high pressures that cause barotrauma.
*   **Managing Pulmonary Hypertension**: The management of pulmonary hypertension is critical to survival. Employ pulmonary vasodilators such as inhaled nitric oxide. If unavailable, other agents like sildenafil, [[prostacyclin]], or magnesium sulphate can be considered.
*   **Extracorporeal membrane oxygenation**: Offered pre-operatively or post-operatively for infants with severe, refractory respiratory failure who have a very high mortality risk.

**3. Surgical Management:**
*   **Postnatal Surgery**: Deferred until the neonate's cardiorespiratory status is fully stabilized. A transabdominal surgical route is most commonly used because it allows easier reduction of the viscera, accurate visualization of associated intestinal anomalies like [[malrotation]], and manual stretching of the abdominal wall to construct a silo if needed. A right-sided defect featuring only liver herniation may utilize a thoracotomy approach.
*   **Fetal Surgery**: In highly selected cases with a dismal prognosis diagnosed before 24 weeks, experimental interventions such as in utero repair or in utero tracheal ligation may be utilized to trap lung fluid and promote lung growth.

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
