---
status: pending
tags: []
subject: Anatomy
topic: Ear
up: 1192
---
# Cochlear Duct

### Cochlear Duct (Scala Media)

The **cochlear duct**, also known as the scala media, is a highly specialized spiral tube forming the central part of the cochlear canal within the internal ear. It is a vital component of the membranous labyrinth and plays a crucial role in the auditory system by housing the end organ of hearing. 

#### Boundaries of the Cochlear Duct
In cross-section, the cochlear duct is triangular and is positioned centrally between two perilymph-filled compartments: the scala vestibuli and the scala tympani. It is completely filled with Endolymph. 

| Boundary | Anatomical Structure | Description |
| :--- | :--- | :--- |
| **Roof** | Vestibular membrane (Reissner's membrane) | Extends from the spiral lamina to the lateral wall of the cochlear canal; completely separates the cochlear duct from the scala vestibuli. |
| **Floor** | Basilar membrane | A fibrous sheet that extends from the free edge of the osseous spiral lamina to the spiral ligament; supports the end organ of hearing. |
| **Outer Wall** | Bony wall of the cochlea & Stria vascularis | Formed by the thickened endosteum (spiral ligament) and the stria vascularis, a highly vascularized zone responsible for producing endolymph. |

> **Mnemonic:** To remember the compartments and their fluids: **V**ery **P**oor **M**en **E**at **T**errible **P**asta. 
> Scala **V**estibuli = **P**erilymph; Scala **M**edia = **E**ndolymph; Scala **T**ympani = **P**erilymph.

#### Key Anatomical Features of the Cochlear Duct
*   **Ductus Reuniens:** A narrow duct that anatomically connects the basal end of the cochlear duct to the saccule located within the vestibule.
*   **Spiral Limbus:** A thickening of periosteum that bulges into the scala media from the inner angle between the origins of the vestibular membrane and the basilar membrane. It serves as the attachment point for the tectorial membrane.
*   **Stria Vascularis:** Located on the lateral wall, this is a unique stratified epithelium that contains an intraepithelial capillary network. It is the site of endolymph production.

> [!warning] Diagram Alert
> transverse section of the cochlear duct showing the scala media, scala tympani, scala vestibuli, basilar membrane, Reissner's membrane, and the cellular arrangement of the organ of Corti

#### The [[Organ of Corti]] (Spiral Organ)
The organ of Corti is the sensory epithelium responsible for hearing. It is situated on the basilar membrane and extends in a continuous spiral manner along the turns of the cochlea. It is innervated by peripheral processes of bipolar neurons whose cell bodies lie in the Spiral ganglion, and whose central processes bundle to form the cochlear nerve.

The organ of Corti is composed of highly specialized sensory hair cells and varied supporting cells:

**1. Supporting Cells:**
*   **Pillar Cells (Rod Cells):** Rest on the basilar membrane and enclose a triangular tunnel called the *tunnel of Corti*, which contains a fluid called cortilymph.
*   **Phalangeal Cells of Deiters:** Rest directly on the basilar membrane and mechanically support the outer hair cells.
*   **Hensen Cells:** Tall columnar cells that support the phalangeal cells and outer hair cells laterally.
*   **Cells of Claudius:** Cuboidal cells lying lateral to the Hensen cells.
*   **Böttcher Cells:** Polygonal cells that lie deep to the cells of Claudius, resting directly on the basilar membrane.

**2. Receptor Cells (Hair Cells):**
*   **Inner Hair Cells:** Arranged in a single distinct row; flask-shaped.
*   **Outer Hair Cells:** Arranged in 3 to 4 rows; predominantly columnar or pyriform in shape. 
*   **Surface modifications:** Hair cells do not touch the basilar membrane; they rest on phalangeal cells. Their apical surfaces possess a thickened cuticular plate with a bundle of 30–100 stereocilia. 

**3. Tectorial Membrane:**
*   An acellular, gelatinous matrix attached medially to the spiral limbus. 
*   It overlies the hair cells, and the tallest stereocilia of the outer hair cells are firmly embedded within it.

#### Embryology and Development
*   **Origin:** The cochlear duct derives from the membranous labyrinth (specifically the otic vesicle/otocyst), which stems from surface ectoderm (neuroectoderm of the hindbrain region). The organ of Corti itself is specifically ectodermal in origin.
*   **Molecular Regulation:** The genes *Wnt* and *Shh* are essential for the proper formation of the cochlear duct and semicircular canals. Furthermore, retinoic acid plays a crucial role in establishing the anteroposterior differentiation of the otic vesicle.

#### Clinical Anatomy
*   **Meniere's Disease:** An abnormality in the production, circulation, or absorption of endolymph leads to endolymphatic hydrops (distension of the cochlear duct). This typically causes intermittent vertigo, sensorineural hearing loss, and tinnitus.
*   **Albinism and Deafness:** Endolymph is produced by the stria vascularis, a process that requires the presence of melanocytes. Congenital disorders of melanocytes (such as forms of albinism) can, therefore, be associated with sensorineural deafness.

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
