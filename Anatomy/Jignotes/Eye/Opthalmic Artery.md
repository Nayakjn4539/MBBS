---
status: pending
tags: []
subject: Anatomy
topic: Eye
up: 1203
---
# Opthalmic Artery

### Origin and Course
The ophthalmic artery is the primary blood supply to the structures of the orbit and the eye.
*   **Origin:** It arises as a branch of the [[Internal carotid artery]] just as it exits the cavernous sinus, medial to the anterior clinoid process.
*   **Entry into the Orbit:** It enters the orbit through the optic canal, positioned inferolateral to the optic nerve. 
*   **Course:** After entering the orbit, it continues forwards for a short distance before making a sharp medial turn, crossing (almost always) either over or under the optic nerve. The main trunk then travels along the medial wall of the orbit, situated between the superior oblique and lateral rectus muscles.
*   **Termination:** It terminates at the medial end of the upper eyelid by dividing into two terminal branches: the supratrochlear and dorsal nasal arteries.

> [!warning] Diagram Alert
> course of the ophthalmic artery and its branches within the bony orbit

### Branches of the Ophthalmic Artery
The ophthalmic artery gives off numerous branches that supply the globe, extraocular muscles, and surrounding orbital and facial structures. These branches frequently accompany sensory nerves of the same name.

| Branch | Description & Distribution |
| :--- | :--- |
| **Central artery of the retina** | The first and most vital branch of the ophthalmic artery. It initially runs below the optic nerve, pierces its dural sheath, and travels through the center of the nerve to reach the optic disc, where it divides into superior and inferior branches. |
| **Lacrimal artery** | A large branch that pierces the dura mater and runs along the lateral wall of the orbit. It supplies the lacrimal gland and gives off two zygomatic branches (zygomaticofacial and zygomaticotemporal) that enter canals in the zygomatic bone. |
| **Ciliary arteries** | Include the short and long posterior ciliary arteries and anterior ciliary arteries, which supply the uveal tract (choroid, ciliary body, and iris). |
| **Muscular branches** | Provide vascular supply to the [[Extraocular muscles]]. |
| **Supraorbital artery** | Travels superiorly to exit the orbit through the supraorbital notch (or foramen) alongside the supraorbital nerve, supplying the forehead and scalp. |
| **Ethmoidal arteries** | Divided into anterior and posterior ethmoidal arteries; they supply the ethmoidal air cells, frontal sinus, and upper nasal cavity. |
| **Meningeal branch** | Small branch that anastomoses with the middle meningeal artery. |
| **Medial palpebral arteries** | Supply the medial aspect of the upper and lower eyelids. |
| **Supratrochlear artery** | One of the two terminal branches. Exits the medial orbit to supply the forehead. |
| **Dorsal nasal artery** | The other terminal branch. Exits the orbit to supply the upper part of the nose and anastomoses with the angular artery (a branch of the facial artery). |

### Mnemonic for Ophthalmic Artery Branches
To remember the major branches easily, use the mnemonic **"DR. SCALP ME"**:
*   **D**orsal nasal (terminal)
*   **R**etinal (Central artery of the retina)
*   **S**upraorbital / **S**upratrochlear (terminal)
*   **C**iliary (anterior, long/short posterior)
*   **A**nterior / posterior ethmoidal
*   **L**acrimal
*   **P**alpebral (medial)
*   **M**uscular
*   **E**xtra (Meningeal branch)

### Clinical Anatomy
*   **Central Retinal Artery Occlusion (CRAO):** The central artery of the retina is a true [[End artery]], meaning it does not have effective functional anastomoses with other arteries. Occlusion of this artery (e.g., via an embolus) results in sudden, painless, and complete blindness in the affected eye. The intraocular portion of this artery can be directly visualized in a living patient using an ophthalmoscope. 
*   **Anastomotic Networks:** The terminal branches of the ophthalmic artery (supratrochlear and dorsal nasal) anastomose with branches of the external carotid artery (such as the facial artery) on the face. This provides a potential collateral circulation pathway between the internal and external carotid systems.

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
