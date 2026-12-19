---
status: pending
tags: []
subject: Obstetrics
topic: Diseases Of The Fetus And The Newborn
up: 231
---

# Respiratory Distress Syndrome

### Pathophysiology of Respiratory Distress Syndrome
Respiratory Distress Syndrome (RDS), also known as Idiopathic respiratory distress syndrome or Hyaline Membrane Disease (HMD), is primarily caused by inadequate clearance of lung fluid, increased alveolar fluid content, and a lack or inhibition of surfactant function. The basic pathology results in a reduced surface area for gas exchange. 

*   **Surfactant Deficiency**: Normal fetal respiratory systems rely on Type II pneumocytes to secrete surfactants which prevent alveolar collapse. These surfactants are largely composed of [[glycerophospholipids]], specifically lecithin (such as dipalmitoylphosphatidylcholine). 
*   **Alveolar Collapse**: With inadequate surfactant, the alveoli remain unstable, and the low pressures naturally present cause them to collapse at end-expiration. 
*   **Hyaline Membrane Formation**: Pneumocyte nutrition is compromised by the resulting hypoxia and systemic hypotension. Consequently, protein-filled fluid leaks into the alveolar ducts, and the epithelial cells lining the ducts slough off and undergo ischemic necrosis. Hyaline membranes, which are composed of fibrin-rich protein and cellular debris, subsequently line the dilated alveoli and terminal bronchioles. When stained with Hematoxylin-Eosin, these membranes appear amorphous and eosinophilic, resembling hyaline cartilage—giving the condition its alternate name.
*   **Shunting**: The partial persistence of the [[fetal circulation]] alongside hypoxia can lead to [[pulmonary hypertension]] and a relative right-to-left intrapulmonary shunt.

### Risk Factors and Etiology
While heavily associated with preterm infants, Respiratory Distress Syndrome can also affect term infants.

**Maternal and Fetal Risk Factors:**
*   Prematurity (incidence drastically increases with lower gestational age).
*   Maternal diabetes.
*   Maternal asthma.
*   Male gender and White race are independent risk factors.
*   Mutations in the genes encoding for surfactant protein synthesis.

**Causes in Term Infants:**
In full-term neonates, RDS is less commonly due to raw surfactant deficiency and more frequently tied to secondary causes. 
*   Perinatal infection and sepsis syndrome (approx. 50% of term cases).
*   Elective cesarean delivery (approx. 27% of term cases).
*   Severe [[perinatal asphyxia]] (approx. 10%).
*   [[Meconium aspiration syndrome]] (approx. 7%).

*Mnemonic for Risk Factors:* **P**reemies **M**ake **C**ompromised **A**lveoli **S**eek **D**istress
(**P**rematurity, **M**ale gender, **C**esarean delivery, **A**sthma (maternal), **S**epsis/infection, **D**iabetes (maternal))

### Clinical Features
The clinical course of RDS is characterized by progressive respiratory insufficiency. The hallmark signs of RDS in the newborn include:
*   Tachypnea
*   Use of accessory respiratory muscles resulting in prominent chest wall retractions (intercostal, subxiphoid, and subcostal)
*   Expiratory grunting
*   Nostril flaring
*   Cyanosis (due to right-to-left intrapulmonary shunting)
*   Poor peripheral circulation and systemic hypotension

### Diagnosis
Diagnosis is made on the basis of the clinical presentation and confirmatory radiological imaging. 

> [!warning] Diagram Alert
> Anteroposterior chest radiograph of a neonate demonstrating the classic reticulogranular ground-glass appearance and air bronchograms characteristic of RDS

| Diagnostic Modality | Findings in RDS |
| :--- | :--- |
| **Clinical Assessment** | Early onset of respiratory distress, grunting, tachypnea, and cyanosis. |
| **Chest X-ray** | Reveals a diffuse reticulogranular ground-glass appearance (infiltrate) and a highly visible air-filled tracheobronchial tree known as an air bronchogram. |
| **Blood Gas Analysis** | Demonstrates severe hypoxemia, accompanied by both [[metabolic acidosis]] and [[respiratory acidosis]]. |

### Prevention
Prevention primarily revolves around avoiding preterm birth and accelerating pulmonary maturity in cases of anticipated early delivery. 
*   Administration of antenatal corticosteroids to the mother induces fetal production of surfactant and significantly lowers the incidence of RDS in preterm neonates (before 34 weeks of gestation).
*   *Dosage*: Betamethasone (12 mg IM, 2 doses 24 hours apart) is the drug of choice, or [[Dexamethasone]] (6 mg IM, 4 doses 12 hours apart).
*   *Note*: There is no evidence that antenatal maternal corticosteroid treatment enhances surfactant synthesis in late preterm fetuses.

### Management and Treatment
The overarching principles of management in HMD/RDS are: (i) Prevent hypoxia and acidosis; (ii) Maintain fluid balance; (iii) Prevent atelectasis and pulmonary edema; (iv) Avoid lung injury (barotrauma) and infection. 

*   **General Care**: The neonate must be nursed in a neonatal intensive care unit (NICU) inside a warm incubator with high humidity to maintain a neutral thermal condition.
*   **Airway Clearance**: The air passage must be cleaned periodically using endotracheal suction.
*   **Oxygen Therapy**: Adequate warmed and humidified [[oxygen therapy]] is administered at concentrations of 35–40% under positive pressure via [[endotracheal intubation]] to relieve [[hypoxia]] and [[acidosis]].
*   **Positive Pressure Support**: If the arterial oxygen tension (PO2) cannot be maintained above 50 mm Hg, the application of Continuous positive airway pressure (CPAP) at 5–8 cm of water is indicated.
*   **Mechanical Ventilation**: Used if the infant progresses to severe respiratory failure.
*   **Surfactant Replacement Therapy**: Direct replacement of surfactant by insufflation (or lavage) is highly beneficial and often combined with mechanical ventilation.

### Complications
Acute and delayed complications frequently arise due to the disease process itself, as well as the mechanical interventions (like barotrauma) required to keep the neonate alive.

**Acute Complications:**
*   Infection / Sepsis.
*   Air leaks, particularly [[pneumothorax]] (due to barotrauma).
*   Persistent [[patent ductus arteriosus]] (PDA).
*   Intraventricular hemorrhage.
*   Pulmonary hemorrhage.

**Delayed Complications:**
*   Bronchopulmonary dysplasia.
*   Retrolental fibroplasia.
*   Long-term neurological abnormalities.

### Prognosis
While approximately one-third of babies with severe disease historically succumbed, modern interventions have vastly improved outcomes. In mild cases where the infant exhibits good vigor and where acidosis and biochemical abnormalities are corrected effectively, the baby is highly likely to survive. Infants who recover generally suffer no untoward pulmonary effects in the long run.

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
