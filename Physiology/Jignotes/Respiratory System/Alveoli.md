---
status: pending
tags: []
subject: Physiology
topic: Respiratory System
up: 524
---

# Alveoli

### Anatomy and Organization of Alveoli

The alveoli are polygonal structures, approximately 250 Âµm in diameter, that serve as the fundamental gas-exchanging units of the respiratory system. 
*   An adult human possesses approximately 500 million ($5 \times 10^8$) alveoli.
*   Collectively, they provide a massive alveolar surface area of approximately 70 $m^2$ to facilitate optimal gas diffusion.
*   Adjacent alveolar spaces are separated by the interstitium, a supporting connective tissue layer composed primarily of collagen fibers and elastin. 
*   The alveoli are surrounded by a dense network of pulmonary capillaries, creating a "sheet of flowing blood" that ensures close proximity between the alveolar air and the pulmonary circulation.

> [!warning] Diagram Alert
> Schematic drawing showing the terminal respiratory unit, including the respiratory bronchioles, alveolar ducts, alveolar sacs, and the surrounding pulmonary capillary bed

---

### Cellular Composition of the Alveolus

The alveolar epithelium is predominantly composed of two specialized cell types known as pneumocytes, alongside resident immune cells. While type I epithelial cells and type II epithelial cells exist in approximately a 1:1 numerical ratio, their morphology and surface area coverage differ drastically.

| Feature | Type I Epithelial Cells | Type II Epithelial Cells |
| :--- | :--- | :--- |
| **Morphology** | Large, thin, and flat (squamous). | Small and cuboidal. |
| **Surface Area Coverage** | Occupy 96% to 98% of the total alveolar surface area. | Cover a very small fraction (2-4%) of the surface area. |
| **Primary Function** | Primary site for gas exchange; thin cytoplasm minimizes diffusion distance. | Synthesize and secrete [[pulmonary surfactant]]; act as [[Haematopoetic Stem cell transplantation\|stem cells]] for alveolar regeneration. |

**Alveolar Macrophages (Dust Cells)**
*   These are resident phagocytic cells that patrol the alveolar lumen to clear debris. 
*   They ingest inhaled particles ($\le 2 \mu m$ in diameter) that reach the deep lung and process inhaled antigens for immunological attack.
*   If overwhelmed by irritants (e.g., cigarette smoke), they can release lysosomal products into the extracellular space, triggering pulmonary inflammation.

> **Mnemonic for Alveolar Cells:**
> **"One for Air, Two for Care"**
> *   **Type ONE**: Thin and flat, allows **Air** (gas) exchange.
> *   **Type TWO**: Provides **Care** by making surfactant (lubrication) and acting as stem cells.

---

### The Respiratory Membrane (Alveolocapillary Membrane)

For gas exchange to occur, oxygen and carbon dioxide must passively diffuse across the respiratory membrane. This barrier is exceptionally thin to maximize diffusion efficiency. 

The layers of the respiratory membrane, from the alveolar lumen to the erythrocyte, include:
1.  **Alveolar epithelium**: Formed primarily by the extremely thin cytoplasm of the type I epithelial cells.
2.  **Interstitium**: Created by the fused basal laminae of the alveolar epithelial cells and the capillary endothelial cells.
3.  **Capillary endothelium**: The single cell layer lining the pulmonary capillaries.
4.  **[[Plasma]]**: The liquid portion of the blood within the capillary.
5.  **Erythrocyte cytoplasm**: The interior of the red blood cell where oxygen binds to [[hemoglobin]].

> [!warning] Diagram Alert
> Cross-section of the respiratory membrane detailing the 5 distinct layers from the alveolar air space to the interior of the erythrocyte, showing O2 and CO2 diffusion gradients

---

### Pulmonary Surfactant

Pulmonary surfactant is a complex mixture of lipids and proteins that lines the inner surface of the alveoli. 
*   **Production & Storage:** Synthesized by type II epithelial cells and stored intracellularly in lamellar bodies before being secreted via exocytosis.
*   **Composition:** The major phospholipid component is dipalmitoylphosphatidylcholine (DPPC, or lecithin), along with minor amounts of [[sphingomyelin]]. It also contains critical surfactant proteins (SP-A, SP-B, SP-C, and SP-D). 
*   **Immunological Role:** The proteins SP-A and SP-D function as opsonins, promoting bacterial phagocytosis by alveolar macrophages.
*   **Mechanical Role:** Reduces alveolar surface tension, preventing alveolar collapse (atelectasis) during expiration and reducing the [[work of breathing]].
*   **Regulation:** Surfactant production is stimulated by [[cortisol]], [[thyroid hormones]], and prolonged 100% $O_2$ inhalation, while it is decreased by high [[insulin]] levels. 
*   **Clinical Marker:** A Lecithin/Sphingomyelin ratio (L/S ratio) greater than 2 in amniotic fluid is a clinical indicator of [[Acute Respiratory Distress Syndrome|fetal lung maturity]].

---

### Regional Differences in the Alveoli (Ventilation-Perfusion)

Because the lungs are suspended in the upright position, gravity creates regional differences in the alveoli.
*   **At the Apex (Top):** Due to greater translungs pressure, apical alveoli are larger and more distended at rest than basal alveoli. However, they receive significantly less pulmonary perfusion and less relative ventilation, leading to a high [[ventilation-perfusion ratio]] ($V/Q$).
*   **At the Base (Bottom):** Basal alveoli are smaller and more compliant, receiving the majority of both ventilation and blood flow. Consequently, the $V/Q$ ratio is lower at the lung bases.

---

### Applied Physiology and Pathophysiology

*   **[[Emphysema]]:** Characterized by the destruction of the alveolar wall and elastic tissue, resulting in enlarged air spaces and a drastically reduced alveolar surface area for gas diffusion.
*   **[[Pneumonia]]:** An inflammatory lung disease where the alveoli become filled with fluid, blood cells, and cellular debris (a process called consolidation), severely impeding gas exchange.
*   **Hyaline Membrane Disease / Infant Respiratory Distress Syndrome (IRDS):** Caused by a surfactant deficiency in premature infants, leading to massive alveolar collapse and respiratory failure.
*   **Pulmonary Edema:** Accumulation of fluid in the interstitial space of the respiratory membrane, which increases the diffusion distance and severely impairs oxygenation.
*   **[[Pneumoconiosis]] & [[Silicosis]]:** Occupational diseases where inhaled coal dust or silica particles are ingested by alveolar macrophages in the "Achilles heel" region of the lung. The macrophages cannot destroy the particles and ultimately die, triggering a chronic inflammatory response that culminates in pulmonary fibrosis (a restrictive lung disease).

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
