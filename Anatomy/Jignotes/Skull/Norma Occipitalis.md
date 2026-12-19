---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1032
---
# Norma Occipitalis

The norma occipitalis represents the posterior view of the human skull. Geometrically, it is convex upwards and on each side, while appearing flattened below. 

#### Bones Forming Norma Occipitalis
This aspect of the skull is structurally composed of the posterior portions of three main sets of bones:
1. **Parietal bones**: The posterior parts of the two parietal bones form the superior region.
2. **[[Occipital bone]]**: The upper part of the squamous portion of the occipital bone forms the lower and central region.
3. **Temporal bones**: The mastoid part of the temporal bone forms the inferolateral region on each side.

#### Sutures of Norma Occipitalis
The bones of the posterior skull articulate via specific sutures. 

*Mnemonic to remember the sutures visible from the posterior view:* ***L**ots **O**f **P**osterior **S**utures*
*   **L** - Lambdoid
*   **O** - Occipitomastoid
*   **P** - Parietomastoid
*   **S** - Sagittal

| Suture | Articulating Bones | Key Features |
| :--- | :--- | :--- |
| **Lambdoid suture** | Occipital bone and the two parietal bones | Forms an inverted V-shape. Sutural (wormian) bones are commonly found along this suture line. |
| **Occipitomastoid suture** | Occipital bone and mastoid part of the temporal bone | Serves as the inferomedial continuation of the lambdoid suture. |
| **Parietomastoid suture** | Parietal bone and mastoid part of the temporal bone | Lies between the parietal bone and the mastoid process laterally. |
| **Sagittal suture** | Between the two parietal bones | Only the posterior-most part of this midline suture is visible in this view. |

#### Bony Landmarks and Elevations
*   **External occipital protuberance**: A midline bony prominence in the lower part of the norma occipitalis. It provides attachment for the ligamentum nuchae and marks the junction between the head and the neck. 
*   **Inion**: The most prominent projecting point situated directly on the external occipital protuberance.
*   **Superior nuchal lines**: Distinct curved bony ridges that radiate laterally from the external occipital protuberance. Like the protuberance, they mark the junction of the head and the neck.
*   **Highest nuchal lines**: Faint, curved ridges that are not always present. When they do exist, they are situated about 1 cm superior to the superior nuchal lines and are more arched.
*   **Occipital point**: A median point positioned slightly superior to the inion. It represents the point on the skull that is farthest from the glabella.
*   **Lambda**: The craniometric junction point where the sagittal suture meets the lambdoid suture.
*   **Interparietal bone (Inca bone)**: A clinically significant anatomical variant. It is an occasionally present large triangular bone located at the apex of the squamous occipital. It represents the membranous part of the occipital bone which has failed to fuse with the rest of the bone during development.

#### Foramina and Transmitted Structures
There is one primary foramen of clinical note identifiable in the norma occipitalis:

| Foramen | Location | Transmitted Structures |
| :--- | :--- | :--- |
| **Mastoid foramen** | Located on the mastoid part of the temporal bone, at or near the occipitomastoid suture. Internally, it opens at the sigmoid sulcus. | 1. Mastoid emissary vein (relieves raised intracranial pressure). <br> 2. Meningeal branch of the occipital artery. |

> [!warning] Diagram Alert
> posterior view of the skull highlighting the lambdoid suture, external occipital protuberance, nuchal lines, lambda, and mastoid foramen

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
