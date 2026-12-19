---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 449
---

# Pleura

### Anatomy of the Pleura
The Pleura is a delicate serous membrane lined by flattened Mesothelium that envelops each lung and lines the walls of the thoracic cavity. It is arranged as two continuous Pleural sacs separated by the mediastinum, enclosing a potential space known as the Pleural cavity. The Pleural cavity maintains a slight negative pressure to allow for lung expansion during inspiration and normally contains only a minimal amount of serous fluid for lubrication. 

At the hilum of the lung, the pleura reflects on itself to form two distinct but continuous layers: the inner Visceral pleura and the outer Parietal pleura.

### Layers of the Pleura

#### Visceral Pleura (Pulmonary Pleura)
*   It is the inner serous layer that firmly adheres to the surface of the lung and dips deeply into the interlobar fissures.
*   It cannot be dissected or separated from the underlying lung tissue.
*   Except at the hilum and along the attachment of the [[Pulmonary ligament]], the Visceral pleura covers the entire lung.
*   Developmentally, it is derived from the splanchnopleuric layer of the lateral mesoderm.

#### Parietal Pleura
*   The Parietal pleura is thicker than the visceral layer and lines the inner aspect of the thoracic wall, the diaphragm, and the mediastinum.
*   It acts to limit the expansion of the lungs during deep inspiration.
*   Developmentally, it is derived from the somatic layer of the lateral mesoderm.
*   It is subdivided into four topographical parts based on the specific regions it covers:
    1.  **[[Cervical pleura]] (Dome of Pleura):** Extends up into the root of the neck, forming a dome over the medial one-third of the clavicle. It reaches a height of about 2.5 cm above the clavicle and is reinforced superiorly by the suprapleural membrane (Sibson's fascia).
    2.  **Costal pleura:** Lines the internal surfaces of the ribs, costal cartilages, intercostal spaces, and the lateral aspects of the vertebral bodies.
    3.  **Mediastinal pleura:** Forms the lateral boundary of the mediastinum. On the right side, it covers structures like the Right brachiocephalic vein, [[Superior vena cava]], [[Trachea]], and Esophagus. On the left, it relates to the Aortic arch, [[Thoracic duct]], and Left common carotid artery. At the lung root, it reflects laterally to form a sleeve enclosing hilar structures, extending inferiorly as the Pulmonary ligament.
    4.  **Diaphragmatic pleura:** Lines the superior (thoracic) aspect of the respiratory diaphragm, covering the base of the lung.

### Pleural Recesses
Pleural recesses are reserve potential spaces within the Pleural cavity where the Parietal pleura folds back upon itself, allowing the lungs to expand during forced inspiration.
*   **[[Costodiaphragmatic recess]]:** The most dependent and prominent recess, located inferiorly between the Costal pleura and the Diaphragmatic pleura. It is approximately 4–5 cm deep.
*   **[[Costomediastinal recess]]:** Located anteriorly behind the sternum, where the Costal pleura reflects onto the Mediastinal pleura. It is much more prominent on the left side due to the presence of the cardiac notch of the left lung.

> [!warning] Diagram Alert
> anatomical divisions of the parietal and visceral pleura showing pleural recesses

### Blood Supply and Lymphatic Drainage
Because the Parietal pleura is structurally associated with the thoracic wall and the Visceral pleura with the lung, their neurovascular supplies mirror these relations.

| Feature | Parietal pleura | Visceral pleura |
| :--- | :--- | :--- |
| **Arterial Supply** | Intercostal, internal thoracic, and musculophrenic arteries | Bronchial arteries |
| **Venous Drainage** | Azygos and internal thoracic veins | Bronchial veins |
| **Lymphatic Drainage** | Intercostal, internal mammary, posterior mediastinal, and diaphragmatic nodes | Bronchopulmonary nodes |

### Nerve Supply
*   **Parietal pleura:** Innervated by somatic nerves, making it highly sensitive to pain. 
    *   The Costal pleura and the peripheral part of the Diaphragmatic pleura are supplied by the Intercostal nerve. 
    *   The Mediastinal pleura and the central part of the Diaphragmatic pleura are supplied by the [[Phrenic nerve]] (C4 root value).
*   **Visceral pleura:** Innervated by the [[Autonomic nervous system]] via the pulmonary plexus and is completely insensitive to pain.

*Mnemonic to remember Pleural Pain:* 
**P**arietal = **P**ainful (Somatic innervation)
**V**isceral = **V**oid of pain (Autonomic innervation).

### Microstructure (Histology)
*   The smooth pleural surface consists of a single layer of flat Mesothelial cells resting on a basal lamina, separating it from an underlying lamina propria of loose connective tissue.
*   Ultrastructurally, adjacent mesothelial cells interdigitate and are joined by desmosomes.
*   The luminal surface of these cells bears numerous microvilli, occasional cilia, and frequent pinocytotic vesicles.

### Clinical Anatomy
*   **Pleurisy (Pleuritis):** Inflammation of the pleura. Dry pleurisy causes severe, localized stabbing pain during inspiration due to friction between the inflamed visceral and parietal layers. 
*   **Referred Pain:** Irritation of the costal or peripheral diaphragmatic pleura refers pain along the intercostal nerves to the thoracic or abdominal wall. Irritation of the central diaphragmatic or mediastinal pleura refers pain to the tip of the shoulder via the Phrenic nerve.
*   **Fluid and Air Accumulations:**
    *   **[[Pleural effusion]]:** An abnormal collection of serous fluid in the Pleural cavity, which can obliterate the Costodiaphragmatic recess.
    *   **[[Pneumothorax]]:** Presence of air in the Pleural cavity. A life-threatening variant, tension pneumothorax, acts as a one-way valve where air enters but cannot escape, leading to massive mediastinal shift and necessitating immediate decompression.
    *   **Haemothorax:** Presence of blood in the Pleural cavity.
    *   **Empyema:** Accumulation of pus within the Pleural cavity.
    *   **Hydropneumothorax:** Presence of both fluid and air in the Pleural cavity.
*   **Paracentesis thoracis (Pleural Tapping):** A procedure to aspirate fluid from the pleural cavity, usually performed in the 8th intercostal space in the midaxillary line. The needle is strictly passed through the *lower part* of the intercostal space (just above the lower rib) to avoid injury to the principal neurovascular bundle (vein, artery, nerve), which runs in the costal groove at the upper border of the space.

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
