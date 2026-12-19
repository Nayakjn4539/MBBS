---
status: pending
tags: []
subject: Radiology
topic: Chest
up: 87
---

# Radiology of Pneumothorax

# Radiology of Pneumothorax and Tension Pneumothorax

## Definition and Pathophysiology
A pneumothorax is defined as the abnormal accumulation of air between the parietal pleura (lining the chest wall) and the visceral pleura (lining the lung), usually arising from a lung injury or ruptured bleb. Because air is less dense than fluid and soft tissue, it has a natural tendency to rise to the highest possible point within the chest cavity based on the patient's positioning. 

## Aetiology and Associations

*To easily remember the broad causes of a pneumothorax, use the mnemonic* ***SPIT***:

*   **S** - **Spontaneous**:
    *   *Primary*: Most common in tall, thin males. Due to the rupture of subpleural blebs or bullae. Strongly associated with connective tissue disorders like Marfan syndrome and Loeys-Dietz syndrome.
    *   *Secondary*: Occurs as a complication of underlying lung disease. Common culprits include emphysema, cystic fibrosis, cystic lung diseases (e.g., Lymphangioleiomyomatosis [LAM], Langerhans Cell Histiocytosis [LCH]), Pneumocystis jirovecii pneumonia (PCP), and cystic lung metastases (such as osteosarcoma).
*   **P** - **Positive Pressure Ventilation**: A form of barotrauma where high intra-alveolar pressure forces air into the pleural space, especially common in ICU or neonatal settings.
*   **I** - **Iatrogenic**: Follows medical procedures such as chest aspiration, percutaneous lung biopsy, central venous line insertion, or pacemaker placement.
*   **T** - **Trauma**: Results from blunt or penetrating chest injuries. Frequently accompanied by rib fractures, haemothorax (blood in the pleural space), and surgical/subcutaneous emphysema.

## Imaging Modalities and Techniques

### 1. Chest Radiograph (CXR)
The standard chest radiograph remains the first-line investigation, but appearances change drastically based on patient positioning:
*   **Erect PA CXR**: The optimal view. Air rises to the apex of the lung. Taking the film during full **expiration** can sometimes make a small pneumothorax more visible; the lung volume decreases, but the volume of trapped pleural air remains constant, enhancing the contrast. 
*   **Supine AP CXR**: Commonly performed in trauma or ICU patients who cannot stand. Because the anterior and lateral costophrenic angles (sulci) become the highest points in a supine patient, air collects here rather than at the apex.
*   **Lateral Decubitus View**: Taken with a horizontal beam while the patient lies on their side (affected side uppermost). Air collects along the lateral chest wall. This is highly sensitive for detecting tiny amounts of air (<10 mL) and is particularly useful for infants or severely ill patients.

### 2. Computed Tomography (CT)
CT is the **Investigation of Choice (IOC)** and the gold standard for detecting air in the body. It easily identifies small, localized pneumothoraces, differentiates them from large emphysematous bullae, and detects underlying lung pathology.

### 3. Ultrasound (USG / eFAST / POCUS)
Point-of-care ultrasound is heavily utilized in emergency trauma settings and is highly sensitive for pneumothorax detection.

| Feature | Normal Lung Findings | Pneumothorax Findings |
| --- | --- | --- |
| **Pleural Movement** | Pleural sliding is visible with respiration. | Absence of pleural sliding. |
| **Artifacts** | **B-lines** (vertical comet-tail artifacts) are present. | **A-lines** (horizontal) are present; B-lines are completely absent. |
| **M-Mode** | **Seashore Sign**: Granular appearance below the pleural line (representing moving lung). | **Stratosphere / Barcode Sign**: Prominent parallel lines resembling a barcode due to lack of lung motion. |

## Key Radiological Signs of a Simple Pneumothorax

*   **The Visceral Pleural Line**: Seen as a very thin, sharp white line representing the visceral pleura separating the collapsed lung from the trapped air.
*   **Absent Vascular Markings**: The transradiant (abnormally black) crescent peripheral to the pleural line will be entirely devoid of branching white pulmonary blood vessels.
*   **Deep Sulcus Sign**: On a supine radiograph, the lateral costophrenic angle appears abnormally dark, deep, and hyperlucent as air pools in this non-dependent recess.
*   **Double Diaphragm / Continuous Diaphragm Sign**: Air dissecting inferiorly can outline the undersurface of the heart or create the illusion of a doubled diaphragm.

## Tension Pneumothorax: A Radiologic Emergency

### Pathophysiology
A tension pneumothorax develops when a lung injury creates a **one-way valve mechanism**. With every breath the patient takes, air is sucked into the pleural cavity during inspiration, but the valve closes during expiration, trapping the air. This causes a rapid, life-threatening increase in intrapleural pressure, eventually compressing the mediastinum, collapsing the contralateral lung, and obstructing venous return to the heart.

### Radiological Signs
*Do not wait for a radiograph to treat if clinical signs (hypoxia, tachycardia, hypotension) are obvious, but if imaged, look for:*
*   **Contralateral Mediastinal Shift**: The heart and trachea are pushed aggressively away from the affected black hemithorax.
*   **Diaphragmatic Depression/Inversion**: The ipsilateral hemidiaphragm is pushed downward or completely inverted. This is one of the most reliable radiological signs of tension.
*   **Overexpansion of the Rib Cage**: The affected side of the thorax may appear bulged or larger.
*   **Medial Lung Compression**: The lung is squashed medially against the mediastinum and may even herniate across the superior mediastinum to the opposite side.

### Management (Radiological Correlation)
This condition demands immediate decompression before a formal intercostal drain (ICD) is placed.
*   **Needle Thoracentesis**: A wide-bore needle is inserted to immediately relieve the "tension" component, bringing intrapleural pressure back to zero. 
    *   *Adults*: 5th intercostal space, anterior to the mid-axillary line.
    *   *Children*: 2nd intercostal space, mid-clavicular line.
*   **Post-Decompression Note**: Rapid re-expansion of the lung following tension relief can occasionally lead to *re-expansion pulmonary oedema*, characterized by unilateral consolidation that clears within a few days.

## Comparison: Simple vs. Tension Pneumothorax

| Feature | Simple Pneumothorax | Tension Pneumothorax |
| --- | --- | --- |
| **Intrapleural Pressure** | Equal to or slightly less than atmospheric. | Positively pressurized (greater than atmospheric). |
| **Mediastinal Shift** | None or minimal. | Significant displacement to the contralateral side. |
| **Diaphragm Position** | Normal or slightly lower. | Markedly depressed or completely inverted. |
| **Clinical Status** | Mild to moderate breathlessness, stable vitals. | Hypoxia, hypotension, tachycardia, raised JVP. |
| **Immediate Action** | Observe, aspirate, or standard chest tube. | Emergency needle decompression. |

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
