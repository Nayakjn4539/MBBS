---
status: pending
tags: []
subject: Ophthalmology
topic: Surgeries In Ophthalmology
up: 265.1
Date: 2026-02-21
Time: 12:17
video link:
---
# Iridectomy
### Definition
Iridectomy is the surgical abscission (excision) of a portion of the [[iris]]. It is performed to relieve pupillary block, create an alternate visual axis, or excise abnormal tissue.

### Types of Iridectomy

Depending on the extent and shape of the excised iris tissue, iridectomy is classified into three main types:

| Type of Iridectomy                               | Characteristics                                                                                                                                     |
| :----------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Peripheral iridectomy**                    | A small portion of the peripheral iris is excised, leaving the pupillary margin intact. Mainly used to relieve pupillary block in [[glaucoma]]. |
| **Key-hole iridectomy**                      | Excision involves a sector of the iris including the pupillary margin, creating a pupil shaped like a keyhole.                                  |
| **Broad iridectomy / Sector iridectomy** | A larger, wider segment of the iris extending from the pupillary margin to the root is removed.                                                 |

### Indications

1. **Glaucoma Management:** Treatment of all stages of primary angle-closure glaucoma and prophylaxis in the fellow eye. _(Note: [[Laser peripheral iridotomy]] is currently the preferred standard over surgical iridectomy unless laser is unavailable or contraindicated)_.
2. **Iris prolapse:** Abscission of the prolapsed iris tissue following trauma or corneal perforation.
3. **Optical iridectomy:** Performed for optical purposes to create an artificial pupil when the central visual axis is obstructed (e.g., by a central corneal opacity or leucoma), provided vision improves with pupillary dilatation.
4. **Pathological Excision:** Removal of a foreign body, iris cyst, or iris tumour (such as [[malignant melanoma]]).

### Surgical Technique: Peripheral Iridectomy

The standard steps for performing a peripheral iridectomy are as follows:

1. **Incision:** A 4 mm limbal incision or corneal incision is made using a razor blade fragment.
2. **Iris Prolapse:** The posterior lip of the wound is depressed to allow the iris to prolapse. If it does not spontaneously prolapse, it is gently grasped at the periphery using iris forceps.
3. **Excision:** A small, full-thickness piece of the prolapsed iris knuckle is excised using de Wecker's scissors.
4. **Reposition:** The iris is reposited back into the anterior chamber by gently stroking the lips of the wound or using an iris repositor.
5. **Wound Closure:** The incision is closed with one or two 10-0 nylon sutures with buried knots.
6. **Medication & Patching:** A subconjunctival injection of [[dexamethasone]] (0.25 mL) and [[gentamicin]] (0.5 mL) is administered, and the eye is patched with a sterile eye pad and sticking plaster.

> [!warning] diagram alert: Flowchart illustrating the surgical steps of peripheral iridectomy: Anterior limbal incision to open the anterior chamber ➔ Prolapse of peripheral iris by pressure at the posterior lip ➔ Excision of the prolapsed knuckle of the iris by de Wecker's scissors ➔ Suturing the wound.

### Optical Iridectomy: Meridian Selection

When performing an optical iridectomy for a corneal opacity, the optimal meridian must be determined to provide the best possible vision:

- A Stenopaeic slit is rotated in front of the eye to find the meridian least affected by the opacity.
- **Empirical Meridians:**
    - **Inferonasal:** Preferred for patients whose daily activities primarily involve _near work_.
    - **Superotemporal:** Preferred for patients whose activities primarily involve _far work_.

### Clinical Implications and Complications

- **Surgical coloboma:** Any iridectomy results in a permanent structural defect, clinically presenting as a gap or hole in the iris known as a surgical coloboma.
- **Malignant glaucoma:** Also known as ciliary block glaucoma, this is a rare but severe complication that can classically occur following a peripheral iridectomy or filtration surgery performed for primary narrow-angle glaucoma.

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
