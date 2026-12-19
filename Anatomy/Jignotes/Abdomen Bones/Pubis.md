---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Bones
up: 550
---

# Pubis

The pubis forms the anteroinferior part of the hip bone and contributes to the anterior one-fifth of the [[acetabulum]]. Functionally, it serves as an important weight-bearing structure of the anterior pelvis and forms the anterior boundary of the obturator foramen. 

> [!warning] Diagram Alert
> anatomical illustration showing the anterior, posterior, and medial views of the isolated pubis bone, highlighting the body, superior ramus, inferior ramus, pubic crest, and pubic tubercle

#### Anatomical Position and Orientation
To hold the hip bone in its correct anatomical position, the pubis must be oriented based on the following criteria:
1. **Coronal Alignment:** The pubic tubercle and the anterior superior iliac spine (ASIS) must lie in the exact same coronal plane.
2. **Median Alignment:** The medial (symphyseal) surface of the body lies perfectly strictly in the median sagittal plane.
3. **Pelvic Surface Alignment:** The posterior (pelvic) surface of the pubic body is directed backwards and upwards.

#### Parts of the Pubis
The pubis is divided into three distinct morphological parts: the body, the superior ramus, and the inferior ramus. 

*Mnemonic to remember the parts of the pubis: **BSI*** 
*   **B**ody
*   **S**uperior ramus
*   **I**nferior ramus

##### 1. Body of the Pubis
The body is the flattened, anteroposterior part of the bone. It features a prominent superior border and three distinct surfaces.

*   **Pubic Crest (Superior Border):** The rounded upper border of the pubic body that overhangs the anterior surface. 
*   **Pubic Tubercle:** A small, palpable, rounded eminence located at the lateral extremity of the pubic crest. In males, it is partially obscured by the spermatic cord, which crosses superior to it from the scrotum to the anterior abdominal wall.

**Surfaces of the Pubic Body:**

| Surface | Direction/Facing | Features & Anatomical Relations |
| :--- | :--- | :--- |
| **Anterior** | Inferolaterally | Rough superomedially and smooth elsewhere; serves as the primary site of origin for the medial compartment muscles of the thigh (adductor group). |
| **Posterior (Pelvic)** | Backwards and upwards | Smooth surface that forms the oblique anterior wall of the lesser pelvis; intimately related to the anterior surface of the [[urinary bladder]]. |
| **Medial (Symphyseal)** | Medially (median plane) | Elongated and oval-shaped. Unites with the corresponding surface of the contralateral pubis to form the pubic symphysis. |

##### 2. Superior Ramus
The superior ramus projects superolaterally from the body of the pubis to fuse with the ilium and ischium at the acetabulum. It forms the upper boundary of the obturator foramen. 

##### 3. Inferior Ramus
The inferior ramus extends inferolaterally from the body and joins the ramus of the ischium, forming the conjoint ischiopubic ramus. 
*   **Key Attachments:** The lower area of the inferior ramus provides attachment points for the crus of the penis or clitoris, as well as the ischiocavernosus and superficial transversus perinei muscles.

#### Joints and Articulations
*   **[[Pubic Symphysis]]:** A secondary cartilaginous joint formed in the median plane between the symphyseal surfaces of the right and left pubic bones.
*   **Acetabular Articulation:** The pubis contributes to the anterior one-fifth of the articular lunate surface of the acetabulum, forming a functional component of the hip joint.

#### Forensic Anatomy
*   **Age Estimation:** The symphyseal surface of the pubis is of high forensic and anthropological interest. When denuded of its cartilage, the underlying bone presents an irregular surface of small ridges and furrows in younger individuals. As an individual ages, these features predictably change into nodular elevations and surrounding bony rims, making it one of the most reliable skeletal indicators for estimating age at death.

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
