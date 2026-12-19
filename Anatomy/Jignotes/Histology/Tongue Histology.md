---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 116
---

# Tongue Histology

### General Architecture of the Tongue

The tongue is a highly mobile, mucomuscular organ primarily responsible for taste, speech, mastication, deglutition, and cleansing of the mouth. 

Histologically, the tongue consists of a central core of skeletal muscle fibers covered by a specialized mucous membrane. The dorsal surface is divided into an anterior two-thirds (oral part) and a posterior one-third (pharyngeal part) by a V-shaped groove known as the sulcus terminalis. At the apex of the sulcus terminalis lies a small depression called the foramen cecum, representing the embryological remnant of the thyroglossal duct. 

*   **Epithelium:** The mucosal surface of the tongue is predominantly lined by stratified squamous nonkeratinized epithelium. 
*   **Lamina Propria:** Beneath the epithelium lies the lamina propria, a layer of loose connective tissue carrying blood vessels, nerves, and lymphatic channels. 
*   **Musculature:** The core of the tongue is composed of intrinsic and extrinsic skeletal muscles. Striated muscle bundles are arranged uniquely in three planes—longitudinal, transverse, and vertical—allowing for complex flexibility and multi-directional movements. 

> [!warning] Diagram Alert
> Histological section of the tongue showing different types of papillae, skeletal muscle arrangement, and taste buds

---

### Lingual Papillae

The anterior two-thirds of the dorsal surface is distinctly rough due to the presence of numerous surface elevations called papillae. There are four main types of [[lingual papillae]]:

#### 1. Filiform Papillae
*   **Structure:** Smallest and most numerous cone-shaped projections covering the entire dorsal surface. 
*   **Epithelium:** Covered by highly keratinized [[stratified squamous epithelium]].
*   **Function:** Provide friction and mechanical grip during mastication.
*   **Note:** They completely lack [[taste buds]].

#### 2. Fungiform Papillae
*   **Structure:** Mushroom-shaped elevations scattered among the filiform papillae, concentrated mainly at the tip and lateral margins of the tongue.
*   **Epithelium:** Covered by nonkeratinized stratified squamous epithelium allowing the underlying highly vascular lamina propria to give them a characteristic reddish appearance in life.
*   **Function:** Contain taste buds located on their apical surface.

#### 3. Circumvallate Papillae
*   **Structure:** The largest papillae, numbering only 10 to 12, arranged in a V-shaped row just anterior to the sulcus terminalis.
*   **Features:** They are large, dome-shaped structures sunk into the mucosal surface, surrounded by a deep circular furrow or trench. 
*   **Glandular Association:** The ducts of von Ebner's glands (specialized [[serous glands]]) open into the base of this circular furrow to continuously wash out dissolved tastants.
*   **Function:** The lateral walls of these papillae are packed with numerous taste buds.

#### 4. Foliate Papillae
*   **Structure:** Present as parallel rows of ridges near the lateral margins of the tongue, just in front of the sulcus terminalis.
*   **Features:** Although well-developed in certain mammals (like rabbits), they are rudimentary in humans.

*Mnemonic to remember the papillae:* **C**ats **F**ind **F**ishy **F**lavors 
(**C**ircumvallate, **F**ungiform, **F**iliform, **F**oliate)

| Feature | Filiform Papillae | Fungiform Papillae | Circumvallate Papillae | Foliate Papillae |
| :--- | :--- | :--- | :--- | :--- |
| **Shape** | Conical / Thread-like | Mushroom-shaped | Dome-shaped with a trench | Parallel ridges |
| **Abundance** | Most numerous | Moderate | Fewest (10-12) | Rudimentary in humans |
| **Location** | Entire dorsum | Tip and lateral margins | Anterior to sulcus terminalis | Lateral margins |
| **Taste Buds** | Absent | Present (apical) | Present (lateral walls) | Present (lateral walls) |

---

### Taste Buds

Taste buds are intraepithelial, onion-like neurosensory structures extending through the full thickness of the epithelium. They open to the surface via a small opening called a taste pore. 

Histologically, a taste bud comprises three primary cell types:
1.  **Neuroepithelial cells (Sensory cells):** Elongated cells with apical microvilli extending into the taste pore. Their basal portions synapse directly with afferent sensory nerve fibers of the facial, glossopharyngeal, and vagus nerves. They have a lifespan of roughly 10 days.
2.  **Supporting cells (Sustentacular cells):** Tall cells located mainly at the periphery of the taste bud. They secrete glycosaminoglycans into the taste pore.
3.  **Basal cells:** Small, round stem cells situated at the base of the taste bud that divide and differentiate to replace worn-out neuroepithelial and supporting cells.

*Mnemonic for Taste Bud Cells:* **N**ever **S**top **B**iting 
(**N**euroepithelial, **S**upporting, **B**asal)

---

### Glands and Lymphoid Tissue of the Tongue

#### Lingual Glands
Scattered throughout the muscle core and lamina propria are various minor salivary glands:
*   **von Ebner's glands:** Purely serous glands located deeply beneath the circumvallate papillae. Their watery secretions empty into the circumvallate trenches to clear food debris and facilitate new taste perception.
*   **Posterior lingual glands:** Mainly mucous glands that open onto the dorsal surface of the tongue.
*   **Anterior lingual glands (Glands of Blandin-Nuhn):** Mixed mucoserous glands located near the ventral tip of the tongue.

#### Lingual Tonsil
The posterior one-third (pharyngeal part) of the tongue is completely devoid of papillae. Instead, its mucosal surface appears nodular and irregular due to underlying lymphatic aggregations in the lamina propria. These lymphoid nodules form the lingual tonsil, which functions as the anteroinferior component of [[Waldeyer's ring]] (a defensive circle of lymphoid tissue guarding the oropharyngeal isthmus).

---

### Clinical Anatomy & Pathological Correlations

*   **Glossitis:** Inflammation of the tongue, frequently resulting in a smooth, reddish appearance due to the atrophy and loss of filiform papillae. Commonly seen in severe nutritional deficiencies (e.g., Vitamin B12, Iron).
*   **Black Hairy Tongue:** Hypertrophy and elongation of the keratinized tips of the filiform papillae, combined with colonization by chromogenic bacteria or fungi. Can be seen in AIDS or following heavy tobacco and antibiotic use.
*   **[[Ankyloglossia]] (Tongue-tie):** A developmental anomaly where the lingual frenulum extends to the tip of the tongue, improperly anchoring it to the floor of the mouth and potentially impairing speech.
*   **Clinical Observation:** The undersurface of the tongue has a thin, highly vascular mucous membrane, making it an excellent site for observing clinical signs such as jaundice or for the sublingual administration of medications (like sorbitrate for angina pectoris), bypassing the portal circulation.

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
