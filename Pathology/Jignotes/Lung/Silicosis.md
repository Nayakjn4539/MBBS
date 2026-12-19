---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 525
---

# Silicosis

## Definition and Etiology
Silicosis is a common and highly fibrogenic form of occupational [[pneumoconiosis]] caused by the prolonged inhalation of fine silica dust, most often in the form of crystalline quartz. 
* **Occupational Exposure:** Seen in workers engaged in sandblasting, metal grinding, stone cutting, mining, and glass manufacturing.

## Pathogenesis
The formation of a silicotic nodule is a chronic and repetitive process driven by macrophage injury and fibroblast activation.
1. **Inhalation:** Silica particles of optimal fibrogenic size (0.5 to 5 μm) reach the distal [[alveoli]].
2. **Phagocytosis:** The particles are engulfed by alveolar macrophages.
3. **Macrophage Injury:** Silica is highly toxic to the phagolysosomal membrane. The [[macrophages]] undergo [[Tissue Necrosis\|necrosis]] and release their lysosomal enzymes, reactive oxygen species, and fibrogenic cytokines (e.g., [[Cytokines|IL-1]], TNF, fibronectin).
4. **Vicious Cycle:** The dead macrophages release the ingested silica particles back into the alveolar space, which are then phagocytosed by a new wave of macrophages, setting up a repetitive cycle of [[Phagocytosis|phagocytosis]] and necrosis.
5. **Fibrogenesis:** The released fibrogenic factors stimulate [[Scleroderma\|fibroblasts]] to deposit excessive amounts of [[Alveolar-Capillary Membrane|collagen]], eventually forming the characteristic silicotic nodule.
6. **Lymphatic Spread:** Some silica-laden macrophages travel via lymphatics to the regional lymph nodes and pleura, spreading the fibrotic process.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of silicosis from silica inhalation to macrophage necrosis and silicotic nodule formation

## Morphologic Features

### Gross Pathology
* **Nodules:** The chronic silicotic lung is studded with well-circumscribed, hard, fibrotic nodules (1 to 5 mm in diameter).
* **Location:** Initially and predominantly located in the **upper zones** of the lungs.
* **Coalescence:** As the disease progresses, nodules may merge to form large, hard fibrous scars.
* **Pleura:** Grossly thickened and adherent to the chest wall, often with visible subpleural nodules.
* **Lymph Nodes:** Enlargement of hilar lymph nodes and mediastinal lymph nodes, which typically develop a rim of calcification.
* **Cavitation:** Nodules may undergo ischaemic necrosis or be complicated by superimposed [[tuberculosis]], leading to cavitation.

### Microscopic Features (Histopathology)
* **Silicotic Nodule:** The hallmark microscopic lesion consists of two main zones:
  * **Central Zone:** Composed of acellular, hyalinised material containing a variable amount of black coal dust or silica dust.
  * **Peripheral Zone:** Surrounded by concentric laminations of collagen (often described as having a whorled appearance) and an outer cellular rim of active fibroblasts, dust-laden macrophages, [[lymphocytes]], and plasma cells.
* **Polarising Microscopy:** The nodules have cleft-like spaces between the collagen lamellae. Under polarising light, numerous bright, birefringent particles of silica can be identified.
* **Adjacent Tissue:** The intervening lung parenchyma often displays compensatory emphysema or hyperinflation.

## Clinical and Radiological Findings
* **Clinical Course:** Usually presents after decades of exposure. Patients develop slowly progressive dyspnoea, a dry cough, and restricted lung expansion.
* **Chest X-ray:** 
  * Characterised by fine nodular opacities in the upper lobes.
  * **Pathognomonic sign:** **Egg-shell calcification** in the hilar lymph nodes (thin rims of calcification at the periphery of the lymph nodes).

## Variants of Silicosis
| Type of Silicosis | Key Characteristics |
|---|---|
| **Simple (Chronic) Silicosis** | The most common form; classic silicotic nodules; develops after decades of low-level exposure. |
| **Complicated Silicosis** | Also known as Progressive Massive Fibrosis; adjacent nodules coalesce into large fibrotic masses (>1 cm), causing severe pulmonary dysfunction. |
| **Acute Silicosis** | Rare; results from massive exposure to fine dust over a few months to years. Alveoli fill with a lipid-rich proteinaceous exudate, histologically resembling alveolar proteinosis. |

## Complications and Associations
* **Tuberculosis (Silicotuberculosis):** Inhaled silica impairs cell-mediated immunity and macrophage function, making patients highly susceptible to [[Mycobacterium tuberculosis]]. 
* **Caplan's syndrome (Rheumatoid pneumoconiosis):** Coexistence of [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] and pneumoconiosis. Manifests as rapidly developing lung nodules with central necrosis surrounded by palisading macrophages.
* **Cor pulmonale:** Extensive lung fibrosis leads to [[pulmonary hypertension]] and eventual right-sided heart failure.
* **Bronchogenic carcinoma:** Crystalline silica is considered a human carcinogen, increasing the risk of lung cancer.

> **Mnemonic for Silicosis Features: "SILICA"**
> **S** - **S**ilicotic nodules (concentric whorled collagen)
> **I** - **I**ncreased risk of TB (tuberculosis)
> **L** - **L**ymph node involvement (**Egg-shell calcification**)
> **I** - **I**nhalation of crystalline quartz
> **C** - **C**aplan's syndrome association
> **A** - **A**pex (Upper lobe) predominance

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
