---
status: pending
tags: []
subject: Pediatrics
topic: Opthalmic Disorders
up: 495
---

# Glaucoma

### Classification and Genetics
Childhood glaucoma is broadly classified into primary and secondary forms. 
*   **Primary congenital glaucoma**: Often presents at birth or early infancy. It is mostly sporadic or inherited in an autosomal recessive pattern with variable penetrance (associated with mutations in the ***CYP1B1* gene**). It is bilateral in almost two-thirds of patients and more frequent in males.
*   **Juvenile glaucoma**: A developmental glaucoma typically presenting later in childhood, frequently inherited in an autosomal dominant pattern (associated with the ***MYOC* gene**).
*   **Secondary congenital glaucoma**: Elevated intraocular pressure arising as a complication of another ocular or systemic abnormality.

### Pathogenesis
The underlying defect is the abnormal development of the anterior chamber angle. This maldevelopment causes an obstruction to the outflow of [[aqueous humor]]. The resulting increase in intraocular pressure (IOP) exerts force on the relatively elastic [[sclera]] and [[cornea]] of the infant, leading to stretching, structural damage, and enlargement of the globe.

### Clinical Features
The presentation of congenital glaucoma is highly characteristic. 

**The Classic Triad:**
*   **Photophobia**: Extreme sensitivity to light.
*   **Blepharospasm**: Involuntary tight closure of the eyelids.
*   **Lacrimation / Epiphora**: Excessive tearing.

*Mnemonic to remember the triad: **PBL** (Photophobia, Blepharospasm, Lacrimation) - "Pressure Builds Locally".*

**Physical Signs:**
*   **[[Corneal edema]]**: The cornea appears cloudy or hazy. This is often the first presenting sign.
*   **Haab's striae**: Characteristic linear breaks in the Descemet's membrane of the cornea due to stretching.
*   **Increased corneal diameter**: The normal horizontal corneal diameter is 9.5-10.5 mm at birth. A diameter of **>12.5 mm** is strongly suggestive of glaucoma.
*   **[[Buphthalmos]]**: Enlargement of the entire eyeball (literally translates to "bull's eye"). 
*   **[[Optic atrophy]]**: Visible cupping and damage to the optic nerve head upon fundus examination.

### Secondary Glaucoma Associations
Secondary glaucoma in children must be carefully evaluated for underlying systemic or acquired ocular causes:
*   **Systemic Syndromes**: 
    *   Sturge-Weber syndrome (congenital glaucoma affects >30% of these patients)
    *   [[Neurofibromatosis]]
    *   Lowe's syndrome (Oculocerebrorenal syndrome)
    *   [[Congenital rubella syndrome]]
    *   [[Marfan syndrome]] and [[One-Carbon Metabolism|Homocystinuria]] (glaucoma secondary to lens subluxation)
    *   [[Nevus of Ota]]
*   **Acquired Ocular Causes**:
    *   Chronic use of topical [[Topical and Systemic Corticosteroids|corticosteroids]] (steroid-induced glaucoma).
    *   Ocular trauma (e.g., hyphema, angle recession).
    *   Complications following surgery for developmental cataract.
    *   Chronic [[Anterior Uveitis|uveitis]].

### Differential Diagnosis
The differential diagnosis for a cloudy cornea, enlarged eye, or tearing in an infant includes:
*   Megalocornea
*   Nasolacrimal duct obstruction (presents with tearing but normal cornea)
*   [[Keratitis]]
*   Ocular trauma
*   Congenital Hereditary Endothelial Dystrophy (CHED)
*   Metabolic disorders (e.g., [[mucopolysaccharidoses]])

### Diagnosis and Evaluation
Because infants cannot cooperate with a detailed eye exam, suspected cases require an **examination under anesthesia (EUA)**. 
The diagnostic workup during EUA includes:
*   **Tonometry**: Measurement of intraocular pressure.
*   **Corneal Measurement**: Precise measurement of the horizontal and vertical corneal diameter.
*   **Gonioscopy**: Direct visualization of the anterior chamber angle to identify dysgenesis.
*   **Ophthalmoscopy**: Detailed examination of the [[optic disc]] to look for glaucomatous cupping.

> [!warning] Diagram Alert
> Flowchart demonstrating the diagnostic evaluation steps and treatment algorithm for a child presenting with the classic triad of congenital glaucoma

### Management
The definitive treatment for childhood glaucoma is surgical, with medical therapy serving mainly as a bridge.

**Medical Therapy:**
*   Topical and systemic glaucoma medications (e.g., beta-blockers, carbonic anhydrase inhibitors) are used temporarily to lower the intraocular pressure and help clear the corneal edema to allow better surgical visualization.

**Surgical Therapy:**
*   **Goniotomy**: The preferred initial procedure if the cornea is clear enough to allow visualization of the angle structures. It involves incising the trabecular meshwork to open the outflow channels.
*   **Trabeculotomy**: Performed from the outside in, and is the procedure of choice if the cornea is too hazy/edematous to safely perform a goniotomy.
*   **Trabeculectomy**: Creation of a fistula to drain aqueous fluid, used if angle surgeries fail.
*   **Glaucoma implants** (aqueous shunts) or **Cycloablation** (destroying the ciliary body to reduce aqueous production) for refractory cases.
*   **Corneal transplantation**: Indicated if severe corneal opacity persists despite normalized pressure, to prevent sensory deprivation amblyopia.

### Complications and Prognosis
*   Visual loss in childhood glaucoma is multifactorial and can result from direct optic nerve damage, dense corneal scarring, high [[astigmatism]] (due to enlarged corneas), and secondary [[amblyopia]].
*   **Prognosis** is heavily dependent on the age of onset: glaucoma present right at birth carries a poorer visual prognosis compared to cases that present between 3 to 12 months of age. Life-long follow-up is mandatory.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
