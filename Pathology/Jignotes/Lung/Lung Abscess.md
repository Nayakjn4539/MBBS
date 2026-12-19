---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 539
---

# Lung Abscess

### Definition

A Lung abscess is a localized area of [[suppurative inflammation]] within the pulmonary parenchyma that results in the liquefactive necrosis and destruction of the lung tissue, leading to the formation of one or more cavities containing purulent exudate (pus).

---

### Etiopathogenesis

The development of a lung abscess is predominantly caused by pyogenic (pus-forming) bacteria. The condition is often polymicrobial, involving a mix of anaerobic and aerobic organisms. 

#### Causative Organisms
*   **Anaerobes:** Most common isolates include *Bacteroides*, *Fusobacterium*, and anaerobic streptococci (*Peptostreptococcus*). These are typically part of the normal oral microbiota.
*   **Aerobes:** *[[Staphylococcus aureus]]*, *Klebsiella pneumoniae*, and *[[Streptococcus pyogenes]]*. 
*   **Fungi and Parasites:** Occasionally, opportunistic infections like *[[Aspergillus]]*, *[[Mucormycosis|Mucor]]*, or parasitic infections like *[[Entamoeba histolytica]]* can lead to abscess formation, particularly in immunocompromised hosts.

#### Mechanisms of Infection
The seeding of pyogenic organisms into the lungs occurs via several well-defined routes:

1.  **Aspiration of Infective Material (Primary Lung Abscess):** 
    *   The most frequent cause. Occurs due to aspiration of oral or gastric secretions during periods of altered consciousness (e.g., alcoholism, coma, anaesthesia, or seizures).
    *   If vegetable matter is aspirated, it can provoke a prominent granulomatous reaction featuring foreign body giant cells.
2.  **Preceding Pulmonary Infection (Secondary Lung Abscess):**
    *   Post-pneumonic abscesses frequently follow bronchopneumonia or lobar pneumonia. 
    *   *Staphylococcus aureus* and *Klebsiella pneumoniae* are notoriously destructive, frequently tearing down alveolar walls and healing with scar formation.
3.  **Septic Embolism (Pyaemia):**
    *   Infected emboli from distant sites lodge in the pulmonary circulation.
    *   Commonly associated with right-sided infective endocarditis, [[deep vein thrombosis]], or pelvic infections.
4.  **Bronchial Obstruction (Neoplasia):**
    *   Primary or metastatic bronchogenic carcinoma can obstruct a bronchus, leading to impaired clearance of secretions and secondary bacterial infection distal to the block.
5.  **Direct Penetration or Extension:**
    *   Trauma to the lungs (e.g., stab wounds) or direct extension from a neighboring infection (e.g., [[amoebic liver abscess]] rupturing through the diaphragm).

**Mnemonic to remember mechanisms:** **A S P E N**
*   **A**spiration (Most common)
*   **S**eptic emboli/Pyaemia
*   **P**neumonia (Post-pneumonic)
*   **E**xtension from adjacent organs
*   **N**eoplasia (Bronchial obstruction)

---

### Morphological Features

> [!warning] Diagram Alert
> Gross and microscopic illustration comparing an acute lung abscess with poorly defined margins versus a chronic lung abscess with a thick fibrocollagenous wall

#### Gross Pathology
The macroscopic appearance depends heavily on the etiology and the duration of the condition.
*   **Number and Size:** May be solitary (typical of aspiration) or multiple (typical of pyaemic abscesses or bronchopneumonia). They range from a few millimeters to massive cavities measuring **5 to 6 cm in diameter**.
*   **Location:** Aspiration abscesses are classically located in the dependent portions of the lungs, especially the apical segment of the right lower lobe or the posterior segment of the right upper lobe (due to the wider, more vertical right main bronchus).
*   **Acute Stage:** Presents as a poorly-defined, ragged cavity filled with foul-smelling, yellow-green or brownish purulent exudate and necrotic debris. The surrounding lung parenchyma shows acute pneumonic consolidation.
*   **Chronic Stage:** The central cavity becomes more well-defined as it is walled off by progressive fibrosis, resulting in a thick, tough, grey-white fibrous wall.

#### Microscopic Pathology
*   **Cavity Core:** Shows massive liquefactive necrosis composed of necrotic [[Functions of Blood|leukocytes]] (forming pus), amorphous tissue debris, and masses of bacteria.
*   **Abscess Wall:** 
    *   *Acute phase:* The cavity is surrounded by a dense infiltrate of preserved [[Leukocyte Classification#Neutrophils|neutrophils]], marked vascular congestion, and interstitial oedema.
    *   *Chronic phase:* The acute inflammatory infiltrate is gradually replaced by chronic inflammatory cells, predominantly [[macrophages]], [[lymphocytes]], and plasma cells. Many macrophages contain phagocytosed cellular debris.
    *   *Healing phase:* Substantial fibroblastic proliferation takes place at the periphery, laying down a highly vascularized granulation tissue that eventually matures into a dense fibrocollagenous wall.

#### Table: Acute vs. Chronic Lung Abscess
| Feature | Acute Lung Abscess | Chronic Lung Abscess |
| :--- | :--- | :--- |
| **Gross Margin** | Poorly-defined, ragged and irregular | Well-defined, firm and distinct |
| **Surrounding Tissue** | Extensive acute pneumonic consolidation | Variable, often contracted due to scarring |
| **Predominant Cells** | Neutrophils | Macrophages, Lymphocytes, Plasma cells |
| **Wall Composition** | Fibrin, necrotic debris, acute inflammation | Granulation tissue and Fibrocollagenous wall |

---

### Clinical Features

Patients generally present with a history of preceding illness (e.g., aspiration event or pneumonia) followed by:
*   Fever, shaking chills, and malaise.
*   Prominent cough with copious amounts of foul-smelling, purulent sputum (especially characteristic of anaerobic infections).
*   [[Haemoptysis]] (blood-tinged sputum) due to erosion of blood vessels in the abscess wall.
*   Pleuritic chest pain (if the overlying pleura is involved).
*   Marked neutrophilic leucocytosis on blood evaluation.
*   Radiology (Chest X-ray) often reveals a cavitary lesion with a characteristic **air-fluid level**.

---

### Complications

If left untreated or improperly managed, a lung abscess can lead to severe and life-threatening complications:
1.  **Empyema:** Rupture of the abscess into the pleural cavity.
2.  **Bronchopleural fistula:** Abnormal communication between the bronchial tree and pleural space.
3.  **Massive Haemoptysis:** From the erosion of a major pulmonary vessel.
4.  **Metastatic Abscesses:** Embolization of infected material to distant sites, most notably causing brain abscesses or [[suppurative arthritis]].
5.  **Secondary amyloidosis:** Seen in long-standing, chronic suppurative cases (AA type amyloid).
6.  **Cor pulmonale:** Right heart failure resulting from extensive pulmonary fibrosis and destruction of the pulmonary vascular bed.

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
