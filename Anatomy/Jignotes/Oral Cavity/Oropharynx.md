---
status: pending
tags: []
subject: Anatomy
topic: Oral Cavity
up: 1157
---
# Oropharynx

The oropharynx is the middle portion of the muscular pharynx, positioned strategically behind the oral cavity. It serves as a crucial crossroads for both the respiratory and digestive tracts, allowing the passage of air and food. 

#### Extent and Boundaries
The oropharynx occupies a central position within the pharyngeal tube and spans specific anatomical landmarks:
*   **Superior Extent:** It begins just below the soft palate.
*   **Inferior Extent:** It extends down to the level of the upper border of the epiglottis.
*   **Anterior Wall:** It is largely incomplete as it communicates directly with the oral cavity through the oropharyngeal isthmus. The posterior one-third (pharyngeal part) of the tongue also forms part of its anterior boundary.
*   **Posterior Wall:** It rests against the prevertebral fascia, lying level with the bodies of the second cervical vertebra (C2) and the upper part of the third cervical vertebra (C3).
*   **Lateral Wall:** The lateral walls are marked by the palatopharyngeal arches and the tonsillar fossae, which lodge the [[palatine tonsil]] on each side.

> [!warning] Diagram Alert
> sagittal section of the head and neck showing the boundaries of the oropharynx, soft palate, and epiglottis

#### The Oropharyngeal Isthmus (Isthmus of Fauces)
The oropharyngeal isthmus forms the anatomical boundary and communication point between the oral cavity proper and the oropharynx. 
1.  **Superiorly:** Bounded by the inferior surface of the soft palate.
2.  **Inferiorly:** Bounded by the dorsum of the tongue.
3.  **Laterally:** Bounded by the palatoglossal arches (anterior pillars of the fauces), which contain the palatoglossus muscle and its covering mucous membrane. 

*Functional Importance:* The approximation of the right and left palatoglossal arches effectively shuts off the mouth from the oropharynx. This sphincter-like action is an essential, involuntary step for proper [[deglutition]] (swallowing), preventing food from returning into the mouth.

#### Microanatomy and Features
The structural lining of the oropharynx is adapted to withstand the mechanical friction of food boluses.
*   **Lining Epithelium:** It is lined entirely by stratified squamous nonkeratinized epithelium. 
*   **Lymphatic Tissue:** The oropharynx contains major components of Waldeyer's lymphatic ring, specifically the paired palatine tonsils on the lateral walls and the lingual tonsil located on the posterior part of the tongue. These tissues provide local immunological defense against ingested or inhaled pathogens.

#### Nerve Supply
The sensory and motor innervation to the oropharynx is primarily supplied via the pharyngeal plexus.
*   **Cranial Nerves:** It receives nerve supply from the glossopharyngeal nerve (IX) and the vagus nerve (X). 
*   *Note:* The glossopharyngeal nerve is responsible for the afferent (sensory) limb of the gag reflex, while the vagus nerve acts as the efferent (motor) limb triggered upon touching the oropharyngeal mucosa.

***

### Summary of Oropharyngeal Anatomy

| Feature | Anatomical Description |
| :--- | :--- |
| **Location** | Posterior to the oral cavity |
| **Vertical Extent** | From the soft palate to the upper border of the epiglottis |
| **Anterior Communication** | Oral cavity (via the oropharyngeal isthmus) |
| **Superior Communication** | Nasopharynx |
| **Inferior Communication** | Laryngopharynx |
| **Major Contents** | Palatine tonsils, lingual tonsils |
| **Epithelium** | Stratified squamous nonkeratinized epithelium |
| **Innervation** | Cranial Nerves IX (Glossopharyngeal) and X (Vagus) |

> **Mnemonic for Waldeyer’s Ring (Lymphoid tissue around the Oropharynx and Nasopharynx):**
> **"PPLT"** (People Have Tonsils)
> *   **P**haryngeal tonsil 
> *   **P**alatine tonsil
> *   **L**ingual tonsil
> *   **T**ubal tonsil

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
