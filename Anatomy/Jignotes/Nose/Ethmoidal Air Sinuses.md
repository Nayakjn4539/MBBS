---
status: pending
tags: []
subject: Anatomy
topic: Nose
up: 1182
---
# Ethmoidal Air Sinuses

The ethmoidal air sinuses are a collection of numerous thin-walled, intercommunicating air-filled cavities (cells) located within the labyrinths of the [[Ethmoid bone]]. They are strategically situated between the upper part of the nasal cavity and the medial walls of the orbits, playing a role in lightening the skull, providing vocal resonance, and humidifying inspired air.

#### Classification and Drainage

The ethmoidal air cells are anatomically divided into three groups based on their location and the specific areas where they drain into the lateral wall of the nasal cavity.

| Group of Sinuses                | Location / Anatomical Features                                                                         | Site of Drainage in Nasal Cavity                                                   |
| :------------------------------ | :----------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------- |
| **Anterior Ethmoidal Sinuses**  | Located in the anterior part of the ethmoidal labyrinth.                                               | Anterior part of the Hiatus semilunaris in the Middle meatus.              |
| **Middle Ethmoidal Sinuses**    | Produce a prominent rounded bony elevation on the lateral nasal wall known as the _bulla ethmoidalis_. | On or directly above the upper margin of the ethmoidal bulla in the middle meatus. |
| **Posterior Ethmoidal Sinuses** | Located posteriorly; fewer in number but generally larger in size.                                     | Superior meatus.                                                                   |

**Mnemonic for Ethmoidal Drainage:** **AM in the Middle, PS is Superior!**

- **A**nterior and **M**iddle ethmoidal sinuses drain into the **Middle** meatus.
- **P**osterior ethmoidal sinuses drain into the **S**uperior meatus (**PS**).

> [!warning] Diagram Alert
> coronal section of the face showing the ethmoidal labyrinths between the orbits and nasal cavity with arrows indicating their drainage pathways

#### Articulations Completing the Air Cells

The ethmoidal air cells are often incomplete bony spaces at the margins of the ethmoid labyrinth. They are completed by articulating with adjacent facial and cranial bones:

- **Superiorly:** Orbital plate of the frontal bone.
- **Anteriorly:** Frontal process of the maxilla and the lacrimal bone.
- **Posteriorly:** Sphenoidal conchae.
- **Inferiorly:** Nasal surface of the maxilla.
- **Laterally:** Completed by the _lamina papyracea_ (the extremely thin, paper-like orbital plate of the ethmoid bone) which forms the medial wall of the orbit.

#### Important Anatomical Variants

- **Agger Nasi Cells:** The most anteriorly located anterior ethmoidal air cells, situated anterior to the ethmoidal bulla.
- **Haller Cells (Infraorbital Ethmoidal Cells):** Ethmoidal cells that extend laterally into the roof of the maxillary sinus and floor of the orbit. They can potentially narrow the ethmoidal infundibulum and obstruct the drainage of the maxillary sinus.
- **Onodi Cells (Sphenoethmoidal cell):** A posterior ethmoidal sinus that extends unusually far backward, lying superior and lateral to the sphenoid sinus. They are highly clinically significant because the optic nerve and internal carotid artery may lie intimately related to their lateral wall.

#### Blood Supply and Lymphatic Drainage

- **Arterial Supply:** Branches of the ophthalmic artery, specifically the _anterior and posterior ethmoidal arteries_.
- **Venous Drainage:** Anterior and posterior ethmoidal veins, which drain into the superior ophthalmic vein and subsequently into the cavernous sinus.
- **Lymphatic Drainage:** Lymphatics primarily drain into the submandibular and retropharyngeal lymph nodes.

#### Nerve Supply

Sensory innervation is provided by the Ophthalmic nerve (the V1 division of the trigeminal nerve) via:

- **Anterior ethmoidal nerve** (a branch of the nasociliary nerve).
- **Posterior ethmoidal nerve** (a branch of the nasociliary nerve).

#### Clinical Anatomy

- **Ethmoidal Sinusitis & Referred Pain:** Infection of these air cells can easily spread due to their thin bony walls. Pain from ethmoidal sinusitis is typically referred to the medial side of the orbit or the forehead. This occurs because both the ethmoidal sinuses and the skin of the forehead/medial orbit share sensory innervation from the ophthalmic division of the trigeminal nerve.
- **Orbital Cellulitis:** The lateral wall of the ethmoidal labyrinth (lamina papyracea) is extremely thin. Infections from the ethmoidal sinuses can easily erode through this thin bone, spreading into the orbit and causing orbital cellulitis, which often presents as severe edema of the eyelids and exophthalmos (protrusion of the eyeball).
- **Surgical Risk during Endoscopic Sinus Surgery (FESS):** Because of the proximity of the posterior ethmoidal cells (especially Onodi cells) to the optic nerve and internal carotid artery, surgical clearance of the posterior ethmoid carries a critical risk of catastrophic bleeding or blindness if these structures are inadvertently damaged. Furthermore, damage to the cribriform plate superiorly can lead to a cerebrospinal fluid (CSF) leak (CSF rhinorrhea) and potential meningitis.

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
