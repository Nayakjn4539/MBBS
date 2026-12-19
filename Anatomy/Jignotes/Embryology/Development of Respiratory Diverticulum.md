---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 233
---

# Development of Respiratory Diverticulum

### Origin and Time of Appearance
The development of the respiratory system begins as a median outpouching known as the respiratory diverticulum (or laryngotracheal diverticulum). 
*   **Timing:** It first appears during the **4th week** of intrauterine life (IUL).
*   **Location:** It arises from the ventral wall of the pharyngeal part of the foregut, situated just caudal to the hypobranchial eminence (which later forms the epiglottis).
*   **Initial Grooving:** It begins as a slit-like depression called the laryngotracheal groove. 

### Separation from the Foregut
As the respiratory diverticulum elongates in a caudal direction, it must separate from the primitive gut tube (the future esophagus).
1.  **Formation of Folds:** Two lateral folds, known as the tracheoesophageal folds, grow medially from the margins of the laryngotracheal groove.
2.  **Fusion of Folds:** These folds fuse in a caudocranial direction to form a coronally oriented partition called the tracheoesophageal septum.
3.  **Partitioning:** The septum successfully divides the foregut into a ventral portion (the laryngotracheal tube) and a dorsal portion (the esophagus).
4.  **Persistent Communication:** The cranial part of the respiratory primordium maintains communication with the pharynx through a sagittal slit known as the laryngeal inlet (or furcula of His).

> [!warning] Diagram Alert
> cross-sectional and sagittal views showing the formation of the tracheoesophageal septum separating the ventral respiratory diverticulum from the dorsal foregut

### Derivatives of Germ Layers
The development of the respiratory system relies on a highly coordinated epithelial-mesenchymal interaction.

| Germ Layer Source | Specific Derivatives |
| :--- | :--- |
| **Endoderm** | Lining epithelium and glands of the [[larynx]], [[trachea]], bronchi, bronchioles, and pulmonary [[alveoli]]. |
| **Splanchnopleuric mesoderm** | Cartilages, smooth muscle, and connective tissue framework of the entire respiratory tract, as well as the visceral pleura. |

### Branching Morphogenesis
The free caudal end of the respiratory diverticulum grows downward into the thorax and bifurcates to form the right and left lung buds (primary bronchial buds). 
*   **Right Lung Bud:** Wider, shorter, and oriented more vertically (in line with the trachea). It divides into three secondary bronchi (lobar bronchi).
*   **Left Lung Bud:** Narrower and oriented more transversely. It divides into two secondary bronchi.
*   These further subdivide into segmental bronchi during the 7th week, establishing the primordia of the [[bronchopulmonary segments]].

### Stages of Lung Maturation
The continued branching of the respiratory diverticulum and maturation of the lung parenchyma is divided into distinct histological phases:

*   **Pseudoglandular Stage (6–16 weeks):** The lung resembles an exocrine gland. Branching occurs up to the terminal bronchioles. Respiration is *not possible*.
*   **Canalicular Stage (17–26 weeks):** Formation of respiratory bronchioles and alveolar ducts. Increased vascularization. Type II pneumocytes begin to appear.
*   **Saccular Stage (27 weeks to full term):** Formation of terminal sacs (primitive alveoli). Surfactant production ramps up, making survival possible for premature infants.
*   **Alveolar Stage (late fetal to 8 years):** Mature alveoli form with extremely thin alveolocapillary membranes for optimal gas exchange.

**Mnemonic to remember the stages of lung development:**
**E**very **P**ulmonologist **C**an **S**ee **A**lveoli 
(*Embryonic, Pseudoglandular, Canalicular, Saccular, Alveolar*)

### Molecular Regulation
The induction, growth, and branching of the respiratory diverticulum are strictly regulated by specific signaling molecules:
*   **Retinoic Acid:** Upregulates transcription factors in the adjacent mesoderm, which is essential for lung bud outgrowth.
*   **TBX4:** A transcription factor expressed in the endoderm, critical for the formation of the diverticulum and continued lung growth.
*   **Fibroblast Growth Factors (FGF):** Mediate the crucial epithelial-mesenchymal interaction driving the dichotomous branching of the bronchial tree.

### Clinical Anatomy & Congenital Anomalies

*   **Tracheoesophageal Fistula (TEF):** The most common anomaly, resulting from the defective formation of the tracheoesophageal septum. It often presents with esophageal atresia. The infant will exhibit choking, coughing, and cyanosis upon feeding, along with polyhydramnios prenatally.
*   **[[Respiratory Distress Syndrome]] (RDS):** Also known as hyaline membrane disease. Caused by an insufficiency of surfactant production by Type II pneumocytes in premature infants, leading to alveolar collapse during expiration. 
*   **Agenesis of Trachea:** A rare condition where the trachea fails to develop; the bronchi may arise from a blind bifurcation or directly from the esophagus.
*   **Ectopic Lung (Extrathoracic Lung):** Lung tissue arises abnormally directly from the trachea or esophagus due to aberrant supernumerary respiratory buds originating from the foregut.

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
