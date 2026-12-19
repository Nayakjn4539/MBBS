---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 549
---

# Malignant Mesothelioma

### **Definition**
Malignant Mesothelioma is a rare, highly aggressive and fatal malignancy arising from the mesothelial cells that line the serosal cavities of the body. The most common site is the pleura (visceral and parietal), though it can rarely occur in the peritoneum, pericardium, or tunica vaginalis.

### **Etiopathogenesis**
*   **Asbestos Exposure:** The most significant risk factor. Up to 90% of cases are asbestos-related. 
    *   *Pathogenic Type:* The **amphibole** type (especially crocidolite) is the most carcinogenic and fibrogenic.
    *   *Latency Period:* There is a characteristically long latent period of **20 to 40 years** between asbestos exposure and the development of the tumor.
    *   *Exposure level:* Prolonged exposure is considered a more significant risk factor than heavy, short-term exposure.
*   **Viral Oncogenesis:** The Simian vacuolating virus (**SV40 antigen**) has been implicated in the etiology of some cases of mesothelioma.
*   *Important Negative Association:* Unlike bronchogenic carcinoma, **cigarette smoking** does *not* increase the risk of developing malignant mesothelioma in asbestos workers.

### **Clinical Features**
*   Patients typically present with severe, non-pleuritic **chest pain** and **dyspnea**.
*   Characterized by massive, recurrent [[pleural effusions]] which are characteristically blood-tinged or explicitly hemorrhagic.

### **Morphology**
#### **Gross Pathology**
*   The tumor arises from the visceral or parietal pleura and spreads extensively along the pleural space.
*   It forms a thick, firm, grey-white, fleshy mass that completely surrounds and **encases the lung** like a rind (often termed a "pleural rind"). 
*   It obliterates the pleural cavity and can directly invade the underlying lung parenchyma or thoracic wall.

#### **Microscopic Pathology**
Histologically, Malignant Mesothelioma is classically known to exhibit three distinct morphological patterns. The tumor is derived from multipotent mesenchymal cells that can differentiate along both epithelial and mesenchymal lines.
1.  **Epithelioid Pattern:** The most common form. It consists of cuboidal to columnar cells forming tubular, papillary, or solid sheet-like structures. It closely mimics pulmonary adenocarcinoma.
2.  **Sarcomatoid Pattern:** Composed of malignant spindle cells forming interlacing bundles. It closely mimics fibrosarcoma.
3.  **Biphasic Pattern:** A mixed pattern demonstrating both epithelioid and sarcomatoid components. 

> [!warning] Diagram Alert
> Microscopic representation of the biphasic pattern of malignant mesothelioma showing distinct areas of glandular epithelioid cells intermingling with spindle-shaped sarcomatoid cells

### **Diagnosis & Differentiation from Adenocarcinoma**
Because the epithelioid variant of mesothelioma is morphologically identical to metastatic adenocarcinoma, special diagnostic modalities are essential to differentiate the two.

| Feature | Malignant Mesothelioma | [[Adenocarcinoma]] |
| :--- | :--- | :--- |
| **Gross Appearance** | Diffusely encases the lung (pleural rind) | Peripheral solitary mass or multiple nodules |
| **[[Immunohistochemistry]] (IHC)** | **Calretinin** (+), **Cytokeratin 5/6** (+), WT-1 (+) | CEA (+), MOC-31 (+), TTF-1 (+) |
| **Mucin Staining** | Negative (Stains for acid mucin like hyaluronic acid may be positive, but neutral mucin is absent) | Positive for neutral mucin (PAS positive, diastase resistant) |
| **Electron Microscopy (EM)** | Abundant, **long, slender microvilli** | **Short, stubby microvilli** |

*Mnemonic for Electron Microscopy:* 
*   **M**esothelioma has **M**any **M**acro (long/slender) **M**icrovilli.

### **Prognosis**
*   The prognosis is extremely poor. The tumor is highly aggressive, with high mortality and limited response to surgery, radiotherapy, or chemotherapy. Most patients succumb to the disease within 1 to 2 years of diagnosis.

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
