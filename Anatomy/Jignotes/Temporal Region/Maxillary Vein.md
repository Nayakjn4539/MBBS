---
status: pending
tags: []
subject: Anatomy
topic: Temporal Region
up: 1143
---
# Maxillary Vein

#### Formation and Origin
The maxillary vein is a short but major venous trunk of the head and neck. It is formed by the confluence of the veins from the pterygoid venous plexus located within the infratemporal fossa. 

#### Anatomical Course and Relations
*   **Initial Course:** After arising from the posterior aspect of the pterygoid venous plexus, the maxillary vein passes backward.
*   **Relations:** It accompanies the first part (mandibular part) of the maxillary artery. It typically courses horizontally between the sphenomandibular ligament medially and the neck of the mandible laterally.
*   **Entry:** It then enters the deep anterior surface of the [[parotid gland]].

#### Termination
Within the substance of the parotid gland, the maxillary vein unites with the superficial temporal vein (which descends from the scalp and temple region) to form the retromandibular vein.

> [!warning] Diagram Alert
> course and formation of the maxillary vein from the pterygoid plexus and its union with the superficial temporal vein to form the retromandibular vein

#### Tributaries and Drainage Area
Because the maxillary vein is the primary outflow tract for the pterygoid venous plexus, it indirectly drains the extensive territories supplied by the maxillary artery. 
1.  **Deep structures of the face:** Muscles of mastication (masseter, temporalis, medial and lateral pterygoids).
2.  **Oral cavity and Nasal cavity:** Upper and lower teeth and gums, palate, and the roof/lateral walls of the nasal cavity.
3.  **Meninges:** Drains the middle meningeal veins which accompany the middle meningeal artery from the cranial cavity.

#### Anatomical Summary Table

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Confluence of the pterygoid venous plexus |
| **Location** | Infratemporal fossa and parotid region |
| **Arterial Companion** | First part of the Maxillary Artery |
| **Major Uniting Vein** | Superficial temporal vein |
| **Termination** | Forms the retromandibular vein |

#### Clinical Anatomy

*   **Spread of Infection (Cavernous Sinus Thrombosis):** The pterygoid venous plexus, which empties into the maxillary vein, communicates directly with the intracranial [[cavernous sinus]] via emissary veins (such as those passing through the foramen ovale and the sphenoidal emissary foramen). Because these veins are valveless, infections from the deep face or upper teeth can travel retrograde through the pterygoid plexus into the cranial cavity, leading to life-threatening cavernous sinus thrombosis.
*   **Surgical Risk in Infratemporal Fossa:** During surgeries involving the temporomandibular joint (TMJ), mandibular condyle, or parotid gland, the maxillary vein is at risk of iatrogenic injury due to its proximity to the neck of the mandible. Profuse bleeding can occur if the associated pterygoid plexus or maxillary vein is ruptured.

#### Mnemonic for Retromandibular Vein Formation
To remember the veins that unite to form the retromandibular vein:
***S**uper **M**odels **R**etire*
*   **S**uperficial temporal vein
*   **M**axillary vein
*   **R**etromandibular vein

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
