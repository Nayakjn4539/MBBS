---
status: pending
tags: []
subject: Ophthalmology
topic: Surgeries In Ophthalmology
up: 265.2
Date: 2026-02-21
Time: 12:32
video link:
---
### **Laser Peripheral Iridotomy (LPI)**

**Laser Peripheral Iridotomy** is a definitive ophthalmic laser procedure designed to create a full-thickness hole in the peripheral [[iris]]. This establishes a direct communication between the posterior chamber and the anterior chamber, bypassing the pupil and relieving the pressure gradient across the iris.

#### **Indications**

LPI is considered the treatment of choice (TOC) for multiple angle-closure entities.

|Indication|Rationale & Clinical Context|
|:--|:--|
|**[[Primary Angle Closure Glaucoma]] (PACG)**|Definitive treatment during or after an acute attack once intraocular pressure (IOP) is medically controlled and the cornea is clear.|
|**Primary Angle-Closure Suspect (PACS)**|Prophylactic treatment in eyes with occludable angles (irido-trabecular contact >270°) to prevent an acute attack.|
|**Fellow Eye Prophylaxis**|Mandatory for the unaffected fellow eye of a patient with acute PACG, as there is a 50% chance of an acute attack in the fellow eye within 5 years.|
|**Secondary Angle-Closure Glaucomas**|Indicated in conditions causing secondary pupillary block, such as phacomorphic glaucoma (intumescent cataract) or posterior synechiae leading to iris bombe.|

#### **Mechanism of Action**

1. **The Problem:** In angle-closure disease, relative pupillary block occurs when the pupillary margin of the iris lies in tight apposition against the anterior surface of the lens. Aqueous humor cannot flow normally from the posterior chamber to the anterior chamber.
2. **The Consequence:** The build-up of aqueous pushes the peripheral iris forward (**iris bombe**), causing irido-trabecular contact and blocking the trabecular meshwork, which leads to a sudden, severe spike in IOP.
3. **The Solution:** The [[iridotomy]] hole provides an alternative pathway for aqueous flow. The pressure between the two chambers equalizes, the iris falls back to its normal flat anatomical position, and the angle opens up, restoring access to the trabecular meshwork.

#### **Pre-Operative Preparation**

- **IOP Control:** In acute attacks, IOP must first be lowered medically (using IV mannitol, systemic acetazolamide, and topical beta-blockers) to clear the associated corneal edema and restore iris sphincter perfusion.
- **Miotics:** Topical **pilocarpine 2%** is instilled 30 minutes before the procedure. This constricts the pupil, thinning the peripheral iris and keeping it taut, making it much easier to penetrate with the laser.

#### **Procedure and Technique**

- **Choice of Laser:** The **Nd:YAG laser** (1064 nm wavelength) is the gold standard. It works on the principle of **photodisruption**. Alternatively, an Argon laser (which works via photocoagulation) can be used, particularly in dark, thick irides, sometimes in combination with Nd:YAG.
- **Site Selection:**
    - The hole is created in the mid-peripheral iris, ideally within an iris crypt where the stroma is naturally thinnest.
    - **Crucial Location:** The iridotomy is placed strictly between the **11 o'clock and 1 o'clock** positions.
- **Energy and Size:** The energy used is typically 3 to 6 mJ depending on iris thickness. The ideal size of the opening should be **150 to 200 microns** to ensure long-term patency.

> [!warning] diagram alert: 
> Cross-sectional schematic of the anterior segment showing the "Relative Pupillary Block" mechanism forming an Iris Bombe, juxtaposed next to a post-iridotomy eye showing the restored flat iris plane and normalized aqueous flow from the posterior to the anterior chamber through the superior iridotomy hole.

#### **Post-Operative Management**

- **Medical Therapy:** Topical steroids (e.g., prednisolone acetate 1% or dexamethasone) and antiglaucoma medications are prescribed for **5 to 7 days** to control post-laser inflammation and prevent transient IOP spikes.
- **Follow-up:** The patient is evaluated after **2 to 4 weeks** to check the patency of the iridotomy, assess the angle via gonioscopy, and rule out chronically raised IOP (which would require long-term medical therapy or a trabeculectomy if peripheral anterior synechiae have permanently damaged the angle).

#### **Clinical Implications & Complications**

- **Monocular Diplopia:** If the iridotomy hole is placed incorrectly (e.g., at 3 or 9 o'clock), a second set of light rays can enter the eye through the new hole, causing disabling monocular diplopia. Placing the hole between 11 and 1 o'clock ensures it is fully covered by the upper eyelid, preventing this complication.
- **Transient IOP Spikes:** Release of iris pigment and inflammatory debris can temporarily clog the trabecular meshwork immediately post-op. This is why post-laser antiglaucoma drops are indicated.
- **Hemorrhage:** Minor bleeding from the iris vessels can occur but is usually self-limiting and can be stopped by applying pressure to the eye with the contact lens used during the procedure.
- **Failure to Open the Angle:** If the angle remains closed despite a patent iridotomy, the physician must suspect **Plateau Iris Syndrome** or permanent **Peripheral Anterior Synechiae (PAS)**, necessitating different management (e.g., argon laser peripheral iridoplasty or filtration surgery).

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
