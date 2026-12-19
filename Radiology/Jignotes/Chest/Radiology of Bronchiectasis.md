---
status: pending
tags: []
subject: Radiology
topic: Chest
up: 96
---

# Radiology of Bronchiectasis

**Definition and Pathophysiology**
Bronchiectasis is defined as the permanent and irreversible dilatation of one or more bronchi. It is typically the sequela of severe, recurrent, or chronic pulmonary infections that lead to the destruction of the elastic and muscular components of the bronchial wall. 

### Morphological Classification
Bronchiectasis is classified into three progressive pathological subtypes based on the morphology of the damaged airways.

| Subtype | Pathological Description | Key Imaging Signs |
| :--- | :--- | :--- |
| **Cylindrical (Tubular)** | Relatively uniform, parallel-walled airway dilatation without normal tapering. | *Tram-track sign* (longitudinal view)<br>*Signet-ring sign* (cross-sectional view) |
| **Varicose** | Irregularly dilated bronchi with constrictions, causing the bronchial lumen to assume a beaded configuration. | *String of beads sign* (long axis view) |
| **Cystic (Saccular)** | Severe form where airways terminate as round cysts or large sac-like structures. | *Cluster of grapes sign*<br>Air-fluid levels within ring shadows |

### Etiology and Causes
The underlying causes of bronchiectasis are diverse and range from acquired infections to congenital syndromes. 

*   **Post-infective:** A major cause, heavily associated with childhood pneumonias (measles, pertussis), severe bacterial pneumonias (Staphylococcus, Klebsiella), and Tuberculosis (TB). *Mycobacterium avium complex* (MAC) can cause middle lobe and lingular bronchiectasis, classically in older women (*Lady Windermere syndrome*).
*   **Congenital and Genetic Anomalies:**
    *   *Cystic Fibrosis (CF):* Causes widespread, thick viscous mucous plugging and recurrent infections.
    *   *Primary Ciliary Dyskinesia:* Results in poor mucociliary clearance. It features the classic triad of **Kartagener Syndrome**: Bronchiectasis, Dextrocardia, and Chronic Sinusitis.
    *   *Mounier-Kuhn Syndrome (Tracheobronchomegaly):* Grossly dilated trachea (>3 cm) and main bronchi with diverticulosis.
    *   *Williams-Campbell Syndrome:* Caused by congenital bronchial cartilage deficiency.
    *   *Alpha-1 Antitrypsin Deficiency:* Often associated with basal panlobular emphysema.
*   **Immunological:** Allergic Bronchopulmonary Aspergillosis (ABPA) causes a hypersensitivity reaction to *Aspergillus*, leading to central bronchiectasis heavily packed with mucous. 
*   **Traction Bronchiectasis:** Occurs mechanically when fibrous scar tissue in the lung interstitium pulls the airways outward. Commonly seen in Usual Interstitial Pneumonia (UIP), radiation fibrosis, and late-stage Sarcoidosis.
*   **Secondary to Bronchial Obstruction:** Post-obstructive damage resulting from inhaled foreign bodies, broncholithiasis, or slow-growing central neoplasms.

### Zonal Predominance
Identifying the primary location of bronchiectatic changes helps narrow down the differential diagnosis. 

***Mnemonic for Upper Lobe Predominance: "CAST"***
*   **C**ystic Fibrosis
*   **A**BPA (Allergic Bronchopulmonary Aspergillosis - affects central bronchi)
*   **S**arcoidosis (Traction bronchiectasis)
*   **T**uberculosis (Post-primary TB scarring)

***Mnemonic for Lower Lobe Predominance: "PICA"***
*   **P**ost-infective (childhood viral/bacterial pneumonias) / **P**rimary Ciliary Dyskinesia
*   **I**mmunodeficiency syndromes
*   **C**hronic Aspiration
*   **A**lpha-1 Antitrypsin deficiency

**Middle Zone / Lingula Predominance:**
*   *Mycobacterium avium complex* (MAC)
*   ABPA.

### Radiological Modalities
*   **High-Resolution CT (HRCT):** This is the **Investigation of Choice (IOC)** and the gold standard for diagnosing and assessing the severity of bronchiectasis.
*   **Plain Chest Radiograph (CXR):** Can be normal in mild disease but may show thickened bronchial walls, tramline shadows, or cystic ring shadows with air-fluid levels.
*   **Bronchography:** Historically the definitive test involving contrast inhalation, but it is now obsolete and completely superseded by HRCT.
*   **Bronchial Arteriography:** Used defensively to map bronchial artery hypertrophy and perform therapeutic embolization in patients suffering from life-threatening hemoptysis secondary to bronchiectasis.

### Key HRCT Imaging Signs
Thorough explanations of the classic signs seen on imaging:

1.  **Lack of Bronchial Tapering (The Cardinal Sign):** Normal bronchi taper as they travel peripherally. In bronchiectasis, the airways remain dilated and fail to taper as they course towards the lung periphery.
2.  **Signet-Ring Sign:** Viewed in cross-section, a normal bronchus is roughly the same diameter as its accompanying pulmonary artery branch. In bronchiectasis, the dilated bronchus becomes significantly larger than its adjacent artery, creating a "signet ring" appearance (the artery represents the "jewel" and the dilated bronchus represents the "ring").
3.  **Tram-Track (Tramline) Sign:** When a dilated, thickened bronchus is imaged along its longitudinal axis, its parallel walls resemble train tracks.
4.  **Peripheral Visibility:** Normal bronchi are not visible in the outer 1-2 cm of the lung field. Detecting a visible airway within 1 cm of the costal pleura is a strong indicator of bronchiectasis.
5.  **Glove Finger Sign (Finger-in-Glove):** Occurs when the dilated bronchi become completely impacted with thick, inspissated mucous. They appear as bulbous, branching, tubular V- or Y-shaped opacities. Highly characteristic of ABPA and Cystic Fibrosis.
6.  **String of Beads Sign:** Varicose bronchiectasis imaged in the long axis demonstrates irregular constrictions and dilatations, resembling a beaded necklace.
7.  **Cluster of Grapes Sign:** Associated with severe cystic bronchiectasis. Multiple thin-walled cystic spaces cluster together, mimicking a bunch of grapes.
8.  **Tree-in-Bud Pattern:** Represents mucous plugging and inflammation extending into the distal small airways (bronchioles).
9.  **Mosaic Attenuation:** Seen predominantly on expiratory HRCT scans. It reflects air trapping caused by inflammatory bronchiolitis and mucous plugging. The trapped air appears as lucent (darker) areas juxtaposed against normal or collapsed (denser) lung tissue.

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
