---
status: pending
tags: []
subject: Obstetrics
topic: Diseases Of The Fetus And The Newborn
up: 232
---

# Meconium Aspiration Syndrome

### Pathophysiology of Meconium Passage and Aspiration

Meconium is a sterile, dark green substance formed in the fetal intestines from cellular debris, lanugo hair, vernix caseosa, and glandular secretions, with its characteristic color derived from biliverdin. The passage of meconium in utero is generally a normal physiological process indicating fetal maturity, but it can quickly become an environmental hazard when associated with fetal acidemia or hypoxia. 

The classic sequence leading to Meconium Aspiration Syndrome (MAS) follows a vicious cycle of in utero stress:
1. **Placental insufficiency** leads to [[oligohydramnios]].
2. Reduced amniotic fluid volume increases the risk of **umbilical cord compression**.
3. Cord compression causes **fetal hypoxia**.
4. Hypoxia triggers a vagal response, leading to increased peristalsis, relaxation of the anal sphincter, and passage of thick meconium.
5. Severe hypoxia induces **gasping fetal respirations**, drawing the meconium-stained amniotic fluid deep into the tracheobronchial tree.

> [!warning] Diagram Alert
> Flowchart illustrating the vicious cycle from placental insufficiency and cord compression to fetal hypoxia, meconium passage, gasping respirations, and ultimate aspiration

Once aspirated, the meconium causes severe respiratory compromise through three primary mechanisms:
*   **Complete Airway Obstruction:** Leads to distal [[atelectasis]].
*   **Partial Airway Obstruction (Ball-Valve Effect):** Causes air trapping and hyperdistention of the alveoli, predisposing the neonate to barotrauma such as [[pneumothorax]], pneumomediastinum, and pneumopericardium.
*   **Alveolar Inflammation:** Meconium acts as a chemical irritant, inducing a severe chemical pneumonitis and predisposing the lungs to secondary bacterial infections.

### Clinical Features

The diagnosis of Meconium Aspiration Syndrome is heavily suspected clinically based on the sequence of events at birth. 
*   **Immediate Presentation:** The infant typically exhibits immediate onset of respiratory distress right at birth, accompanied by a history of meconium-stained amniotic fluid.
*   **Physical Signs:** 
    *   Tachypnea, retractions, grunting, and cyanosis.
    *   Bilateral rales and coarse crackles on lung auscultation.
    *   The infant may appear post-mature, with peeling skin, long nails, and yellow/green meconium staining on the skin, umbilical cord, and nail beds.
*   **Severity:** Manifestations can range from mild respiratory distress to severe [[hypoxia]], respiratory failure, and cardiovascular collapse.

### Diagnostic Evaluation

| Diagnostic Modality | Classic Findings |
| :--- | :--- |
| **Chest X-ray** | Hyperinflated lung fields with flattened diaphragms; coarse, streaky, linear densities; diffuse patchy infiltrates alternating with areas of expansion (hyperaeration). |
| **Arterial Blood Gas (ABG)** | Demonstrates hypoxemia, [[hypercapnia]], and severe [[metabolic acidosis]] or respiratory acidosis. |

### Resuscitation and Delivery Room Management

Guidelines for handling a neonate born through meconium-stained amniotic fluid emphasize evaluating the infant's vigor immediately at birth. Routine intrapartum suctioning of the oropharynx and nasopharynx on the perineum is **no longer recommended**, as it does not prevent MAS.

*   **Vigorous Infant:** Defined as having strong respiratory efforts, good muscle tone, and a heart rate > 100 beats per minute (bpm). These infants should *not* undergo routine tracheal suctioning, as this can injure the vocal cords. Standard warming and drying protocols apply.
*   **Depressed Infant:** If the infant is apneic, has poor muscle tone, or a heart rate < 100 bpm, immediate [[endotracheal intubation]] and suctioning of the trachea should be performed using a meconium aspirator with a negative pressure of 80–100 mm Hg to clear the airway below the glottis.

### Advanced Medical Management

Once stabilized in the delivery room, the neonate requires intensive care to manage the ongoing respiratory failure and secondary complications.

*   **Respiratory Support:** 
    *   Provide a liberal oxygen supply to prevent hypoxia.
    *   Mechanical ventilation is indicated if PO2 cannot be maintained above 50 mm Hg or if PCO2 rises above 50 mm Hg.
    *   Surfactant therapy or surfactant lavage may be beneficial to counteract surfactant inactivation by meconium.
    *   In extreme cases failing conventional ventilation, Extracorporeal membrane oxygenation (ECMO) may be deployed.
*   **Supportive Care:**
    *   Aggressive correction of [[acidosis]], [[Hypoglycemia in neonate|hypoglycemia]], and [[hypocalcemia]].
    *   Pulmonary toileting utilizing normal saline and suctioning through the endotracheal tube.
*   **Infection Control:** Since meconium provides an excellent medium for bacterial growth and induces chemical injury, broad-spectrum antibiotic coverage is highly recommended.
*   **Amnioinfusion:** Previously, [[Oligohydramnios#Amnioinfusion|amnioinfusion]] was used intrapartum to dilute thick meconium and prevent aspiration. However, recent large-scale trials and guidelines indicate that prophylactic amnioinfusion does not significantly reduce the incidence of MAS or perinatal death, primarily because the fetus often inhales the meconium prior to labor onset. 

### Major Complications 

Mortality from MAS has been reduced to <5% with modern intensive care, but survivors are at high risk for significant morbidity.
*   **Persistent Pulmonary Hypertension of the Newborn (PPHN):** Chronic in utero stress and hypoxia cause pulmonary vascular remodeling, maintaining high pulmonary vascular resistance and creating a right-to-left shunt. This severely worsens hypoxemia.
*   **Barotrauma:** High ventilatory pressures and the ball-valve air trapping mechanism frequently lead to air leaks, notably pneumothorax.
*   **Long-term Sequelae:** Infants are at high risk for developing bronchopulmonary dysplasia and chronic lung disease. High grades of hypoxic-ischemic insults also put the infant at risk for permanent neurological sequelae.

***

**Mnemonic to remember the Pathophysiology and Complications of MAS:**
**AIR TRAP**
**A** – **A**irway obstruction (ball-valve effect)
**I** – **I**nfection / **I**nflammation (chemical pneumonitis)
**R** – **R**espiratory distress
**T** – **T**achypnea
**R** – **R**ight-to-left shunt (Persistent Pulmonary Hypertension)
**A** – **A**telectasis
**P** – **P**neumothorax (barotrauma)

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
