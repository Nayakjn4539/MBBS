---
status: pending
tags: []
subject: Ophthalmology
topic: Anatomy And Physiology
up: 13.4
Date: 2026-04-02
Time: 18:27
video link:
---
### Gross Anatomy and Location
The ciliary body is the middle portion of the [[Uveal tract]], strategically located between the root of the iris anteriorly and the choroid posteriorly. In an anteroposterior section, it resembles an isosceles triangle with its base directed forwards. The iris attaches to the middle of this base, allowing a small portion of the ciliary body to form the posterior boundary of the anterior chamber angle. 

The ciliary body is anatomically and functionally divided into two distinct regions:

*   **Pars plicata (Anterior part):** This is the corrugated, highly folded anterior portion. It contains approximately 70 ciliary processes, which are essentially tufts of blood vessels resembling renal glomeruli. 
*   **Pars plana (Posterior part):** This is the smooth, flattened posterior zone that extends backward to join the choroid at the ora serrata. It is relatively avascular.

### Microscopic Structure
From the outermost layer (adjacent to the sclera) to the innermost layer (facing the posterior chamber), the ciliary body consists of five distinct histological layers:

1.  **Supraciliary lamina:** The outermost condensed part of the stroma consisting of pigmented collagen fibers.
2.  **Stroma:** Consists of loose connective tissue, collagen, fibroblasts, and the major arterial circle. The bulk of the stroma is occupied by the ciliary muscle.
3.  **Layer of pigmented epithelium:** The anterior continuation of the retinal pigment epithelium (RPE).
4.  **Layer of non-pigmented epithelium:** The forward continuation of the sensory retina. It consists of cuboidal or low columnar cells that are actively involved in the secretion of aqueous humour.
5.  **Internal limiting membrane:** The forward continuation of the internal limiting membrane of the retina, lining the non-pigmented epithelium.

>[!warning] diagram alert: 
>Cross-sectional view of the ciliary body demonstrating its triangular shape, the corrugated pars plicata with ciliary processes, the smooth pars plana, and the five histological layers from the supraciliary lamina to the internal limiting membrane.

### The Ciliary Muscle
The ciliary muscle comprises the chief mass of the ciliary body and is composed of unstriped (smooth) muscle fibers. It acts as a unified mechanism to control lens shape and facilitate aqueous drainage. 

The muscle fibers are arranged in three orientations:
*   **Longitudinal (meridional) fibers:** The outermost fibers running anteroposteriorly. Their contraction pulls on the scleral spur, opening the trabecular meshwork to facilitate aqueous outflow.
*   **Radial (oblique) fibers:** Interdigitating V-shaped bundles lying between the longitudinal and circular fibers.
*   **Circular fibers:** The innermost sphincter-like fibers. Contraction of these fibers releases resting tension on the zonules, increasing the refractive power of the lens.

*Mnemonic to remember the ciliary muscle fibers from outer to inner:* **L**et's **R**elax **C**onstantly (**L**ongitudinal, **R**adial, **C**ircular).

### Blood and Nerve Supply
*   **Arterial Supply:** The ciliary body is highly vascular, supplied primarily by the long posterior ciliary arteries and the anterior ciliary arteries. These anastomose near the root of the iris to form the major arterial circle.
*   **Venous Drainage:** Blood from the ciliary body drains chiefly into the vortex veins, with the outer part of the ciliary muscle draining into the ciliary venous plexus and anterior ciliary veins.
*   **Nerve Supply:** 
    *   *Sensory:* Richly supplied by sensory fibers from the ophthalmic division of the trigeminal nerve.
    *   *Motor (Parasympathetic):* Supplied by the oculomotor nerve via the short ciliary nerves, controlling the ciliary muscle for accommodation.
    *   *Sympathetic:* Inhibitory supply to the ciliary muscle.

### Physiological Functions
1.  **Secretion of Aqueous humour:** The non-pigmented epithelium of the ciliary processes actively secretes aqueous humour into the posterior chamber, which supplies nutrition to the avascular lens and cornea while maintaining intraocular pressure.
2.  **[[Accommodation]]:** Contraction of the ciliary muscle pulls the ciliary body forward and inward. This relaxes the tension on the suspensory zonules, allowing the elastic lens to bulge and increase its dioptric power for near vision.

### Clinical Implications

*   **Surgical Landmark for Intravitreal injection:** Because the pars plana is relatively avascular and devoid of vital retinal or lenticular structures, it provides the safest surgical corridor into the vitreous cavity. Injections and pars plana vitrectomy ports are typically placed here (3 mm posterior to the limbus in aphakia, 3.5 mm in pseudophakia, and 4 mm in phakia).
*   **Cyclitis and Phthisis bulbi:** Inflammation of the ciliary body (cyclitis or iridocyclitis) leads to the outpouring of exudates. If severe, these exudates can organize behind the lens to form a cyclitic membrane. This membrane disrupts ciliary body function, halting aqueous production (ciliary shutdown). The resulting severe hypotony eventually leads to shrinkage and disorganization of the eyeball, known as phthisis bulbi.
*   **Malignant Glaucoma (Ciliary Block Glaucoma):** A rare but severe complication following intraocular surgery where aqueous flow is misdirected posteriorly into the vitreous cavity due to cilio-lenticular or cilio-vitreal block. This pushes the iris-lens diaphragm forward, flatting the anterior chamber and massively elevating intraocular pressure.
*   **[[Malignant melanoma]]:** The ciliary body can be the site of malignant melanoma. Due to its hidden location, it is often diagnosed late. A classic clinical sign is the presence of dilated anterior perforating vessels (sentinel vessels) on the sclera. 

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
