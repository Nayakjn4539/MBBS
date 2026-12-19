---
status: pending
tags: []
subject: Anatomy
topic: Ear
up: 1191
---
# Membranous Labyrinth

The membranous labyrinth is a continuous, highly complex closed system of epithelial sacs and ducts located within the cavities of the bony labyrinth. It is completely filled with endolymph and is separated from the surrounding bony walls by another fluid, the perilymph. 

> [!warning] Diagram Alert
> structural divisions of the membranous labyrinth showing cochlear duct saccule utricle semicircular ducts and endolymphatic sac

#### Embryological Origin
*   Develops from the **neuroectoderm** (surface ectoderm). 
*   **Otic placode** $\rightarrow$ **Otic pit** $\rightarrow$ **Otic vesicle (Otocyst)**.
*   The otic vesicle further differentiates into a dorsal vestibular part (forming the utricle, semicircular ducts, and endolymphatic duct) and a ventral cochlear part (forming the saccule and cochlear duct).

#### Major Components and Anatomical Divisions

The membranous labyrinth can be broadly divided into three main regions based on their location and function:

1.  **Anterior Part (Within the Bony Cochlea):**
    *   **Cochlear Duct (Scala Media):** A spirally arranged, cone-shaped triangular tube that makes $2\frac{3}{4}$ turns around the central bony core (modiolus).
    *   Connected to the saccule via the narrow *ductus reuniens*.
2.  **Middle Part (Within the Bony Vestibule):**
    *   **Saccule:** A small, globular sac lying in the spherical recess of the vestibule.
    *   **Utricle:** A larger, oblong sac lying in the elliptical recess. It communicates with the semicircular ducts through five openings.
3.  **Posterior Part (Within the Bony Semicircular Canals):**
    *   **Semicircular Ducts:** Three in number (anterior/superior, posterior, and lateral), set at right angles to one another. Each duct has a dilated end called the **ampulla**.
4.  **Endolymphatic Duct and Sac:**
    *   Arises from the utriculosaccular duct, passes through the vestibular aqueduct, and ends as a blind, dilated **endolymphatic sac** under the dura mater on the posterior surface of the petrous temporal bone. It functions in the absorption of endolymph.

---

#### Specialized Sensory Receptors

The epithelium of the membranous labyrinth is highly specialized in certain areas to form sensory end-organs for hearing and equilibrium. 

| Receptor | Location | Sensory Modality | Associated Stimulus |
| :--- | :--- | :--- | :--- |
| **[[organ of Corti]]** | Basilar membrane of the Cochlear Duct | Hearing | Sound waves (fluid vibrations) |
| **Macula Utriculi** | Utricle | Static balance | Horizontal linear acceleration (e.g., riding in a car) |
| **Macula Sacculi** | Saccule | Static balance | Vertical linear acceleration (e.g., riding in an elevator) |
| **[[crista ampullaris]]** | Ampullae of Semicircular Ducts | Kinetic balance | Angular/Rotational acceleration (e.g., turning the head) |

---

### Histology of the Sensory End-Organs

#### 1. The Organ of Corti
Located in the cochlear duct (scala media), which is triangular in cross-section:
*   *Roof:* Vestibular (Reissner's) membrane.
*   *Outer Wall:* Stria vascularis (a highly vascularized epithelium that secretes endolymph).
*   *Floor:* Basilar membrane.

**Cellular Components of the Organ of Corti:**
*   **Hair Cells (Receptors):** Columnar/pyriform cells with stereocilia on their apical surface. Arranged into a single row of **inner hair cells** and 3-4 rows of **outer hair cells**. The tips of the stereocilia are embedded in a gelatinous glycoprotein mass called the *membrana tectoria* (tectorial membrane).
*   **Supporting Cells:** 
    *   *Pillar cells (Rod cells):* Enclose the triangular tunnel of Corti, filled with cortilymph.
    *   *Phalangeal cells of Deiters:* Rest on the basilar membrane and support the outer hair cells.
    *   *Cells of Hensen, Claudius, and Bottcher:* Provide structural support laterally.

#### 2. The [[macula]] (Utricle and Saccule)
*   Consists of a thickened sensory epithelium containing **Type I (flask-shaped)** and **Type II (columnar)** hair cells.
*   The apical surface has many stereocilia and one single, long *kinocilium*.
*   These are embedded in a gelatinous layer topped with calcium carbonate crystals called **otoliths (statoconia)**, forming the *otolithic membrane*. The weight of the otoliths pulls on the cilia during linear acceleration, generating nerve impulses.

#### 3. The Cristae (Semicircular Ducts)
*   Present as crest-like elevations inside the ampullae.
*   They contain similar Type I and Type II hair cells.
*   The cilia are embedded in a tall, cone-shaped gelatinous mass called the **cupula**, which lacks otoliths. Fluid movement (endolymph) during head rotation deflects the cupula, bending the cilia.

---

### Mnemonic for Remembering the Membranous Labyrinth Components
> **"U S**ick? **C**ome **S**ee **E**NT!**"**
> *   **U**tricle
> *   **S**accule
> *   **C**ochlear Duct
> *   **S**emicircular Ducts
> *   **E**ndolymphatic Sac

### Mnemonic for Macular Functions
> *   **U**tricle = **U** drive a car (*Horizontal linear acceleration*)
> *   **S**accule = **S**kydives / takes the **S**tairs (*Vertical linear acceleration*)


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
