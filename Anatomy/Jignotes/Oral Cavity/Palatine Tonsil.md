---
status: pending
tags: []
subject: Anatomy
topic: Oral Cavity
up: 1161
---
# Palatine Tonsil

The **Palatine Tonsils** are bilateral, almond-shaped masses of lymphoid tissue situated on either side of the oropharynx. They form the lateral and largest components of Waldeyer's lymphatic ring, acting as a first line of immune defense against ingested and inhaled pathogens. 

### Location and Boundaries
The palatine tonsil occupies the **tonsillar fossa** (tonsillar sinus), a depression located in the lateral wall of the oropharynx.
*   **Anterior boundary:** Palatoglossal arch (containing the palatoglossus muscle).
*   **Posterior boundary:** Palatopharyngeal arch (containing the palatopharyngeus muscle).
*   **Apex (Superiorly):** Soft palate.
*   **Base (Inferiorly):** Dorsal surface of the posterior one-third of the tongue.

### Gross Anatomy: Surfaces and Poles
The tonsil presents with two surfaces and two poles:
*   **Medial Surface:** 
    *   Projects freely into the cavity of the oropharynx.
    *   Lined by stratified squamous nonkeratinized epithelium.
    *   Features 12 to 15 deep mucosal invaginations called **tonsillar crypts**. The largest of these is the **intratonsillar cleft**, which is a direct remnant of the embryonic pouch.
    *   Crypts often contain dead antigens, broken epithelial debris, and disarmed bacteria.
*   **Lateral (Deep) Surface:**
    *   Covered by a dense fibrous capsule.
    *   Rests on the **tonsillar bed**, which is primarily formed by the superior constrictor muscle of the pharynx and the pharyngobasilar fascia. 
    *   The styloglossus and glossopharyngeal nerve lie deep to the superior constrictor muscle here.
*   **Upper Pole:** Extends towards the soft palate.
*   **Lower Pole:** Attached to the base of the tongue.

> [!warning] Diagram Alert
> coronal section of the palatine tonsil showing its medial surface with crypts, lateral fibrous capsule, and its anatomical relationship to the superior constrictor muscle forming the tonsillar bed

### Neurovascular Supply & Lymphatic Drainage
The palatine tonsil has a highly rich blood supply derived entirely from branches of the external carotid artery system.

| Supply Type | Anatomical Structures |
| :--- | :--- |
| **Arterial Supply** | **Tonsillar branch of the facial artery** (Main supply)<br>Ascending palatine artery (branch of facial artery)<br>Ascending pharyngeal artery (branch of external carotid)<br>Dorsal lingual branches (of the lingual artery)<br>Greater palatine artery (branch of maxillary artery) |
| **Venous Drainage** | Drains into the tonsillar and pterygoid venous plexuses.<br>The **external palatine vein** (paratonsillar vein) descends laterally from the soft palate and pierces the superior constrictor. It is a major source of bleeding during tonsillectomy. |
| **Lymphatic Drainage**| Efferent vessels pierce the superior constrictor and drain primarily into the jugulodigastric lymph node (the principal node of the tonsil) located in the upper deep cervical group. *Note: The tonsil has NO afferent lymphatic vessels.* |
| **Nerve Supply** | [[glossopharyngeal nerve]] (CN IX) and lesser palatine nerves (from the pterygopalatine ganglion). |

> **Mnemonic for Arterial Supply of the Tonsil:**
> "**T**onsils **A**re **A**lways **D**emanding **G**reat blood"
> **T**onsillar branch of facial
> **A**scending palatine
> **A**scending pharyngeal
> **D**orsal lingual
> **G**reater palatine

### Microscopic Anatomy (Histology)
*   **Epithelium:** The luminal (medial) surface is covered by thick, protective nonkeratinized stratified squamous epithelium.
*   **Crypts:** The epithelium dips deep into the underlying connective tissue, forming narrow branching crypts.
*   **Lymphatic tissue:** The lamina propria contains numerous coalescing lymphatic nodules (follicles). These nodules feature lighter-staining germinal centers where active B-lymphocyte proliferation occurs.
*   **Capsule:** A distinct fibrous capsule separates the lateral aspect of the lymphoid tissue from the underlying skeletal muscle fibers (superior constrictor).
*   **Salivary corpuscles:** Desquamated epithelial cells and lymphocytes mix with saliva in the crypts to form salivary corpuscles.

### Embryological Development
*   **Epithelium and Crypts:** Develop from the endoderm of the second pharyngeal pouch. The intratonsillar cleft specifically represents the persistent remnant of this pouch.
*   **Lymphoid Tissue and Stroma:** Develop from the surrounding local mesoderm (mesenchyme) of the second pharyngeal arch, which subsequently becomes infiltrated by lymphocytes.

### Applied and Clinical Anatomy
*   **Tonsillitis:** Acute inflammation of the palatine tonsils, commonly caused by viral or bacterial infections. The mouths of the crypts may become plugged with pus, appearing as prominent yellowish-white purulent spots on the medial surface of the tonsil.
*   **Peritonsillar Abscess (Quinsy):** Severe suppuration and pus accumulation in the peritonsillar space (outside the fibrous capsule, between the tonsil and the superior constrictor muscle). It pushes the tonsil medially and shifts the uvula to the contralateral side.
*   **Tonsillectomy:** Surgical excision of the palatine tonsil from its bed. 
    *   *Hemorrhage:* The external palatine (paratonsillar) vein or the tonsillar branch of the facial artery can bleed profusely during or after surgery.
    *   *Referred Pain:* Post-tonsillectomy pain or pain from tonsillitis is frequently referred to the middle ear. This occurs because both the palatine tonsil and the middle ear cavity share sensory innervation from the glossopharyngeal nerve (CN IX). 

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
