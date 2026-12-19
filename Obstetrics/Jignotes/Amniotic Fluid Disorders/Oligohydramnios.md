---
status: pending
tags: []
subject: Obstetrics
topic: Amniotic Fluid Disorders
up: 121
---

# Oligohydramnios

### Definition and Diagnostic Criteria
Oligohydramnios is a clinical condition characterized by an abnormally decreased volume of [[amniotic fluid]] during pregnancy. At term, it is generally defined as a total amniotic fluid volume of less than 200 mL.

The diagnosis is primarily established using obstetric ultrasonography through specific quantitative parameters:
*   **Absence of any measurable amniotic fluid pocket**
*   **Single Deepest Pocket (SDP):** Maximum vertical diameter of the amniotic fluid pocket is less than 2 cm.
*   **Amniotic Fluid Index (AFI):** Sum of the deepest vertical pockets from the four uterine quadrants is less than 5 cm.

*Note: Mild oligohydramnios is often idiopathic, whereas severe oligohydramnios is strongly associated with fetal renal anomalies.*

---

### Etiology and Causes

To easily remember the varied causes of oligohydramnios, use the following mnemonic: **"Dil Mein Ppaar"** (read as pyaar).

| Category | Letter | Specific Cause |
| :--- | :--- | :--- |
| **Dil** | **D** | **Drugs**: Use of prostaglandin synthetase inhibitors (e.g., [[indomethacin]]) and ACE inhibitors. |
| | **I** | **IUGR**: Intrauterine growth restriction (due to decreased fetal renal blood flow and lower urine output). |
| | **L** | **Leaking of fluid**: Secondary to invasive procedures like amniocentesis or chorionic villus sampling. |
| **Mein** | **M** | **Maternal conditions**: Systemic diseases such as [[chronic hypertension]] and [[preeclampsia]]. |
| **Ppaar** | **P** | **Post-term pregnancy**: Natural decline in amniotic fluid volume beyond 40 weeks. |
| | **P** | **PROM**: [[Premature Rupture of Membranes#Premature Rupture of Membranes\|Premature rupture of membranes]], the most common cause of fluid leakage. |
| | **a** | **Abruptio placentae**: Chronic placental abruption leading to uteroplacental insufficiency. |
| | **a** | **Amnion Nodosum** & **Anomaly**: Chromosomal anomalies such as triploidy. |
| | **r** | **Renal anomalies**: Fetal defects causing decreased urine production, such as renal agenesis or posterior urethral valve. |

---

### Fetal Complications and Associated Syndromes

Decreased amniotic fluid removes the protective cushioning around the fetus, restricting movement and leading to severe developmental and intrapartum complications.

#### 1. Intrapartum and Late Pregnancy Complications
*   **Cord compression:** Lack of fluid makes the umbilical cord highly vulnerable to compression during uterine contractions.
*   **Fetal distress:** Often presents as variable decelerations on cardiotocography.
*   **[[Meconium aspiration syndrome]]:** Thick meconium due to lack of diluting fluid, increasing the risk of severe neonatal respiratory distress.
*   **Musculoskeletal Deformities:** Such as club foot (congenital talipes equinovarus).

#### 2. Potter's Syndrome
A severe sequence of anomalies directly resulting from extreme oligohydramnios (often due to bilateral renal agenesis). 
*   **Fetal pulmonary hypoplasia:** The most lethal component, resulting from the inability of the fetus to inhale amniotic fluid for proper lung expansion and development.
*   **Typical Flat Facies:** Compression by the uterine wall causes flattened nose, low-set ears, prominent epicanthic folds, and micrognathia.

> [!warning] Diagram Alert
> drawing of potter syndrome facial features and lung hypoplasia

#### 3. Amniotic Band Syndrome
Occurs when severe oligohydramnios (often due to early premature rupture of membranes) leads to the entanglement of fetal parts in fibrous amniotic bands.
*   **Distal digit amputation:** Constriction of limbs or digits causing auto-amputation.
*   **Craniofacial abnormalities:** Asymmetric facial clefts or encephaloceles.

---

### Clinical Management 

Management relies heavily on the gestational age at diagnosis, severity, and the underlying etiology. 

#### Trimester-Wise Approach
1. **First Trimester:**
   *   Extensive counseling for the parents regarding poor prognosis if severe.
   *   Serial ultrasound scans to monitor progression.
2. **Second Trimester:**
   *   Rule out fetal congenital anomalies (especially renal architecture).
   *   Rule out preterm premature rupture of membranes.
   *   Serial ultrasound monitoring.
   *   Consider [[Oligohydramnios#Amnioinfusion|amnioinfusion]] for diagnostic or therapeutic reasons.
3. **Third Trimester:**
   *   **Maternal Hydration:** Encouraging oral or intravenous hydration can sometimes temporarily increase amniotic fluid volume.
   *   **Fetal Surveillance:** Serial monitoring using the biophysical profile and nonstress test.
   *   **Delivery:** If there is evidence of fetal compromise (e.g., absent or reversed end-diastolic flow on umbilical artery Doppler), or if the pregnancy reaches term (AFI < 5 cm is an indication for [[Amniotic Fluid Disorders|induction of labor]]).

> [!warning] Diagram Alert
> flowchart showing trimester wise management of oligohydramnios

---

### Amnioinfusion

Amnioinfusion is a specialized technique used to increase the intrauterine fluid volume by transcervical instillation of normal saline (typically 500 mL infused over 30 minutes at 37°C). 

**Indications for Amnioinfusion**
Mnemonic to remember indications: **PROM**

*   **P** - **Premature rupture of membranes**: Used as prophylaxis for cases of known oligohydramnios to prevent cord compression.
*   **R** - **Renal agenesis**: Used as a diagnostic tool to improve ultrasound visualization of fetal renal anatomy when fluid is absent.
*   **O** - **Oligohydramnios**: Relief of generic severe fluid deficiency to cushion the umbilical cord.
*   **M** - **Meconium wash**: Attempt to dilute thick meconium in cases of fetal distress to prevent aspiration (though routine prophylactic use for this specific indication is debated, it remains a cited use).

*Important Precaution:* Intrauterine resting pressure must be strictly monitored during the procedure and should not exceed 25 mm Hg to prevent uterine hypertonus or [[uterine rupture]].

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
