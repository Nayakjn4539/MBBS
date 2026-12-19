---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 531
---

# Surfactant Dysfunction Disorders

### Normal Biology of Pulmonary Surfactant

Before understanding surfactant dysfunction, it is essential to grasp the normal physiology and role of pulmonary surfactant in the lungs:

*   **Cellular Origin:** Surfactant is synthesized and secreted by Type II pneumocytes (also known as granular pneumocytes). These cells project into the [[alveoli]], are covered by [[microvilli]], and also serve as reserve cells that undergo compensatory [[hyperplasia]] when Type I pneumocytes are injured.
*   **Composition:** Pulmonary surfactant is a complex mixture that is highly rich in lecithin. 
*   **Primary Functions:** It forms a protective surfactant layer that lines the air space over the basal lamina. Its main physiological functions are to lower the surface tension of the alveolar lining cells and to maintain the overall stability of the alveoli, preventing their collapse during expiration.

> [!warning] Diagram Alert
> Schematic diagram of the structure of the alveolar septum demonstrating the surfactant layer, Type I and Type II pneumocytes, and alveolar macrophages.

### Surfactant Dysfunction: Pulmonary Alveolar Proteinosis (PAP)

[[Pulmonary alveolar proteinosis]] (PAP) is the principal disease process characterized directly by surfactant dysfunction and its pathological accumulation. 

#### Pathogenesis of PAP
The core defect in PAP is not necessarily the overproduction of surfactant, but rather a profound defect in pulmonary macrophage function. 
1. Normal clearance and turnover of surfactant are heavily dependent on mature alveolar macrophages.
2. GM-CSF signalling is an absolute requirement for the terminal differentiation of these macrophages.
3. Interference with this signaling pathway leaves the macrophages immature and dysfunctional, severely impairing their ability to normally catabolize surfactant.
4. This results in the progressive buildup of un-cleared surfactant within the alveolar spaces and bronchiolar spaces.

#### Classification of Pulmonary Alveolar Proteinosis

PAP is broadly classified into three categories based on the underlying etiology disrupting the macrophage-surfactant clearance mechanism:

| Classification | Pathophysiologic Mechanism |
| :--- | :--- |
| **Primary (Acquired)** | Driven by interference with normal GM-CSF signalling, which halts the terminal differentiation of alveolar macrophages, thereby impairing surfactant catabolism. |
| **Secondary** | Occurs as a secondary complication to a variety of underlying systemic conditions. |
| **Hereditary** | A rare neonatal condition directly caused by genetic mutations affecting the GM-CSF receptor. |

> **Mnemonic for causes of Secondary PAP:**
> Remember the acronym **HISA** to recall the conditions that can trigger Secondary PAP:
> *   **H** – Hematopoietic disorders
> *   **I** – Immunodeficiency syndromes
> *   **S** – [[Silicosis]] (specifically acute silicosis)
> *   **A** – **A**bnormal metabolism ([[inborn errors of metabolism]])

### Other Conditions Associated with Surfactant or Hyaline Membranes

While PAP represents a primary defect in surfactant *clearance*, other severe pulmonary conditions are characterized by surfactant *deficiency* or surfactant destruction leading to the formation of hyaline membranes:

*   **[[Acute respiratory distress syndrome]] (ARDS):** Also known as shock lung or diffuse alveolar damage (DAD). It is characterized by severe alveolar capillary damage. The inflammatory destruction leads to the exudation of protein-rich fluid which, combined with necrotic epithelial debris and inactivated surfactant, forms a characteristic pink hyaline membrane lining the alveolar spaces.
*   **[[Neonatal respiratory distress syndrome]]:** Also classically known as [[Acute Respiratory Distress Syndrome\|hyaline membrane disease]]. It occurs primarily in premature infants due to a primary deficiency in surfactant synthesis. Clinical management heavily relies on the determination of fetal lung maturity prior to delivery.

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
