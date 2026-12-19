---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 946
---

# Osteogenesis Imperfecta

The provided sources contain very limited information on osteogenesis imperfecta. Based on the sources, **osteogenesis imperfecta** is an inherited genetic condition that follows an **autosomal dominant** pattern of inheritance. It is categorized as a disorder associated with **defects in structural proteins**. Radiologically, it causes a quantitative reduction in bone tissue mass known as **osteopenia**, which makes it an important differential diagnosis when evaluating a patient for osteoporosis.

Because the given sources do not contain further details about the pathogenesis, clinical features, or morphology of this disease, I have provided a comprehensive overview below using information from outside of the given sources. **Please note that this information is not from your sources, and you may want to independently verify it.**

### Osteogenesis Imperfecta (Outside Information)

Osteogenesis imperfecta (OI), commonly known as "brittle bone disease," is a group of inherited connective tissue disorders characterized by extreme skeletal fragility. 

**Pathogenesis**
OI is primarily caused by autosomal dominant mutations in the *COL1A1* or *COL1A2* genes. These genes are responsible for encoding the alpha-1 and alpha-2 chains of **type I collagen**. Type I collagen is the major structural protein in the extracellular matrix of bone, as well as in the skin, sclerae, ligaments, and dentin. The mutations result in either a decreased production of normal type I collagen or the synthesis of abnormal, structurally defective collagen molecules.

**Clinical Features**
Depending on the specific genetic mutation and subtype, clinical presentations can range from mild to perinatally lethal. Classic manifestations include:
*   **Bone Fragility:** Patients experience frequent bone fractures, often from minimal or no recognizable trauma.
*   **Blue Sclerae:** The "white" of the eyes appears blue or slate-gray. Because type I collagen is deficient, the sclera is abnormally thin, allowing the pigmented, vascular choroid layer beneath to become visible.
*   **Hearing Loss:** Sensorineural or conductive hearing loss often presents in early adulthood, typically due to structural abnormalities or microfractures in the tiny bones of the middle ear (ossicles).
*   **Dentinogenesis Imperfecta:** Teeth may be small, misshapen, and discolored (often a translucent blue-gray or yellow-brown) due to a lack of normal dentin. They are highly prone to wearing down and breaking.

**Major Clinical Subtypes**
*   **Type I:** The most common and mildest form. Patients typically have a normal lifespan, blue sclerae, and a susceptibility to childhood fractures that usually decreases after puberty. 
*   **Type II:** The most severe and generally perinatal lethal form. Infants are frequently born with multiple fractures sustained *in utero* and die shortly after birth from respiratory failure secondary to a small, severely deformed chest cavity.
*   **Type III:** A severe, progressively deforming variant. Sclerae may be blue at birth but often turn white later. Patients survive the neonatal period but suffer from severe growth retardation, multiple fractures, and profound skeletal deformities (e.g., kyphoscoliosis).
*   **Type IV:** A moderately severe form. Sclerae are typically normal (white), but patients have a moderate to high rate of fractures and often exhibit bowing of the long bones.

**Morphology**
Histologically, the bones in patients with OI show extreme cortical thinning and a marked attenuation of the trabeculae. The fundamental defect is a failure to lay down a sufficient amount of organized lamellar bone, leaving the skeleton mechanically weak and structurally compromised.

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
