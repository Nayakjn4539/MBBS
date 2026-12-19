---
status: pending
tags: []
subject: Pediatrics
topic: Opthalmic Disorders
up: 491
---

# Refractive errors

### Overview of Refractive Errors

An abnormality in the refractive and focusing apparatus of the eye makes it difficult for parallel rays of light from a distance to be accurately focused on the [[Retina]]. This deviation from the normal emmetropic state (normal vision) is clinically termed `Ametropia or `Refractive error.

In normal pediatric development, [[Astigmatism]] is often present during the first few months of life, and most infants are naturally hypermetropic. They typically become emmetropic (normal-sighted) during the first few years of life as the eye grows.

> [!warning] Diagram Alert
> focal points of light rays in myopia, hypermetropia, and normal emmetropic eye

### Classification of Refractive Errors

There are three major types of refractive errors encountered in pediatric practice:

| Type of Refractive Error | Clinical Name     | Pathophysiology & Presentation                                                                                                                                                                   |
| :----------------------- | :---------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[[Myopia]]**           | Short-sightedness | Distant objects are blurred. It usually presents in school-age children and is uncommon in the younger age group.                                                                                |
| **[[Hypermetropia]]**    | Long-sightedness  | Near objects are blurred. Children struggle to visualize near objects and compensate by converging their eyes to accommodate. It is commonly diagnosed during the investigation of a Squint. |
| **Astigmatism**          | Distorted vision  | Caused by a difference in the optical power of the [[Cornea]] in different planes, resulting in a distorted image.                                                                               |

### Clinical Manifestations

Children rarely articulate visual deficits clearly; therefore, the diagnosis often relies on observational clues from parents, relatives, or school teachers.

- **Direct Symptoms**: Complaints of poor or blurred vision.
- **Indirect Signs (Behavioral Cues)**:
  - Frequent `Eye rubbing.
  - `Squinting or narrowing of the eyes to see clearly.
  - Sitting too close to the television.
  - Holding books or objects excessively close to the face.

_Mnemonic to remember presentation signs:_ **S.H.E.E.P.**

- **S**quinting
- **H**olding objects close
- **E**ye rubbing
- **E**xcessive closeness to TV
- **P**oor visual acuity

### Diagnostic Assessment

Testing vision in children requires patience and age-appropriate tools. Accurate assessment involves the following steps:

1.  **Visual Acuity Assessment**: Graded appropriately for age (e.g., preferential looking for infants, Kay's pictures for pre-schoolers, Snellen chart for older children).
2.  **Cycloplegic Refraction**: This is a mandatory step in children. Because accommodation of the [[Lens]] is easily stimulated in children and their resting accommodative tone is very high, accurate assessment of refractive error _must_ always be performed after full cycloplegia. This is achieved using `Cyclopentolate drops or `Atropine drops.
3.  **[[Retinoscopy]]**: Objective measurement using a retinoscope and `Trial lenses (spherical and cylindrical) while keeping the child's attention.
4.  **Fundus Evaluation**: A thorough examination of the back of the eye is required to rule out other ocular pathologies.

### Management and Rehabilitation

The primary goal of managing refractive errors is to provide a clear retinal image, which is vital for normal visual cortical development and the prevention of visual impairment.

- **Spectacles**: Glasses are the mainstay of treatment to correct the optical defect (minus lenses for myopia, plus lenses for hypermetropia, and cylindrical lenses for astigmatism). Contact lenses may be considered in specific clinical scenarios (e.g., severe [[Anisometropia]]).
- **Treatment of Comorbidities**: Associated conditions like [[Amblyopia]] (lazy eye) or [[Strabismus]] must be actively managed. Patching of the good eye may be needed if `Amblyopia` has already developed.
- **Counseling**: Parents and children must be counseled regarding the importance of wearing spectacles consistently and complying with regular follow-up visits.

### Complications and Red Flags

If left uncorrected during the critical period of visual development (first 6-8 years of life), refractive errors can lead to irreversible visual deficits.

- **Strabismus**: Uncorrected refractive errors, particularly `Hypermetropia` in young children, forcefully stimulate accommodation and convergence, frequently causing an inward-turning squint (accommodative esotropia).
- **Amblyopia**: A blurred image on the retina during early childhood leads to defective development of the visual brain, causing permanent vision loss in the affected eye.
- **Red Flag (Failure to Improve)**: If a child fails to show an improvement in vision despite accurate spectacle correction, the physician must investigate for subtle, severe underlying pathologies. Differentials to rule out include Microstrabismus, Retinal macular degeneration, [[Retinitis Pigmentosa and Night Blindness|Retinitis pigmentosa]], `Congenital hereditary cone dystrophy, [[Delayed visual maturation]], `Dyslexia, or `Leber amaurosis.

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
