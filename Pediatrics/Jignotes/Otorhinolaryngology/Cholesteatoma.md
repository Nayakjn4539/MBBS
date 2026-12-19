---
status: pending
tags: []
subject: Pediatrics
topic: Otorhinolaryngology
up: 306
---

# Cholesteatoma

### Definition and Pathophysiology
A cholesteatoma is a destructive and expanding sac of squamous epithelium that extends from the [[tympanic membrane]] into the [[middle ear]]. Despite its name, it is not a true tumor but rather a cystic lesion that can cause serious morbidity through its slow expansion and destruction of the surrounding bone.

### Etiology and Pathogenesis
*   **Acquired Origin:** It is most commonly acquired and is closely related to underlying eustachian tube dysfunction.
*   **Mechanisms of Formation:** It may arise from the extension of a tympanic membrane retraction pocket or from the aberrant inward migration of normal epithelium.
*   **Association with Perforations:** Cholesteatoma formation is strongly associated with marginal perforations and perforations affecting the posterosuperior tympanic membrane. 
*   **Disease Classification:** It is the hallmark of **atticoantral disease**, which is classified as an unsafe type of [[Otitis Media#Chronic Otitis Media|chronic otitis media]] due to its high risk of intratemporal and intracranial complications.

### Clinical Features
Patients typically present with:
*   A chronically draining ear (mucoid or mucopurulent otorrhea).
*   [[Hearing loss]].

### Diagnosis
*   **Otoscopy:** Diagnosis is primarily clinical, established by the visualization of keratin debris or flakes in the middle ear or pars flaccida.
*   **Imaging:** A [[Computed Tomographyscan|Computed tomography]] (CT) scan of the temporal bone is essential. It outlines the extent of the cholesteatoma within the middle ear, mastoid air cells, and adjacent structures, which is critical for preoperative planning.

> [!warning] Diagram Alert
> Otoscopic view showing keratin debris and granulation tissue arising from the posterosuperior margin of a tympanic membrane perforation and extending into the middle ear, suggestive of cholesteatoma

### Complications
The slow, erosive nature of a cholesteatoma can lead to severe local and intracranial complications. 

*   **Hearing Loss**: 
    *   **[[Conductive hearing loss]]** is common and results from ossicular erosion leading to discontinuity.
    *   **[[Sensorineural hearing loss]]** can occur if the cholesteatoma erodes into the labyrinth.
*   **Labyrinthine Fistula**: Caused by the erosion of the [[inner ear]] by the expanding sac. It classically presents with [[vertigo]] and sensorineural hearing loss.
*   **Facial Nerve Paralysis**: Arises from the erosion of the bony canal surrounding the facial nerve within the temporal bone.
*   **[[Brain Abscess]]**: A potentially lethal intracranial complication that is almost exclusively associated with unsafe chronic suppurative otitis media with cholesteatoma.

*Mnemonic to remember Cholesteatoma complications: **H**e **F**eels **L**ost & **B**roken*
*   **H**earing loss
*   **F**acial nerve paralysis
*   **L**abyrinthine fistula
*   **B**rain abscess

### Management
Medical therapy is generally ineffective for the definitive treatment of a cholesteatoma. The mainstay of management is surgical intervention. 

*   **Primary Goal:** The primary objective of therapy is to completely remove the cholesteatoma to create a "safe ear" and achieve a dry, infection-free cavity.
*   **Secondary Goal:** Restoration of hearing is considered a secondary goal.
*   **Surgical Procedures:**
    *   Standard management involves a [[mastoidectomy]] and physical removal of the cholesteatoma sac.
    *   If complicated by facial nerve paralysis, a modified radical mastoidectomy combined with facial nerve decompression is required.
    *   If a labyrinthine fistula or labyrinthitis develops, urgent surgical intervention via mastoidectomy, along with systemic antibiotics, is indicated.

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
