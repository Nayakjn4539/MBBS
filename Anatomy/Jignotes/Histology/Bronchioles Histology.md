---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 112
---

# Bronchioles Histology

### General Features of Bronchioles
Bronchioles are distal airway tubules that measure less than 1 mm in diameter. They branch from segmental bronchi and continue to divide, eventually forming terminal bronchioles, which in turn give rise to respiratory bronchioles and [[alveoli]]. 
*   A pulmonary lobule is defined as a small portion of a bronchopulmonary segment that is supplied by a single bronchiole.
*   *Key identifying feature:* Unlike larger airways, the walls of bronchioles are completely devoid of cartilage plates and submucosal glands.

### Histological Layers of the Bronchiolar Wall
The histological structure of a bronchiole consists of three main layers:
1. **Mucosa**: Features a lining epithelium that gradually simplifies in cell height and complexity as the airway diameter decreases. The underlying lamina propria lacks seromucous glands.
2. **Smooth muscle layer**: This is the predominant layer in the bronchiolar wall. It consists of a continuous, spirally arranged network of smooth muscle fibers. It is under the control of the [[autonomic nervous system]] and heavily regulates the diameter of the air passage.
3. **Connective tissue layer**: A surrounding layer of [[loose connective tissue]] that separates the bronchiole from adjacent lung parenchyma. It is highly rich in elastic fibers, which are crucial for the elastic recoiling of the lungs during expiration.

> [!warning] Diagram Alert
> cross section of a terminal bronchiole showing the mucosa smooth muscle layer and surrounding elastic connective tissue

### Epithelial Transition in Bronchioles
As the airways travel deeper into the [[respiratory zone]], the epithelium transitions significantly:
*   **Larger bronchioles:** Lined by ciliated pseudostratified columnar epithelium with interspersed [[goblet cells]].
*   **Medium bronchioles:** Lined by simple ciliated columnar epithelium with very few goblet cells.
*   **Smaller bronchioles and Terminal bronchioles:** Lined by [[simple cuboidal epithelium]] containing specialized Clara cells (club cells). They completely lack goblet cells.
*   **Respiratory bronchioles:** The smallest bronchioles (usually < 0.5 mm in diameter) that actively participate in gas exchange. They are lined by simple cuboidal epithelium that gradually loses its cilia distally. A defining feature is the presence of alveolar outpouchings along their walls. 

### Specialized Cells: Clara Cells
Clara cells are nonciliated, dome-shaped apical cells predominantly found in the terminal bronchioles and respiratory bronchioles, effectively replacing mucus-secreting goblet cells.
*   **Structure:** They possess numerous blunt [[microvilli]] on their apical surfaces and contain abundant secretory vesicles.
*   **Functions:**
    *   **Surfactant production:** Secrete a surface-active protein that reduces surface tension and prevents the collapsing tendency of the small airway passages.
    *   **Clinical marker:** Produce Clara cell secretory protein (CC16), which serves as a valuable diagnostic marker for lung injury when detected in bronchoalveolar lavage fluid or serum.
    *   **Detoxification:** Provide vital protection against inhaled harmful chemicals and toxins.
    *   **Defense:** Protect alveoli and help prevent the development of [[emphysema]].
    *   **Regeneration:** Act as stem cells that can divide and differentiate to replace damaged cells within the bronchiolar epithelium.

### Comparison: Bronchus vs. Bronchiole

| Characteristic | Bronchus | Bronchiole |
| :--- | :--- | :--- |
| **Diameter** | More than 1 mm | Less than 1 mm |
| **Epithelium** | Pseudostratified ciliated columnar epithelium with abundant goblet cells | Transitions from [[simple columnar epithelium]] to simple cuboidal epithelium; lacks goblet cells in smaller branches |
| **[[Cartilage]]** | Irregular hyaline cartilage plates are present | Cartilage is completely absent |
| **Submucosal Glands** | Seromucous glands present | Glands are absent |
| **[[Smooth muscle]]** | Present between the mucosa and the cartilage layer | Present between the mucosa and the adventitia; it is the most prominent structural layer |

### Clinical Correlation
*   **[[Asthma]]**: An acute, episodic airway disease characterized by severe airway obstruction. The pathophysiology involves spasms and hyperreactivity of the smooth muscle layer of the bronchioles, combined with excessive mucus secretion and mucosal inflammation. This severely narrows the lumen and restricts airflow.
*   **[[Bronchiolitis]]**: An acute viral infection commonly affecting infants, resulting in the inflammation and swelling of the bronchiolar mucosa, which obstructs the tiny airways.

### Mnemonic
To easily remember the defining negative characteristics of the smaller airways, use the mnemonic **Bronchioles are C-G-G Free**:
*   **C** - No **Cartilage**
*   **G** - No **Glands** 
*   **G** - No **Goblet cells** (in the terminal and respiratory segments)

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
