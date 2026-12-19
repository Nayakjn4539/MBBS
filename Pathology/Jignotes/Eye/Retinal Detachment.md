---
status: pending
tags: []
subject: Pathology
topic: Eye
up: 1088
---

# Retinal Detachment

**Definition**
Retinal Detachment is a sight-threatening ocular emergency characterized by the physical separation of the neurosensory retina from the underlying retinal pigment epithelium (RPE). The globe of the eye is normally composed of 3 layers: the [[cornea]]-[[sclera]], choroid-[[iris]], and [[retina]]. When the retina detaches from its supportive RPE layer, it loses its nutritional and metabolic support, leading to rapid photoreceptor degeneration and potential blindness. 

*(Note: The primary pathophysiological details of retinal detachment provided below are derived from external medical knowledge and should be independently verified, though the anatomical context and associated vascular/neoplastic conditions are supported by the provided texts).*

> [!warning] Diagram Alert
> Cross-section of the globe of the eye highlighting the separation between the neurosensory retina and the retinal pigment epithelium, showing the accumulation of subretinal fluid

#### Classification and Pathogenesis
There are three main pathophysiological mechanisms of Retinal Detachment. 
*Mnemonic to remember the types:* **RTE** (Route To Eye) – **R**hegmatogenous, **T**ractional, **E**xudative.

**1. Rhegmatogenous Retinal Detachment (RRD)**
*   **Mechanism:** This is the most common type. A full-thickness break or retinal tear (rhegma) develops in the neurosensory retina.
*   **Pathogenesis:** Liquefied vitreous fluid passes through the tear and accumulates in the potential space between the neurosensory retina and the retinal pigment epithelium, peeling the retina away from the back of the eye.
*   **Risk Factors:** High [[myopia]] (nearsightedness), ocular trauma, prior cataract surgery, and advanced age leading to posterior vitreous detachment.

**2. Tractional Retinal Detachment (TRD)**
*   **Mechanism:** Mechanical pull on the retina by fibrous or fibrovascular bands in the vitreous cavity.
*   **Pathogenesis:** Ischemia-induced neovascularization leads to the formation of contractile fibrovascular membranes. As these membranes contract, they pull the retina away from the RPE without a primary tear.
*   **Associations:** This is a classic complication of severe [[diabetic retinopathy]] (diabetes is a major cause of blindness). 

**3. Exudative Retinal Detachment (Serous)**
*   **Mechanism:** Accumulation of subretinal fluid without a retinal tear or traction.
*   **Pathogenesis:** Breakdown of the blood-retinal barrier allows fluid to leak from the choroid into the subretinal space.
*   **Associations:**
    *   **Intraocular Tumors:** Choroidal melanoma often appears as a pigmented mass pushing the retina forward over it.
    *   [[Retinoblastoma]]: A malignant childhood tumor appearing as a white mass within the retina, which can grow exophytically (between the retina and the pigment epithelium), effectively detaching the retina.
    *   **Vascular Disease:** Severe [[hypertensive retinopathy]], which is characterized by necrotizing arteriolitis and fibrinoid necrosis of retinal arterioles.

#### Comparative Summary of Retinal Detachment Types

| Feature | Rhegmatogenous Retinal Detachment | Tractional Retinal Detachment | Exudative Retinal Detachment |
| :--- | :--- | :--- | :--- |
| **Primary Defect** | Retinal tear (Rhegma) | Fibrovascular traction | Breakdown of blood-retinal barrier |
| **Subretinal Fluid Origin** | Liquefied vitreous | Transudate/Exudate | Exudate from choroidal vessels |
| **Common Causes** | High myopia, trauma, aging | Diabetic retinopathy | Choroidal melanoma, retinoblastoma, malignant hypertension |
| **Retinal Mobility** | Highly mobile, corrugated | Tented up, rigid, immobile | Smooth, often shifts with head position |

#### Clinical Features
*   **Photopsia:** Flashes of light caused by mechanical traction on the photoreceptors.
*   **Floaters:** Perception of dark spots or cobwebs in the visual field due to cellular debris, blood, or glial cells in the vitreous.
*   **Visual Field Defect:** Often described by patients as a dark "curtain falling" over their field of vision.
*   *Note:* The condition is classically **painless**.

#### Morphologic and Histopathologic Features
*   **Gross Appearance:** The detached neurosensory retina appears elevated, pale, opaque, and wrinkled. If secondary to an intraocular neoplasm, an underlying mass such as a grey-black uveal melanoma or a creamy white retinoblastoma may be visualized pushing the retina upward.
*   **Microscopic Features:**
    *   Clear physical separation occurs between the outer segments of the photoreceptors and the apical microvilli of the retinal pigment epithelium.
    *   Eosinophilic proteinaceous fluid is often present in the subretinal space.
    *   **Ischemic changes:** The outer retinal layers undergo ischemic atrophy because they are normally nourished by diffusion from the underlying choroidal circulation. (Note: Occlusion of the posterior ciliary arteries specifically causes ischemia of the inner photoreceptor layer).
    *   In cases complicated by proliferative vitreoretinopathy, cellular proliferation (RPE cells, glial cells) forms epiretinal and subretinal membranes that cause retinal stiffening.

#### Associated Retinal Vascular Pathologies
Retinal detachment can be exacerbated by or co-occur with severe retinal ischemia and vascular disease:
*   Hypertensive retinopathy (Grades I to IV) and malignant hypertension can severely compromise retinal blood flow.
*   Retinal infarcts resulting from thrombosis or embolism in the central artery of the retina lead to ischemic necrosis of the inner two-thirds of the retina. These severe vascular occlusions are typically caused by [[atherosclerosis]], [[Systemic hypertension\|hypertension]], and [[Diabetes Mellitus|diabetes]].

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
