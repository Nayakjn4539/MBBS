---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 111
---

# Bronchi Histology

### Classification of Bronchi
The bronchi represent the conducting passages of the respiratory system that transport air from the [[trachea]] into the lungs. Histologically and anatomically, they are divided into two main categories based on their location and structural components:
*   **Extrapulmonary Bronchi (Principal bronchi / Main bronchi)**: These branches are located outside the lung substance. The histological features of the principal bronchi are identical to those of the trachea. They feature C-shaped rings of [[hyaline cartilage]] and a muscle layer that does not cover the entire circumference of the airway. 
*   **Intrapulmonary Bronchi**: Once the main bronchi enter the lungs, they are termed intrapulmonary bronchi. These include the secondary bronchi (lobar bronchi) and the tertiary bronchi (segmental bronchi). The segmental bronchi further divide into numerous smaller bronchi that eventually transition into bronchioles when their diameter falls below 1 mm and the [[cartilage]] is lost.

> [!warning] Diagram Alert
> A branching flowchart illustrating the tracheobronchial tree, from the trachea down to the principal bronchi, lobar bronchi, segmental bronchi, and bronchioles

### Histological Layers of Intrapulmonary Bronchi
The wall of the intrapulmonary bronchi is highly organized and consists of five distinct histological layers. 

**Mnemonic to remember the layers from inside out:** **M**y **M**other **S**ees **C**artilage **A**lways 
(**M**ucosa, **M**uscularis, **S**ubmucosa, **C**artilage, **A**dventitia)

#### 1. Mucosa
*   **Epithelium**: The lumen is lined by pseudostratified ciliated columnar epithelium interspersed with [[goblet cells]]. As the size of the bronchus progressively decreases, the overall height of the epithelial lining also decreases. 
*   **Lamina Propria**: A thin layer of [[connective tissue]] situated directly beneath the epithelium. It contains abundant elastic fibers and seromucous glands.

#### 2. Muscular Layer (Muscularis)
*   In contrast to the incomplete muscle layer of the trachea, the smooth muscle layer in the intrapulmonary bronchi forms a complete circumferential ring around the mucosa. 
*   These smooth muscle fibers are arranged in a spiral fashion, which allows them to effectively regulate and maintain the proper diameter of the airway passage. 

#### 3. Submucosa
*   This layer consists of [[loose connective tissue]].
*   It houses prominent seromucous glands (or bronchial glands) which secrete into the bronchial lumen.

#### 4. Cartilage Layer
*   The identifying hallmark of an intrapulmonary bronchus is the presence of irregular, discontinuous cartilage plates surrounding the airway. 
*   These plates are composed of hyaline cartilage and serve the crucial function of keeping the bronchi open during respiration. 
*   This discontinuous arrangement is a key distinguishing feature from the continuous C-shaped cartilaginous rings seen in the trachea and extrapulmonary bronchi.

#### 5. Adventitia
*   The outermost layer is a connective tissue layer that externally surrounds the cartilaginous plates.
*   It contains associated [[blood vessels]] and seamlessly merges with the adjacent lung parenchyma.

> [!warning] Diagram Alert
> A cross-sectional histological drawing of an intrapulmonary bronchus clearly labeling the mucosa, complete smooth muscle layer, submucosal glands, discontinuous hyaline cartilage plates, and the outer adventitia

### Histological Comparison: Bronchus vs. Bronchiole
A frequent exam topic is differentiating a small bronchus from a large bronchiole. The transition is marked by several key histological changes.

| Feature | Bronchus | Bronchiole |
| :--- | :--- | :--- |
| **Diameter** | Greater than 1 mm. | Less than 1 mm. |
| **Lining Epithelium** | Pseudostratified ciliated columnar epithelium with goblet cells. | Transitions to [[simple columnar epithelium]] or [[simple cuboidal epithelium]]; goblet cells diminish and are absent in terminal bronchioles. |
| **Smooth Muscle Layer** | Present between the mucosa and the cartilage layer. | Present between the mucosa and the adventitia (becomes the dominant structural layer). |
| **Cartilage** | Irregular cartilage plates are distinctly present. | Completely absent. |
| **Glands** | Seromucous glands are present within the submucosa. | Glands are completely absent. |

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
