---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 520
---

# Bronchiectasis

### Definition
Bronchiectasis is an abnormal, permanent dilatation of the bronchi and bronchioles caused by the destruction of the muscle and elastic tissue in the bronchial walls. It is categorized as a chronic obstructive pulmonary disease.

### Etiology and Pathogenesis
The development of bronchiectasis generally requires two intertwined processes: obstruction and chronic persistent infection. 

*   **Obstruction:** Usually leads to a localized variety of bronchiectasis, confined to a specific part of the bronchial system. 
    *   **Causes:** [[Trauma to external ear#Foreign Bodies|Foreign bodies]], endobronchial tumours, external compression by enlarged hilar lymph nodes, and post-inflammatory scarring (e.g., healed [[tuberculosis]]).
*   **Congenital and Hereditary Conditions:** These typically result in diffuse bronchiectasis.
    *   **Kartagener syndrome:** Also known as immotile cilia syndrome or primary ciliary dyskinesia. It is caused by a defect in the dynein arm of cilia. Patients present with a classic triad: situs inversus, bronchiectasis, and sinusitis.
    *   **[[Cystic fibrosis]]:** Characterized by extensive mucus plugging and dilatation of the [[tracheobronchial tree]] accompanied by recurrent pneumonias (often due to *Pseudomonas*).
*   **Severe Infections:** Necrotizing pneumonias, diffuse pulmonary infections, and rarely, atopic [[bronchial asthma]] with a positive family history of allergic diseases. 

> [!warning] Diagram Alert
> flowchart showing the vicious cycle of bronchial obstruction, stasis of secretions, secondary infection, and subsequent inflammatory destruction of the bronchial wall leading to permanent dilatation

### Morphology

**Table 1: Pathological Features of Bronchiectasis**

| Feature | Description |
| :--- | :--- |
| **Gross Appearance** | - Classically affects the lower zones of the [[Anantomical development of lungs\|lungs]].<br>- Cut surface displays a characteristic honey-combed appearance (honeycomb lung).<br>- Bronchi are extensively dilated, extending almost completely out to the pleura.<br>- Bronchial walls are thickened, and the lumina are engorged with mucus or muco-pus.<br>- Intervening lung parenchyma is notably reduced and fibrotic. |
| **Microscopic Appearance** | - **Epithelium:** The bronchial epithelium may appear normal, heavily ulcerated, or exhibit squamous metaplasia.<br>- **Bronchial Wall:** Heavy infiltration by acute and chronic inflammatory cells. Normal smooth muscle and elastic tissue are destroyed and replaced by dense [[fibrosis]].<br>- **Parenchyma:** Intervening lung parenchyma shows extensive fibrosis, and surrounding tissue shows features of interstitial pneumonia.<br>- **Pleura:** The affected area shows an adherent pleura with bands of fibrous tissue stretching between the bronchus and the pleura. |

### Clinical Features
Patients present with a highly characteristic clinical picture:
*   **Chronic Cough:** Characterized by the production of copious amounts of foul-smelling purulent sputum. 
    *   *Sputum Characteristic:* When allowed to stand, the sputum classically separates into **3 layers**.
*   **[[Haemoptysis]]:** Coughing up of blood from the extensively damaged and highly vascularized bronchi.
*   **Recurrent Infections:** Frequent episodes of [[pneumonia]].
*   **Sinusitis:** A very common accompaniment, particularly in patients with diffuse bronchiectasis.

### Complications
If left uncontrolled for years, severe late-stage complications develop:
1.  **[[Clubbing]]** of the fingers.
2.  **Cor pulmonale** (right-sided heart failure due to primary lung disease).
3.  **[[Amyloidosis]]** (secondary systemic amyloidosis due to chronic prolonged inflammation).
4.  **Metastatic abscesses** (most commonly spreading to the brain).

***

**Mnemonic to remember the major complications of Bronchiectasis:**
**"C C A M P"**
*   **C** = **C**lubbing
*   **C** = **C**or pulmonale
*   **A** = **A**myloidosis
*   **M** = **M**etastatic brain abscesses
*   **P** = **P**urulent 3-layered sputum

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
