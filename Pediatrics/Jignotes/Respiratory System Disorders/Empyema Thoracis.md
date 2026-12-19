---
status: pending
tags: []
subject: Pediatrics
topic: Respiratory System Disorders
up: 328
---

# Empyema Thoracis

### Definition
Empyema thoracis is defined as the collection of pus within the pleural cavity. It most commonly arises as a complication of an underlying bacterial pneumonia that causes an initially sterile parapneumonic effusion to become infected. Less commonly, it can occur due to the rupture of a subdiaphragmatic abscess or [[liver abscess]] into the pleural space. 

### Etiology and Causative Organisms
The incidence of empyema is increasing, and it represents a significant cause of childhood morbidity.
*   **Most Common Agents**: 
    *   ***Streptococcus pneumoniae***: The overall most common bacterium responsible for pediatric empyema.
    *   ***[[Staphylococcus aureus]]***: A very common cause, particularly as a direct sequela of [[staphylococcal pneumonia]].
*   **Other Organisms**: Gram-negative bacilli, *[[Mycoplasma Pneumoniae|Mycoplasma]]*, and occasionally *[[Mycobacterium tuberculosis]]* (though tuberculous empyema is rare compared to typical tuberculous pleural effusion).

### Clinical Features
Patients generally present with a worsening or non-resolving clinical picture despite undergoing initial antibiotic therapy for [[pneumonia]].
*   **Systemic Signs**: 
    *   Persistent high [[fever]] (failure of fever to settle within 48 hours of starting antibiotics is a major red flag).
    *   Toxic appearance, lethargy, and malaise.
*   **Respiratory Signs**: 
    *   Cough and severe difficulty in breathing ([[Common Respiratory symptoms#Dyspnea|dyspnea]]).
    *   Decreased chest movement during respiration on the affected side.
    *   **Palpation/Percussion**: Stony dullness to percussion over the fluid collection.
    *   **Auscultation**: Reduced or absent air entry and diminished vocal resonance over the affected area.
*   **Rare Presentations**: 
    *   **Empyema necessitans**: The empyema may occasionally burrow through the chest wall, presenting as a pulsatile swelling over the chest.

> **Mnemonic for Empyema Presentation:** **PUS**
> *   **P**ersistent fever (despite antibiotics)
> *   **U**nwell / Toxic appearance
> *   **S**tony dullness and restricted chest movements

### Diagnostic Evaluation
A combination of laboratory, radiological, and pleural fluid analyses is required to confirm the diagnosis and guide intervention.

#### 1. Blood Investigations
*   **Complete blood count (CBC)**: Typically shows marked [[leukocytosis]] with a neutrophilic predominance.
*   **Inflammatory Markers**: Markedly elevated [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] (CRP).
*   **Blood cultures**: Must be drawn before initiating or changing intravenous antibiotics to isolate the causative organism.

#### 2. Radiological Imaging
> [!warning] Diagram Alert
> Flowchart detailing the imaging algorithm for a child with suspected empyema, moving from X-ray to Ultrasound, and CT scan for refractory cases
*   **Chest X-ray (CXR)**: Shows varying degrees of opacification. A large pleural collection may show a complete "white out" of one lung. Shift of the mediastinum to the opposite side and obliteration of the costophrenic angle are classic findings.
*   **[[Ultrasonography]] (USG) of the chest**: The preferred modality for evaluating the effusion. It helps assess the volume of fluid, detects fibrinous septations/loculations, identifies debris within the fluid, and safely guides chest drain insertion.
*   **[[Computed Tomographyscan|Computed Tomography]] (CT) scan**: Reserved for patients who fail to respond to initial treatment. It provides excellent anatomical detail of pleural thickening, severe loculated empyema, or underlying lung parenchymal complications like [[lung abscess]].

#### 3. Pleural Tap (Thoracocentesis)
Diagnostic and therapeutic withdrawal of fluid. 
*   **Macroscopic appearance**: Frank pus or turbid fluid.
*   **Biochemical analysis**: High protein content, low glucose levels.
*   **Microbiology**: Extremely high leukocyte count. Subjected to Gram stain and culture to isolate the pathogen.

### Management 
Controversy exists regarding the absolute best protocol (early surgery vs. conservative drain with fibrinolytics), but standard stepwise management involves the following modalities:

| Treatment Modality | Details & Clinical Indications |
| :--- | :--- |
| **Intravenous Antibiotics** | First-line management. Empiric therapy should cover *Streptococcus pneumoniae* (e.g., intravenous benzylpenicillin, amoxycillin, or cefotaxime). In areas where *Staphylococcus aureus* is prevalent, add cefuroxime or flucloxacillin. Course usually runs up to 4-6 weeks depending on clinical response. |
| **Intercostal Chest Drain** | Insertion of a chest tube (often under general anesthetic and USG guidance) connected to an underwater seal. Used for clinically significant collections causing respiratory compromise or persistent toxicity. |
| **Intrapleural Fibrinolytics** | Instillation of agents like urokinase or tissue plasminogen activator (tPA) through the chest drain. Helps break down fibrinous adhesions and loculations to facilitate complete drainage, preventing pleural thickening. |
| **Surgical Intervention** | Indicated if the lung fails to expand, fluid is highly loculated, or conservative measures fail. <br>• **Video-assisted thoracoscopic surgery (VATS)**: Used for early one-time drainage, clearing pus, and breaking down loculations.<br>• **Decortication**: Removal of the thickened, restrictive fibrous peel over the lung. Performed via VATS or open thoracotomy. |

### Prognosis
Despite the severity of the initial illness and the invasive nature of treatments (drains, fibrinolytics, or surgery), the long-term respiratory outlook and lung function recovery for pediatric patients with empyema thoracis is usually excellent.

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
