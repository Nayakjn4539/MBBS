---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 506
---
# Bronchial Tree

### Overview of the Bronchial Tree
The bronchial tree is the highly branched system of air passages within the lungs, originating from the bifurcation of the [[Trachea]] at the level of the sternal angle (lower border of T4/upper border of T5 vertebra). The tracheal bifurcation is marked internally by a cartilaginous hook-shaped ridge called the *carina*. The bronchial tree distributes air to the vast respiratory surface of the lungs and is functionally divided into a *conducting zone* and a *respiratory zone*.

> [!warning] Diagram Alert
> flowchart of the divisions of the tracheobronchial tree from trachea to alveoli

---

### Primary (Principal) Bronchi
The trachea divides into the right and left principal (main) bronchi. They have distinct anatomical differences that are highly relevant clinically.

**Comparison of Right and Left Principal Bronchi**

| Feature | Right Principal Bronchus | Left Principal Bronchus |
| :--- | :--- | :--- |
| **Length** | Shorter (approx. 2.5 cm) | Longer (approx. 5.0 cm) |
| **Width** | Wider | Narrower |
| **Angle with Carina** | More vertical (approx. 25°) | More horizontal (approx. 45°) |
| **Divisions** | Divides into 3 lobar bronchi | Divides into 2 lobar bronchi |

---

### Divisions of the Bronchial Tree
As the airways penetrate deeper into the lung tissue, they undergo successive divisions, becoming narrower, shorter, and more numerous.

1. **Primary (Main) Bronchi**: Enter the lung at the hilum. 
2. **Secondary (Lobar) Bronchi**: 
   * *Right lung*: 3 lobar bronchi (superior, middle, inferior).
   * *Left lung*: 2 lobar bronchi (superior, inferior).
3. **Tertiary (Segmental) Bronchi**: Supply a specific, functionally independent unit of lung tissue called a Bronchopulmonary segment. There are 10 segmental bronchi in the right lung and 10 in the left lung.
4. **Bronchioles**: Segmental bronchi divide repeatedly to form bronchioles. These are distinguished by a diameter of less than 1 mm and the *complete absence of cartilage* in their walls.
5. **Terminal Bronchioles**: The smallest, most distal structures of the conducting zone.
6. **Respiratory Bronchioles**: The first structures of the respiratory zone, distinguished by the presence of scattered alveolar out-pouchings.
7. **Alveolar Ducts, Sacs, and Alveoli**: The terminal passages where active gas exchange occurs.

*Mnemonic for the Bronchopulmonary Segments of the Right Lung:*
**"A PALM S**eed **M**akes **A**nother **L**ittle **P**alm**"**
*   **A**pical
*   **P**osterior
*   **A**nterior
*   **L**ateral
*   **M**edial
*   **S**uperior
*   **M**edial basal
*   **A**nterior basal
*   **L**ateral basal
*   **P**osterior basal

---

### Functional Zones
The bronchial tree is categorized into two distinct functional zones based on the presence of gas exchange.

#### 1. Conducting Part
*   **Extent**: From the trachea down to the terminal bronchioles.
*   **Function**: Cleans, warms, and moistens the inspired air; conducts it to the respiratory zone.
*   **Features**: *No gaseous exchange* occurs here. The walls contain cartilage (to keep the airway patent) and smooth muscle (to regulate airflow diameter). 

#### 2. Respiratory Part
*   **Extent**: From the respiratory bronchioles down to the [[Alveoli]].
*   **Function**: Active exchange of oxygen and carbon dioxide.
*   **Features**: Thin-walled structures lacking cartilage.

---

### Histology of the Bronchial Tree

The microscopic structure of the airways changes progressively from the larger bronchi down to the terminal bronchioles.

**Intrapulmonary Bronchi (Secondary and Tertiary)**
*   **Epithelium**: Lined by pseudostratified ciliated columnar epithelium with mucus-secreting goblet cells.
*   **Submucosa**: Contains seromucous glands.
*   **Muscle**: Features a complete, circumferentially arranged smooth muscle layer.
*   **Cartilage**: Supported by *discontinuous irregular cartilaginous plates* (unlike the C-shaped rings of the trachea).

**Bronchioles**
*   **Epithelium**: Transitions from ciliated columnar to simple cuboidal epithelium. Goblet cells progressively disappear.
*   **Muscle**: Relatively thick layer of smooth muscle.
*   **Cartilage & Glands**: *Absent*. 

**Terminal Bronchioles**
*   **Epithelium**: Lined by simple cuboidal epithelium lacking goblet cells. Instead, they contain non-ciliated Clara cells which secrete a surfactant-like substance to prevent airway collapse and protect the bronchiolar lining.

---

### Clinical Anatomy

*   **Foreign Body Aspiration**: Because the right principal bronchus is wider, shorter, and more vertically aligned (in line with the trachea) than the left, inhaled foreign bodies (like coins or small toys) are far more likely to lodge in the right bronchus, particularly descending into the posterior basal segment of the lower lobe.
*   **Asthma**: An acute, episodic inflammatory disease characterized by reversible airway obstruction. It is caused by severe *spasm of the smooth muscles* in the bronchi and bronchioles, coupled with excessive mucus secretion and mucosal edema.
*   **Bronchoscopy**: A clinical procedure using a bronchoscope passed through the mouth and trachea to directly visualize the interior of the primary and lobar bronchi for diagnostic (e.g., biopsy) or therapeutic (e.g., foreign body removal) purposes.

---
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
