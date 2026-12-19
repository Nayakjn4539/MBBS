---
status: pending
tags: []
subject: Ophthalmology
topic: Anatomy And Physiology
up: 13.3
Date: 2026-04-02
Time: 18:23
video link:
---
# Limbus

The limbus, also known as the corneoscleral junction, is the anatomical transition zone where the transparent cornea merges with the opaque sclera. The overlying conjunctiva is firmly attached at this junction, and its epithelium becomes continuous with the corneal epithelium. The limbal conjunctiva is composed of a 5 to 6 layered stratified squamous epithelium.

## Limbal Stem Cells (LSC)
The basal epithelial cells of the limbal region contain a critical population of pleuripotent cells known as limbal stem cells. 
*   **Function:** These cells continuously amplify, proliferate, and differentiate into corneal, conjunctival, and scleral cells to maintain the integrity and transparency of the ocular surface.
*   **Anatomical Niche:** LSCs reside in the Palisades of Vogt, which are specialized fibrovascular elevations and epithelial ridges located at the limbus.
*   **Cellular Markers:** The ==universal marker for these stem cells is CD34==, while ==ABCG2 (also noted as ABCGA) serves as a specific marker== for limbal epithelial stem cells.

## Clinical Implications of Limbal Pathology

*Damage to the limbal stem cell population prevents normal corneal re-epithelialization, resulting in the invasion of conjunctival epithelium onto the clear cornea (conjunctivalization) and subsequent vision loss*.

*   **Limbal Stem Cell Deficiency (LSCD):** Often triggered by environmental factors (such as UV radiation, dust, and dry heat) or severe chemical burns. It is a primary underlying cause for the development of a [[Pterygium]], which is a triangular, fibrovascular overgrowth of conjunctiva onto the cornea. 
    *   *Management:* Surgical excision complemented with a limbal stem cell autograft.
*   **Limbal dermoid:** A benign, congenital choristoma typically presenting as a yellow-white solid mass astride the inferotemporal limbus. It contains heterotopic tissue like hair follicles and sebaceous glands and is strongly associated with Goldenhar syndrome. 
*   **[[Vernal Keratoconjunctivitis]] (VKC):** The bulbar/limbal variant of this allergic condition features a gelatinous, thickened accumulation of tissue around the limbus. It is uniquely characterized by Horner-Trantas dots—discrete, whitish raised dots composed of eosinophils and epithelial debris.
*   **[[Phlyctenular conjunctivitis]]:** Presents as a small, pinkish-white nodule (phlycten) situated near the limbus, representing an endogenous allergic response (type IV hypersensitivity) to bacterial antigens like Staphylococcus or Tuberculosis.
*   **Marginal Catarrhal Ulcer:** Shallow, slightly infiltrated corneal ulcers found near the limbus, occurring as a hypersensitivity reaction to Staphylococcal toxins in patients with chronic blepharoconjunctivitis.
*   **Mooren's Ulcer:** A severe, progressive, autoimmune peripheral ulcerative keratitis that begins at the limbus and spreads circumferentially and centrally, featuring a characteristic overhanging edge.

## Degenerative Changes at the Limbus

*   **Arcus senilis:** A bilateral, age-related lipid infiltration forming a greyish-white ring at the corneal periphery. It is distinctly separated from the true limbus by a clear zone known as the lucid interval of Vogt.
*   **Vogt's white limbal girdle:** An age-related chalky-white opacity seen in the interpalpebral limbal area at the level of Bowman's membrane.

## The Limbus as a Surgical Landmark

The limbus serves as an essential anatomical landmark for various intraocular procedures and measurements:

*   **Intravitreal injection:** The exact site for piercing the sclera and pars plana to safely enter the vitreous cavity is measured directly from the limbus to avoid damaging the crystalline lens or retina.

**Table: Injection Distance from Limbus Based on Lens Status**

Lens Status | Distance Posterior to Limbus
--- | ---
**Aphakia** (Absence of lens) | 3.0 mm
**Pseudophakia** (Artificial IOL) | 3.5 mm
**Phakia** (Normal crystalline lens) | 4.0 mm

*   **Measurement of Squint (Strabismus):** Using the Hirschberg corneal reflection test, a light reflex falling exactly at the limbus indicates a squint angle of 45 degrees (which corresponds to 90 prism diopters).
*   **Surgical Incisions:** The limbus is the primary entry point for a multitude of procedures, including the creation of limbal-based conjunctival flaps in Trabeculectomy, introducing a Barkan knife for Goniotomy, and providing access for phacoemulsification and small incision cataract surgeries.

> [!warning] diagram alert: 
> Cross-sectional microanatomy of the corneoscleral junction demonstrating the transition from the clear cornea to the opaque sclera, highlighting the Palisades of Vogt, the location of the basal limbal stem cells, and the overlying conjunctival attachments.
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
