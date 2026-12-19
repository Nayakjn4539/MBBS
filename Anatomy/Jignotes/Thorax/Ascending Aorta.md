---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 465
---
# Ascending Aorta

**Origin, Course, and Termination**
* The ascending aorta begins at the base of the [[left ventricle]], at the level of the lower border of the third left costal cartilage.
* It ascends obliquely upwards and to the right, sitting completely within the [[fibrous pericardium]].
* It is enclosed together with the [[pulmonary trunk]] in a common sleeve of [[serous pericardium]].
* It terminates at the level of the right half of the sternal angle (corresponding to the upper border of the second right costal cartilage), where it continues as the [[arch of aorta]].

**Relations**
* **Anteriorly**: The origin of the pulmonary trunk, the right auricle, and the right [[lung]] and [[pleura]].
* **Posteriorly**: The transverse sinus of pericardium separates it from the [[left atrium]]; further posterior lie the right pulmonary artery and the right main bronchus.
* **To the Right**: The [[superior vena cava]] and the [[right atrium]].
* **To the Left**: The pulmonary trunk and the left atrium.

> [!warning] Diagram Alert
> anatomical relations of the ascending aorta and pulmonary trunk within the pericardial cavity

**Branches (Aortic Sinuses)**
At its very origin, the root of the ascending aorta possesses three dilatations known as the aortic sinuses (Sinuses of Valsalva), which give rise to the coronary arteries. 

| Aortic Sinus | Branch Origin |
| :--- | :--- |
| **Anterior aortic sinus** | Gives origin to the [[right coronary artery]]. |
| **Left posterior aortic sinus** | Gives origin to the [[left coronary artery]]. |
| **Right posterior aortic sinus** | Also known as the non-coronary sinus; no artery arises from here. |

*Mnemonic to remember origin*: **A**nterior = **R**ight coronary, **P**osterior = **L**eft coronary (**A**lways **R**emember **P**eople **L**eft).

**Embryological Development**
* The ascending aorta develops from the distal part of the embryonic bulbus cordis known as the truncus arteriosus.
* The truncus arteriosus is partitioned into the ascending aorta and the pulmonary trunk by the formation of the spiral aortopulmonary septum (derived from migrating [[neural crest cells]]).

**Surface Marking**
* **Aortic orifice**: Marked by drawing a slightly oblique line (2.5 cm long) running downwards and to the right over the left half of the [[sternum]], beginning at the level of the lower border of the left third costal cartilage.
* **Ascending aorta**: Represented by drawing two parallel lines (2.5 cm apart) extending from the aortic orifice upwards to the right half of the sternal angle.

**Clinical Anatomy & Pathology**
* **Aortic Aneurysm**: A localized, pathological dilatation of the ascending aorta frequently occurs due to cystic medial degeneration (the loss of smooth muscle cells and deterioration of elastic fibers within the tunica media). A specific pattern of aortic root involvement, known as anulo-aortic ectasia, is a hallmark of [[Marfan syndrome]].
* **[[Aortic Dissection]]**: A catastrophic event where a tear in the tunica intima allows blood to enter and split the tunica media, creating a false lumen (double-barrel aorta). Dissections involving the ascending aorta are classified surgically as Stanford Type A or DeBakey Types I and II. These are surgical emergencies due to the high risk of proximal extension causing cardiac tamponade or compromised coronary blood flow.
* **Aortic Rupture**: Can occur following severe blunt trauma, most commonly from rapid deceleration injuries (e.g., motor vehicle accidents), exposing the aorta to massive shearing and stretching forces.

---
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
