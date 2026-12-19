---
status: pending
tags: []
subject: Ophthalmology
topic: Diseases Of Retina
up: 140.1
Date: 2026-03-05
Time: 15:06
video link:
---
### Anatomy and Normal Features

The optic disc (OD), clinically referred to as the [[optic nerve]] head or the blind spot of Marriot, represents the intraocular portion of the optic nerve where all retinal layers terminate except the nerve fiber layer. 

*   **Location:** Situated at the posterior pole, approximately 3.4 mm nasal to the fovea centralis.
*   **Dimensions & Shape:** It is vertically oval or circular in shape, with an average horizontal diameter of 1.76 mm and a vertical diameter of 1.88 mm (roughly 1.5 mm overall diameter).
*   **Optic Cup:** A central physiological depression through which the central retinal artery and vein enter and exit the eye. The normal cup-to-disc (c/d) ratio is 0.3.
*   **Neuro-retinal Rim (NRR):** The pinkish neural tissue situated between the optic cup and the disc margin. In a normal eye, the thickness of the NRR follows the **ISNT rule**: Inferior > Superior > Nasal > Temporal.
*   **Photoreceptors:** Completely devoid of rods and cones, producing an absolute scotoma in the visual field known as the physiological blind spot.

>[!warning] diagram alert: 
>Cross-sectional anatomy of the optic disc showing the optic cup, neuroretinal rim, emerging central retinal vessels, and the lamina cribrosa.

### Congenital Anomalies

| Anomaly | Etiopathogenesis | Clinical Features | Complications/Associations |
| :--- | :--- | :--- | :--- |
| **Morning Glory Syndrome** | Unilateral dysplastic malformation due to the absence of the lamina cribrosa. | Enlarged, excavated disc with a central core of whitish glial tissue and elevated pink neuroglial rim. Blood vessels emerge in a radial, spoke-wheel pattern. | Poor visual acuity; axial retrodisplacement of the ON. |
| **Coloboma of the Optic Disc** | Defective closure of the embryonic fissure. | Presents either as a minor inferior crescent or a large whitish excavation (ectatic coloboma). The actual nerve is spread as a pink, linear superior band. | Defective vision, superior visual field defects. |
| **Optic Disc Drusen** | Accumulation of mucoproteins and mucopolysaccharides that progressively calcify. | Deep waxy, pea-like irregular refractile bodies in the nerve head. Mimics disc swelling. | Causes pseudopapilledema; associated with angioid streaks and retinitis pigmentosa. |
| **Hypoplasia of Optic Nerve** | Defective development; associated with maternal alcohol or phenytoin ingestion. | Small disc surrounded by a yellowish mottled peripapillary halo with a pigmented rim ("double ring sign"); thin nerve fiber layer. | Associated with central nervous system malformations (e.g., absence of septum pellucidum). |
| **Optic Disc Pit** | Herniation of rudimentary neuroectodermal tissue into a pocket-like depression. | Round or oval crater-like excavation (grey, black, or yellowish), mostly located temporally on the disc. | Often associated with serous detachment of the macula, mimicking central serous retinopathy. |
| **Myelinated Nerve Fibres** | Myelination of the optic nerve normally stops at the lamina cribrosa; here it continues onto the retina. | Whitish patch with feathery margins extending from the disc, partially concealing traversing retinal vessels. | Enlargement of the blind spot on visual field charting. |
| **Bergmeister Papilla** | Persistence of the fetal hyaloid artery system. | Presents as a delicate, semi-transparent flake of glial tissue projecting from the optic disc into the vitreous. | Usually an incidental, asymptomatic finding. |

### Pathological Findings & Optic Neuropathies

#### 1. Glaucomatous Optic Neuropathy
*   **Etiopathogenesis:** Mechanical pressure on the lamina cribrosa and ischemic factors lead to retinal ganglion cell death and axonal loss.
*   **Clinical Features:** 
    *   Asymmetry of c/d ratio > 0.2 between the two eyes.
    *   Vertical enlargement of the optic cup (c/d ratio > 0.5).
    *   Notching, thinning, or regional pallor of the neuroretinal rim.
    *   **bayonetting sign:** Double sharp angulation of blood vessels as they cross the overhanging edge of the deep cup.
    *   **Laminar dot sign:** Pores of the lamina cribrosa become slit-shaped and widely visible due to deep excavation.
    *   Splinter hemorrhages on or near the disc margin.

#### 2. Papilledema vs. Papillitis
*   **[[Papilledema]]:** Non-inflammatory passive swelling of the optic disc due to raised intracranial pressure (e.g., brain tumors, malignant hypertension).
    *   **Signs:** Bilateral obscuration of disc margins (starting nasally), hyperemic "juicy" appearance, loss of spontaneous venous pulsations, Paton's lines (circumferential retinal folds), and "champagne cork" appearance in chronic stages.
    *   **Vision:** Visual acuity and pupillary reactions remain remarkably normal until late atrophic stages. Perimetry shows an enlarged blind spot.
*   **Papillitis (Anterior [[Optic Neuritis]]):** Inflammatory, infectious, or demyelinating disease of the optic nerve head.
    *   **Signs:** Hyperemia and blurring of disc margins with mild swelling (usually <3 Diopters), which may be indistinguishable from early papilledema.
    *   **Vision:** Marked, sudden loss of central vision, central scotoma, dyschromatopsia (red desaturation), and a prominent Marcus Gunn pupil (Relative Afferent Pupillary Defect).

#### 3. Optic Atrophy
Optic atrophy is the final common pathway of optic nerve degeneration characterized pathologically by shrinkage of neural tissue, glial proliferation, and loss of vasculature (pallor). It is primarily identified by the pallor of the optic disc and decreased Kestenbaum index (loss of small vessels).

**Table: Differential Diagnosis of Optic Atrophy Types,,,**

| Feature | Primary Optic Atrophy | Secondary (Post-neuritic) Optic Atrophy | Consecutive Optic Atrophy |
| :--- | :--- | :--- | :--- |
| **Etiology** | Lesions proximal to the disc without prior disc swelling (e.g., Multiple sclerosis, Syphilis, Trauma). | Follows chronic papilledema or papillitis. | Secondary to extensive inner retina/choroid destruction (e.g., [[Retinitis Pigmentosa and Night Blindness\|retinitis pigmentosa]]). |
| **Disc Appearance** | Chalky white or grey-white. | Dirty grey or white. | Waxy, yellowish pallor. |
| **Disc Margins** | Sharply defined. | Ill-defined / blurred (due to excessive gliosis). | Normal / fairly well-defined. |
| **Lamina Cribrosa** | Distinctly visible (stippled). | Obscured by organized fibro-glial tissue. | Visible. |
| **Retinal Vessels** | Normal caliber. | Attenuated with prominent peripapillary sheathing. | Markedly attenuated (thread-like). |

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
