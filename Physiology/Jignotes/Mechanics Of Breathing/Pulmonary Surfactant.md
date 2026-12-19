---
status: pending
tags: []
subject: Physiology
topic: Mechanics Of Breathing
up: 536
---

# Pulmonary Surfactant

### Definition and Overview
Pulmonary Surfactant is a complex, surface tension-reducing agent that lines the interior of the [[alveoli]]. It is essential for reducing the effort required for breathing and preventing the lungs from collapsing during expiration.

### Synthesis and Metabolism
*   **Source:** Synthesized by Type II alveolar epithelial cells (also known as Type II pneumocytes). 
*   **Development:** Synthesis begins around **26–28 weeks of gestation**.
*   **Storage and Release:** It is stored intracellularly within specialized structures called lamellar bodies. It is secreted via exocytosis into the fluid lining the alveoli.
*   **Transformation:** Once released, the material from the lamellar bodies is converted into tubular myelin, which then unravels to form the active phospholipid surface film.
*   **Clearance:** Used surfactant is cleared via endocytosis by alveolar macrophages and recycled by Type II alveolar epithelial cells.

> [!warning] Diagram Alert
> Synthesis, exocytosis, and metabolism of pulmonary surfactant in a Type II alveolar epithelial cell showing lamellar bodies and tubular myelin

### Composition
The composition of pulmonary surfactant is predominantly lipid-based, which allows it to float on the aqueous alveolar lining.

| Component | Percentage | Key Constituents |
| :--- | :--- | :--- |
| **Lipids** | 90% | **Dipalmitoylphosphatidylcholine (DPPC)** (also known as Lecithin) is the major component. Includes minor amounts of [[Sphingomyelin]], Phosphatidylglycerol, and Cholesterol esters. |
| **Proteins** | 8–10% | Surfactant proteins: **SP-A, SP-B, SP-C, SP-D**. Also contains traces of [[Albumin]] and Secretory IgA. |
| **Carbohydrates & Ions** | 1–2% | Minor carbohydrate fraction and [[Calcium]]. |

> **Mnemonic for Surfactant Proteins:**
> *   **SP-A** and **SP-D**: **A**lveolar **D**efense (They act as immune opsonins).
> *   **SP-B** and **SP-C**: **B**reathing **C**ontrol (They are highly hydrophobic and essential for reducing surface tension).

### Functions of Pulmonary Surfactant
1.  **Reduction of Surface Tension:** Lowers the surface tension at the air-liquid interface of the alveoli, preventing alveolar collapse (atelectasis) during expiration.
2.  **Increased Lung Compliance:** By reducing surface tension, it makes the lungs easier to inflate, thus decreasing the work of breathing.
3.  **Innate Immunity:** The hydrophilic proteins **SP-A** and **SP-D** act as an opsonin. They coat inhaled bacteria and viruses, promoting bacterial phagocytosis by alveolar macrophages.
4.  **Prevention of Pulmonary Edema:** By keeping the surface tension low, it reduces the inward "suction" force that would otherwise draw fluid from the pulmonary capillaries into the alveolar spaces.

### Regulation of Surfactant Production
Various physiological and hormonal factors modulate the synthesis and secretion of surfactant. 

| Factors Increasing Production (↑) | Factors Decreasing Production (↓) |
| :--- | :--- |
| [[Cortisol]] / [[Glucocorticoids]] (Promotes fetal lung maturation) | High [[Insulin]] levels (Common in diabetic mothers, leading to delayed fetal lung maturity) |
| [[Thyroid hormones]] (T4) | Long-term 100% $O_2$ inhalation |
| Deep breathing (Promotes spreading of existing surfactant) | Main bronchus occlusion |
| | Pulmonary artery occlusion |

### Clinical & Applied Physiology

#### 1. Assessment of Fetal Lung Maturity
*   **Lecithin-Sphingomyelin ratio (L/S Ratio):** Measured in the [[amniotic fluid]] to determine fetal lung maturity.
*   **Normal Value:** An L/S ratio of **> 2** indicates mature lungs with adequate surfactant production. 

#### 2. [[Acute Respiratory Distress Syndrome|Infant Respiratory Distress Syndrome]] (IRDS)
*   **Pathophysiology:** Also known as **Hyaline Membrane Disease**. It occurs in premature infants born before the surfactant system is fully functional. The lack of surfactant leads to high alveolar surface tension, resulting in widespread alveolar collapse (atelectasis) and fluid retention in the lungs.
*   **Treatment:** 
    *   Administration of glucocorticoids to the mother before premature delivery to accelerate fetal surfactant synthesis.
    *   Direct endotracheal instillation of synthetic or bovine-derived [[Pulmonary Surfactant|surfactant]] into the newborn's lungs.

#### 3. Post-Surgical [[Atelectasis]]
*   **Mechanism:** Shallow breathing frequently occurs following surgery (due to pain or anesthesia), which impairs the proper spreading of surfactant across the alveolar surface.
*   **Prevention:** Patients are encouraged to perform deep breathing exercises to mechanically spread the surfactant and re-expand collapsing alveoli.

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
