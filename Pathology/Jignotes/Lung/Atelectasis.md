---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 514
---

# Atelectasis

*Please note: The provided sources primarily discuss the role of [[pulmonary surfactant]] produced by type II pneumocytes in preventing alveolar collapse and mention atelectasis as a complication of chronic [[decompression sickness]]. The comprehensive classification, morphological features, and clinical details provided below are drawn from standard external medical knowledge to fully answer your query. You may want to independently verify this information.*

### **Definition**
Atelectasis (commonly known as a collapsed lung) is defined as the incomplete expansion of the lungs or the collapse of previously inflated lung parenchyma. This process produces areas of relatively airless pulmonary tissue, reducing the surface area available for gas exchange and leading to a significant ventilation-perfusion mismatch and [[hypoxia]].

### **Classification and Pathogenesis**

Atelectasis is broadly divided into several distinct pathophysiological types. 

| Type of Atelectasis | Pathogenesis | Common Causes | Mediastinal Shift |
|---|---|---|---|
| **Resorption (Obstructive) Atelectasis** | Complete obstruction of an airway prevents air from reaching distal airways. The trapped oxygen is gradually resorbed into the blood, causing alveolar collapse. | Mucus plugs (common post-operatively or in [[bronchial asthma]]), aspirated foreign bodies, bronchogenic carcinoma. | Shifts **TOWARD** the affected lung. |
| **Compression Atelectasis** | Accumulation of fluid, blood, or air within the pleural cavity mechanically compresses the adjacent lung parenchyma. | [[Pleural effusion]], [[pneumothorax]], haemothorax, or an elevated diaphragm due to [[ascites]]. | Shifts **AWAY** from the affected lung. |
| **Contraction (Cicatrization) Atelectasis** | Local or generalized fibrotic changes in the lung or pleura hamper full expansion and increase elastic recoil during expiration. | Pulmonary fibrosis, healed [[tuberculosis]] scars, radiation pneumonitis. | Shifts **TOWARD** the affected side. |
| **Adhesive (Microatelectasis)** | Loss or deficiency of pulmonary surfactant leads to increased surface tension, causing diffuse microscopic collapse. | [[Neonatal respiratory distress syndrome]] (NRDS), [[acute respiratory distress syndrome]] (ARDS). | No significant shift. |

### **The Role of Surfactant in Preventing Collapse**
Normal alveolar stability is highly dependent on pulmonary surfactant. Within the [[alveoli]], type II pneumocytes (granular pneumocytes) project into the alveolar space and synthesize this surfactant, which is highly rich in lecithin. The primary function of this coating is to lower the surface tension of the alveolar lining cells, thereby maintaining alveolar stability and actively preventing adhesive atelectasis. 

### **Special Contexts**
*   **Chronic Decompression Sickness (Caisson Disease):** Atelectasis is an important pulmonary manifestation of chronic decompression sickness. In this setting, it frequently presents alongside pulmonary haemorrhage, pulmonary oedema, and [[emphysema]], resulting in severe dyspnoea, non-productive cough, and chest pain.

> [!warning] Diagram Alert
> Three side-by-side illustrations comparing the pathophysiology of Resorption, Compression, and Contraction Atelectasis, explicitly highlighting the direction of the mediastinal shift (using arrows) relative to the collapsed lung tissue.

### **Morphological Features**
*   **Gross Appearance:** The affected lung tissue appears shrunken, firm, rubbery, and relatively airless. Due to the loss of aeration but continued perfusion of the unventilated segment, the collapsed region often has a dark red-blue, congested discoloration.
*   **Microscopic Appearance:** The alveolar spaces are slit-like or entirely obliterated. The surrounding alveolar capillaries appear markedly engorged. In cases of contraction atelectasis, thick bands of [[Alveolar-Capillary Membrane|collagen]] and [[fibrosis]] will be visible in the interstitium.

### **Clinical Features and Complications**
*   **Symptoms:** Sudden onset of dyspnoea, tachypnoea, [[tachycardia]], and potentially [[Cyanosis in newborn|cyanosis]] if a large portion of the lung is involved.
*   **Signs:** Ipsilateral decreased chest excursion, dullness to percussion, and decreased or absent breath sounds over the affected area.
*   **Complications:** 
    *   **Hypoxia:** Resulting from a right-to-left intrapulmonary shunt (perfusion of unventilated alveoli).
    *   **Infections:** The collapsed, poorly cleared segment is highly vulnerable to superimposed bacterial infections, frequently leading to [[pneumonia]] or [[lung abscess]].

### **Mnemonic**
**Remember the 3 C's of Atelectasis Pathogenesis!**
*   **C**hoked (Resorption/Obstruction) ➔ Mediastinum pulled **C**loser.
*   **C**ompressed (Pleural filling) ➔ Mediastinum pushed away.
*   **C**icatrized (Contraction/Fibrosis) ➔ Mediastinum pulled **C**loser.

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
