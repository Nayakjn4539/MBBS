---
status: pending
tags: []
subject: Anatomy
topic: Nose
up: 1183
---
# Sphenoidal Air Sinuses

### Structure and Location
The sphenoidal air sinuses are paired, irregular, and highly variable air-filled cavities located within the body of the [[Sphenoid bone]]. 
*   **Symmetry:** They are rarely symmetrical. The two sinuses are separated by a bony **intersphenoidal septum** that is often deflected to one side, frequently deviating posteriorly.
*   **Boundaries:** The sinuses are closed anteroinferiorly by thin, curved bony plates known as the **sphenoidal conchae**.
*   **Pneumatization:** The extent to which the bone is hollowed out (pneumatized) varies significantly. A lateral recess may occasionally extend into the greater and lesser wings of the sphenoid, the pterygoid processes, or even the basilar part of the occipital bone.

### Drainage Pathway
*   The sphenoidal sinus opens into the **sphenoethmoidal recess** located on the lateral wall of the nasal cavity, just superior and posterior to the superior nasal concha. 
*   Because the ostium (opening) is located relatively high on the anterior wall of the sinus, natural gravity drainage is poor when the head is in the upright position. 

### Anatomical Relations
The sphenoidal air sinuses are centrally located in the cranial base and share intimate boundaries with several critical neurovascular and glandular structures.

| Position | Associated Structures |
| :--- | :--- |
| **Superiorly** | [[Pituitary gland]] (Hypophysis cerebri) housed in the sella turcica, Optic chiasma, Optic tracts, Olfactory tracts |
| **Inferiorly** | Roof of the nasal cavity and the nasopharynx |
| **Anteriorly** | Sphenoidal conchae, Ethmoidal air cells, Nasal cavity |
| **Laterally** | [[Cavernous sinus]] and its neurovascular contents, Internal carotid artery, Optic nerve (in the optic canal) |
| **Posteriorly** | Clivus, Pons, and Medulla oblongata |

> [!warning] Diagram Alert
> coronal section through the body of the sphenoid bone illustrating the sphenoidal air sinuses centrally, the pituitary gland superiorly, and the cavernous sinuses laterally

**Mnemonic for the contents of the Cavernous Sinus (Lateral relation to the sphenoidal sinus):**
**O TOM CAT**
*   **O** - **O**culomotor nerve (CN III)
*   **T** - **T**rochlear nerve (CN IV)
*   **O** - **O**phthalmic nerve (CN V1)
*   **M** - **M**axillary nerve (CN V2)
*   **C** - **C**arotid artery (Internal)
*   **A** - **A**bducent nerve (CN VI)
*   **T** - **T** (Nothing/Terminal)

### Classification Based on Pneumatization
Depending on the extent of pneumatization relative to the sella turcica, the sphenoidal sinuses are classified into three types. This classification is extremely important for surgical planning:
1.  **Sellar Type:** The sinus extends posteriorly below the sella turcica. This is the most common type and provides excellent surgical access to the pituitary gland.
2.  **Presellar Type:** The sinus pneumatizes only up to the anterior wall of the sella turcica. It does not extend posteriorly below it.
3.  **Conchal Type:** A rare variation where the sinus is extremely small, and a thick block of trabecular bone (approximately 10 mm) separates it from the sella turcica.

### Blood and Nerve Supply
*   **Arterial Supply:** Branches of the pharyngeal branch of the maxillary artery. 
*   **Venous Drainage:** Drains into the pterygoid venous plexus and cavernous sinus.
*   **Nerve Supply:** Posterior ethmoidal nerve (a branch of the ophthalmic nerve, V1) and orbital branches from the pterygopalatine ganglion. 

### Clinical Anatomy
*   **Trans-sphenoidal Hypophysectomy:** Because the sphenoidal sinus separates the nasal cavity from the pituitary gland, neurosurgeons utilize the nasal cavity and sphenoidal sinus as a direct, minimally invasive surgical corridor to reach the pituitary gland to remove tumors (e.g., pituitary adenomas).
*   **Risk to Adjacent Structures:** The bony walls separating the sinus from the optic nerves and the internal carotid arteries can be extremely thin or naturally dehiscent (deficient). During sinus surgery or severe sinusitis, these structures are highly vulnerable to injury or infection spread. 
*   **Onodi Cells (Sphenoethmoidal cells):** Sometimes, a posterior ethmoidal air cell undergoes extensive pneumatization and extends posterosuperiorly, lying directly superior or lateral to the sphenoidal sinus. In this anatomical variation, the optic nerve and internal carotid artery are intimately related to the Onodi cell rather than the sphenoidal sinus, significantly increasing the risk of inadvertent damage during endoscopic sinus surgery.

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
