---
status: pending
tags: []
subject: Anatomy
topic: Ear
up: 1186
---
# Tympanic Membrane

### Introduction and Dimensions
The tympanic membrane, commonly known as the eardrum, is a thin, translucent, and obliquely placed partition that separates the External acoustic meatus from the [[Middle ear]]. 
*   **Size and Shape:** It is oval in shape, measuring approximately 9 × 10 mm.
*   **Angulation:** It is situated obliquely at an angle of roughly 55° to the floor of the meatus, facing downwards, forwards, and laterally. In infants, the membrane is directed mainly downwards because the bony meatus is not fully developed.
*   **Surfaces:** It features an outer concave surface and an inner convex surface. The point of maximum convexity on the inner surface is found at the tip of the handle of the malleus and is referred to as the **umbo**.

### Gross Anatomical Parts
Most of the membrane's circumference consists of a thickened fibrocartilaginous ring or anulus, which attaches to the tympanic sulcus of the temporal bone. The tympanic membrane is divided into two distinct areas:
1.  **Pars Flaccida (Shrapnell's membrane):** A small, triangular, and lax area located superiorly between the anterior and posterior malleolar folds. It is thinner as it lacks the middle fibrous layer. 
2.  **Pars Tensa:** The major, tightly stretched part of the tympanic membrane located inferior to the malleolar folds.

### Microanatomy and Embryological Derivation
The tympanic membrane is uniquely formed by the apposition of the tubotympanic recess and the first ectodermal cleft, making it a derivative of all three germ layers.
*   **Outer Cuticular Layer:** Derived from ectoderm. It consists of stratified squamous epithelium, continuous with the skin of the external meatus.
*   **Middle Fibrous Layer:** Derived from mesoderm. It features superficial radiating fibers and deep circular collagen fibers.
*   **Inner Mucous Layer:** Derived from endoderm. It is lined by low ciliated simple columnar epithelium.

### Neurovascular Supply
The neurovascular supply reflects the dual environment of the tympanic membrane (external vs. middle ear). 

| Surface | Arterial Supply | Nerve Supply |
| :--- | :--- | :--- |
| **Outer Surface** | Deep auricular branch of the [[Maxillary artery]]. | *Anterior half:* Auriculotemporal nerve. <br> *Posterior half:* Auricular branch of the vagus nerve. |
| **Inner Surface** | Anterior tympanic branch of the maxillary artery & Posterior tympanic branch of the stylomastoid artery. | Tympanic branch of the [[Glossopharyngeal nerve]] (via the tympanic plexus). |

*Note: Venous drainage follows the arteries to enter the external jugular, maxillary veins, and pterygoid venous plexus.*

### Clinical Anatomy
*   **Cone of Light:** During an otoscopic examination of a healthy ear, the concavity of the membrane reflects a bright "cone of light" located in the *anteroinferior quadrant*, with its apex resting at the umbo. 
*   **Myringotomy:** This is a surgical incision of the tympanic membrane used to drain pus from the middle ear. The incision is classically made in the *posteroinferior quadrant*, where the bulging is most prominent, to safely avoid the Chorda tympani nerve and the ossicular chain.
*   **Chorda Tympani Injury:** The chorda tympani nerve runs downwards and forwards across the inner surface of the membrane, passing medial to the neck of the malleus. If injured during myringotomy or trauma, the patient may lose taste sensation from the anterior two-thirds of the tongue and experience impaired salivary secretion.
*   **Myringoplasty:** Persistent perforations of the tympanic membrane (due to chronic suppurative otitis media) are repaired using a connective tissue graft (like temporalis fascia or tragal perichondrium) to restore its vibratory function.

> [!warning] Diagram Alert
> Cross section of the tympanic membrane showing its three histological layers, the external acoustic meatus laterally, the middle ear cavity medially, and the attached handle of the malleus at the umbo

**Mnemonic:** 
To remember the nerve supply of the **OUTER** surface of the tympanic membrane, think of an **ATV** driving on the outside of a drum:
**A** = **A**uriculotemporal nerve (anterior half)
**T** = **T**ympanic membrane outer surface
**V** = **V**agus nerve (auricular branch, posterior half)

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
