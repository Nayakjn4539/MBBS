---
status: pending
tags: []
subject: Radiology
topic: Chest
up: 86
---

# Air Bronchogram

# Air Bronchogram Sign

An **Air Bronchogram** is a fundamental radiological sign characterized by the visualization of black, branching radiolucent lines (air density) against a background of opaque, white lung parenchyma (water density). 

### Pathophysiology and Concept
Normally, bronchi are not visible in the peripheral lung fields because their thin walls are bordered by air-filled alveoli, offering no radiographic contrast. However, when the distal airways and alveoli (acini) become filled with fluid (such as transudate, pus, blood, or cells), the lung tissue becomes radiopaque. If the proximal conducting airway remains patent and air-filled, it starkly contrasts against the surrounding diseased lung. 

*   **Crucial Diagnostic Value**: The presence of an air bronchogram confirms that the pathology is definitely **intrapulmonary** (within the lung tissue itself) rather than in the pleural space or mediastinum. 
*   **Appearance**: It is frequently observed as scattered, linear translucencies rather than a perfectly continuous branching tree. 

### Imaging Modalities
*   **Chest Radiograph (CXR)**: Appears as dark, branching linear lucencies within a larger area of white consolidation. 
*   **Computed Tomography (CT)**: Exquisitely demonstrates patent, air-filled bronchi traversing through areas of widespread high-attenuation consolidation.
*   **Ultrasound (USG)**: Within a consolidated (hepatized) lung, air bronchograms appear as highly **echogenic (bright) linear structures**. 

### Causes of an Air Bronchogram

To easily remember the diverse etiologies that can fill the alveolar spaces while sparing the bronchi, use the mnemonic **CHIP PALM**:

*   **C** - **C**onsolidation (Infective Pneumonia)
*   **H** - **H**yaline Membrane Disease / **H**emorrhage 
*   **I** - **I**nfarction
*   **P** - **P**ulmonary Edema
*   **P** - **P**roteinosis (Alveolar)
*   **A** - **A**RDS (Acute Respiratory Distress Syndrome)
*   **L** - **L**ymphoma / **L**ow-grade Bronchoalveolar Carcinoma
*   **M** - **M**assive Fibrosis (Radiation/Fibrosing alveolitis)

<br>

| Pathology Category | Specific Conditions | Radiological Explanation & Pearls |
| :--- | :--- | :--- |
| **Infective** | <ul><li>Lobar Pneumonia (Most Common)</li><li>Bronchopneumonia</li><li>Round pneumonia (in children)</li></ul> | <ul><li>Bacterial pneumonias (e.g., Pneumococcus, Klebsiella) fill acini with purulent exudate but leave airways open.</li><li>Collateral air drift allows for the spread of consolidation without volume loss.</li></ul> |
| **Fluid & Edema** | <ul><li>Pulmonary Edema</li><li>Adult Respiratory Distress Syndrome (ARDS)</li><li>Hyaline Membrane Disease (HMD)</li></ul> | <ul><li>Transudative or exudative fluid floods the alveoli.</li><li>In HMD (surfactant deficiency in neonates), microatelectasis of alveoli occurs while central airways remain patent, creating a prominent air bronchogram.</li></ul> |
| **Neoplastic** | <ul><li>Bronchoalveolar Carcinoma (Low-grade)</li><li>Pulmonary Lymphoma</li></ul> | <ul><li>Typically, tumors cause obstruction (erasing the air bronchogram). However, alveolar cell carcinoma and lymphoma grow *along* the alveolar septa or fill the air spaces without completely obstructing the central airways.</li></ul> |
| **Vascular / Hemorrhage** | <ul><li>Pulmonary Hemorrhage</li><li>Pulmonary Infarction</li></ul> | <ul><li>Blood fills the alveolar spaces (e.g., Goodpasture's syndrome, vasculitis, contusions).</li></ul> |
| **Interstitial & Others** | <ul><li>Sarcoidosis</li><li>Fibrosing Alveolitis</li><li>Radiation Fibrosis</li><li>Alveolar Proteinosis</li></ul> | <ul><li>Dense interstitial fibrosis (cicatrisation) can cause crowding of patent airways against scarred lung.</li><li>Alveolar proteinosis fills the spaces with lipoproteinaceous material.</li></ul> |

### When is an Air Bronchogram ABSENT?

Understanding when this sign is absent is just as important for differential diagnosis:

1.  **Resorption Collapse (Atelectasis)**: If a central airway is obstructed (e.g., by a squamous cell carcinoma, inhaled foreign body, or dense mucus plug), the air distal to the obstruction is completely resorbed by the pulmonary capillaries. The lung collapses, fluid eventually replaces the air, and the airway itself becomes opaque. Therefore, an air bronchogram is **almost never seen** in resorption collapse. 
2.  **Pleural Effusions**: Fluid in the pleural cavity compresses the lung from the outside. Because the pathology is outside the lung parenchyma, you will not see air bronchograms within the pleural opacity. 
3.  **Most Solid Tumors**: Except for the specific neoplastic exceptions mentioned above (Lymphoma, Bronchoalveolar carcinoma), most primary lung tumors and metastases present as solid masses that obliterate both the alveoli and the bronchi, preventing the formation of an air bronchogram. 

*Note: While absent in resorption collapse, an air bronchogram is a usual finding in passive and adhesive collapse, and may be observed in severe cicatrisation (fibrotic) collapse.*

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
