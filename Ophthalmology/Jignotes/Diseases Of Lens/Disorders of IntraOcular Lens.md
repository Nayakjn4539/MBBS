---
status: pending
tags: []
subject: Ophthalmology
topic: Diseases Of Lens
up: 114.1
Date: 2026-03-16
Time: 10:44
video link:
---

Intraocular lens (IOL) implantation is the standard and most effective method for optical rehabilitation after cataract surgery. However, it can be associated with a variety of specific postoperative complications ranging from anatomical malpositioning to inflammatory reactions. 

**IOL Malposition and Displacement**
Depending on factors such as capsular support and proper sizing, an IOL can shift from its optimal placement. Tilting or decentration of the IOL can lead to astigmatism, glare, halos, rings of light, and uniocular diplopia. Specific recognized malposition syndromes include:
*   **Sunset Syndrome:** Inferior subluxation of the IOL.
*   **Sunrise Syndrome:** Superior subluxation of the IOL.
*   **Lost Lens Syndrome:** The complete dislocation of the IOL into the vitreous cavity. This can occur due to posterior capsular rupture. 
*   **Windshield Wiper Syndrome:** This occurs when an IOL is too small and is placed vertically within the ciliary sulcus. The superior haptic sways left and right with the patient's head movements, rubbing against the endothelium.
*   **Pupillary Capture:** The IOL optic becomes captured by the iris, which can happen following postoperative iritis or due to the proliferation of remaining lens fibers.

**Capsular Complications**
*   **Posterior Capsular Opacification (PCO):** Also known as an "after-cataract" or secondary cataract, this is the most common late complication of cataract surgery, typically occurring 6 to 18 weeks postoperatively. It is caused by the posterior collection and proliferation of residual epithelial cells, leading to a gradual, painless loss of vision. Square-edged IOLs can help reduce its occurrence, and it is commonly treated with an Nd:YAG laser posterior capsulotomy.
*   **Anterior Capsule Phimosis:** This is the contraction of the anterior capsule due to fibrosis, which can eventually lead to IOL decentration.

**Inflammatory and Pressure-Related Syndromes**
*   **UGH Syndrome (Uveitis-Glaucoma-Hyphema):** This syndrome involves the concurrent presentation of uveitis, secondary glaucoma, and hyphema (blood in the anterior chamber). It is most commonly associated with rigid anterior chamber IOLs (ACIOLs) that cause mechanical chafing of the iris. This chafing leads to bleeding and pigment shedding, which subsequently blocks the trabecular meshwork and spikes intraocular pressure. Severe cases may require explantation of the ACIOL.
*   **Toxic Lens Syndrome / Toxic Anterior Segment Syndrome (TASS):** This presents as a violent uveal inflammation. It is typically a toxic reaction excited by the intraocular lens material itself or by the ethylene gas used to sterilize the IOL. 

**Additional IOL-Specific Complications**
*   **Corneal Endothelial Damage:** Physical rubbing or surgical trauma during implantation can damage the delicate corneal endothelium, potentially leading to pseudophakic bullous keratopathy.
*   **Anisocoria (Unequal Pupil Size):** A difference in pupil size can occur, particularly when iris-claw lenses are implanted or when the haptic of a posterior chamber IOL inadvertently hooks the iris.
*   **Cystoid Macular Edema (CME):** Known postoperatively as Irvine-Gass Syndrome, the incidence of CME is particularly elevated when anterior chamber IOLs or iris-claw lenses are utilized. 
*   **Uveitis and Secondary Glaucoma:** In addition to UGH syndrome, isolated uveitis and secondary glaucoma are generally seen more frequently with the implantation of anterior chamber and iris-supported IOLs than with posterior chamber IOLs.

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
