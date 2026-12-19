---
status: pending
tags: []
subject: Pediatrics
topic: Opthalmic Disorders
up: 497
---

# Retinal diseases

### Retinopathy of Prematurity (ROP)
[[Retinopathy of prematurity]] is a proliferative retinopathy affecting the developing retinal vascular system in premature infants. It is a leading cause of preventable childhood visual impairment.

**Risk Factors**
*   **Primary factors**: Prematurity (birth before 32 weeks of gestation) and low birth weight (less than 1500 g).
*   **Secondary/Contributory factors**: Supplemental oxygen therapy (causing [[oxygen toxicity]] or hyperoxia), hypoxemia, hypercarbia, and concurrent illnesses like [[Sepsis|septicemia]] or blood transfusions.

**Pathogenesis**
*   *Phase 1 (Hyperoxic)*: Hyperoxia reduces the synthesis of vascular endothelial growth factor (VEGF), leading to vasoconstriction, vaso-obliteration, and retinal ischemia.
*   *Phase 2 (Hypoxic/Chronic)*: [[Hypoxia]] triggers compensatory [[angiogenesis]], leading to abnormal proliferation of vascular cells and glial cells, arteriovenous shunt formation, and cicatricial changes.

**Classification of ROP**
> [!warning] Diagram Alert
> anatomical diagram showing Zones I, II, and III of the retina centered around the optic nerve
*   **By Location (Zones):**
    *   **Zone I**: Posterior retina within a 60° circle centered on the [[optic nerve]].
    *   **Zone II**: From the edge of Zone I to the nasal ora serrata.
    *   **Zone III**: The remaining temporal peripheral retina (vascularizes last).
*   **By Severity (Stages):**
    *   *Mnemonic to remember ROP stages:* **L**ittle **R**etinas **F**eel **P**artially **T**orn (**L**ine, **R**idge, **F**ibrovascular, **P**artial, **T**otal)
    *   **Stage 1**: Thin demarcation line separating vascular from avascular retina.
    *   **Stage 2**: The line elevates into a ridge with height, width, and volume.
    *   **Stage 3**: Extraretinal fibrovascular proliferation extending from the ridge into the [[Embryology of Eye#Vitreous|vitreous]].
    *   **Stage 4**: Subtotal/Partial [[retinal detachment]] (4A: sparing the [[macula]]/extrafoveal; 4B: involving the macula/fovea).
    *   **Stage 5**: Complete/Total retinal detachment.
*   **Plus disease:** Indicates severe ROP, characterized by marked dilatation and tortuosity of retinal vessels at the posterior pole in at least two quadrants.

**Screening and Management**
*   **Screening Criteria**: All infants with a birth weight <1500 g or gestational age ≤28 weeks, and infants weighing 1500–2000 g with an unstable clinical course.
*   **Treatment Modalities**:
    *   **Ablative therapy**: Laser photocoagulation (treatment of choice) or retinal cryoablation for threshold ROP (Stage 3 in Zone I/II with sufficient clock hours of disease).
    *   **Surgical intervention**: Scleral buckling and vitrectomy to relieve traction in Stage 4 or 5 ROP.
*   **Complications**: Increased risk for [[myopia]], [[astigmatism]], [[anisometropia]], [[strabismus]], [[amblyopia]], [[cataract]], and [[glaucoma]].

### Degenerative and Hereditary Retinal Conditions
These conditions typically lead to gradual, painless, bilateral diminution of vision during the first or second decade of life.
*   **[[Retinitis Pigmentosa and Night Blindness|Retinitis pigmentosa]]**: Characterized by progressive vision loss and defective [[dark adaptation]] (night blindness).
*   **Macular degeneration**: Includes conditions like Stargardt disease (fundus flavimaculatus), which may also present with abnormal color vision.
*   **Management**: No specific curative treatment exists. Management relies on refractive correction, [[low vision aids]], visual rehabilitation, and genetic counseling.

### Retinal Detachment
*   Can occur secondary to ocular trauma or spontaneously in patients with high or pathological myopia.
*   **Clinical Presentation**: Classical symptoms include sudden loss of vision, floaters, and photopsia (flashes of light). However, these may not be reported by young children, leading to delayed detection.
*   **Treatment**: Requires prompt surgical treatment; earlier intervention yields better functional recovery of vision.

### Vascular and Inflammatory Retinal Diseases
*   **Exudative vitreoretinopathies**: Includes Coats disease, characterized by abnormal vascular development and exudation.
*   **Vascular Malformations**: Include retinal hemangiomas and arteriovenous malformations.
*   **Retinal vasculitis**: Seen in conditions like Eales disease and various other inflammatory disorders.
*   **Systemic Retinopathies**: [[Diabetic retinopathy]] and [[hypertensive retinopathy]] can manifest in children if the underlying systemic diseases are of sufficient severity and duration.

### Infectious Retinopathies
*   **[[Congenital Rubella]]**: Ocular manifestations include a classic "salt and pepper" retinopathy (a retinal pigment epithelial disturbance) that can extend to the mid-peripheral retina.
*   **Cytomegalovirus (CMV)**: Can cause severe retinal involvement characterized by bilateral progressive white areas of retinitis, retinal exudates associated with hemorrhage, [[vasculitis]], vitritis, and retinal necrosis. 
*   **[[Congenital Toxoplasmosis]]**: Classic presentation includes chorioretinitis resulting in heavily pigmented chorioretinal scars and significant visual impairment.

### Traumatic Retinopathy
*   Characterized by retinal hemorrhages concentrated at the macula or spread extensively over the entire retina.
*   May feature Roth's spots (circular hemorrhages with white centers).
*   Commonly caused by head injury (e.g., road traffic accidents or non-accidental injury/child abuse). Birth injury-related hemorrhages rarely persist beyond one month.

### Retinoblastoma
*   The most common primary malignant intraocular tumor of childhood, arising from photoreceptor cells/developing retinal cells.
*   **Genetics**: Often involves mutations or deletions of the tumor suppressor gene RB1 gene located on chromosome 13q14. Sporadic cases are usually unilateral, while hereditary cases (autosomal dominant) are often bilateral and multifocal.
*   **Clinical Presentation**: The most common sign is [[leukocoria]] (a white pupillary reflex). Other presentations include strabismus, [[proptosis]], secondary glaucoma, and visual loss.
*   **Histology**: Characterized by small round cells with hyperchromatic nuclei. Pathognomonic features include Flexner-Wintersteiner rosettes and Homer-Wright rosettes.
*   **Treatment Modalities**:
    *   *Focal therapy*: Cryotherapy, laser photocoagulation, transpupillary thermotherapy, or plaque brachytherapy for small, localized lesions.
    *   *Advanced disease*: External beam radiotherapy, [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] (e.g., vincristine, etoposide, carboplatin), and [[enucleation]] (surgical removal of the eye) for extensive disease or blind eyes.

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
